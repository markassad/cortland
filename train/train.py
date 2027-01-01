"""
train.py - quantization-aware training of Cortland.

The forward pass here computes exactly what the Apple IIgs computes: every
weight is a whole number from -7 to 7 (4 bits), every activation a whole number
from 0 to 15, and a layer is add, subtract, shift, clamp.  Gradients pass
"straight through" the rounding.

    python train.py [--steps N] [--out model.pt]
"""
import argparse
import multiprocessing as mp
import random
import threading
import time

import numpy as np

import torch
import torch.nn as nn
import torch.nn.functional as F

import data as D

# ---- architecture ---------------------------------------------------------
CFG = dict(
    HQ={"tech": 128, "games": 64}[D.KB],      # size of the message summary
    NCTX=6,      # previous reply words the model sees
    DEMB=16,     # numbers per word embedding
    NPOS=8,      # position inputs (how far into the reply we are)
    H1=256, H2=64,
    SQ=1, S1=4, S2=4, SL=4,   # right shifts after each layer
)


def ste_round(x):
    return x + (torch.round(x) - x).detach()


def ste_floor(x):
    return x + (torch.floor(x) - x).detach()


def qw(w):
    """Latent weight -> whole number -7..7."""
    return ste_round(torch.clamp(w, -7, 7))


def act(pre, shift):
    """Whole-number pre-activation -> 0..15."""
    return torch.clamp(ste_floor(pre / (1 << shift)), 0, 15)


class Net(nn.Module):
    def __init__(self, n_out, cfg=CFG):
        super().__init__()
        self.cfg = c = dict(cfg)
        self.n_out = n_out
        self.nin = c["HQ"] + c["NCTX"] * c["DEMB"] + c["NPOS"]
        g = torch.Generator().manual_seed(0)

        def u(*shape, lo=-1.6, hi=1.6):
            return nn.Parameter(torch.rand(*shape, generator=g) * (hi - lo) + lo)
        self.eq = u(D.NFEAT + 1, c["HQ"])          # row NFEAT is padding
        self.bq = nn.Parameter(torch.zeros(c["HQ"]))
        self.emb = u(n_out, c["DEMB"], lo=0, hi=10)
        self.w1 = u(c["H1"], self.nin)
        self.b1 = nn.Parameter(torch.zeros(c["H1"]))
        self.w2 = u(c["H2"], c["H1"])
        self.b2 = nn.Parameter(torch.zeros(c["H2"]))
        self.w3 = u(n_out, c["H2"])
        self.b3 = nn.Parameter(torch.zeros(n_out))

    # the pieces, so generation can reuse them
    def encode(self, feats):
        """feats: [B, L] feature numbers (NFEAT = padding) -> message summary [B, HQ], 0..15."""
        e = qw(self.eq)
        e = torch.cat([e[:-1], torch.zeros_like(e[-1:])])
        acc = e[feats].sum(1) + ste_round(self.bq)
        return act(acc, self.cfg["SQ"])

    def embq(self):
        return ste_round(torch.clamp(self.emb, 0, 15))

    def step(self, q, ctx, pos):
        """q [R,HQ], ctx [R,NCTX] token ids (most recent first), pos [R] -> logits [R, n_out] (whole numbers)."""
        c = self.cfg
        e = self.embq()[ctx].flatten(1)
        therm = (pos[:, None] > torch.arange(c["NPOS"], device=pos.device)[None]).float() * 15
        x = torch.cat([q, e, therm], 1)
        h1 = act(x @ qw(self.w1).T + ste_round(self.b1), c["S1"])
        h2 = act(h1 @ qw(self.w2).T + ste_round(self.b2), c["S2"])
        return h2 @ qw(self.w3).T + ste_round(self.b3)

    def size_loss(self):
        """Grows with the size of the dense weights: small weights round to 0, and a 0 costs the IIgs nothing."""
        return sum(torch.clamp(w, -7, 7).abs().mean() for w in (self.w1, self.w2, self.w3))

    @torch.no_grad()
    def additions(self):
        """Additions the IIgs makes for one word: one for every 1 bit of every dense weight."""
        n = 0
        for w in (self.w1, self.w2, self.w3):
            a = torch.round(torch.clamp(w, -7, 7)).abs().long()
            n += ((a & 1) + ((a >> 1) & 1) + ((a >> 2) & 1)).sum().item()
        return n

    @torch.no_grad()
    def generate(self, feats, maxlen=D.MAXREPLY):
        """Greedy replies for a batch of feature lists."""
        c = self.cfg
        q = self.encode(feats)
        B = feats.shape[0]
        ctx = torch.zeros(B, c["NCTX"], dtype=torch.long, device=feats.device)
        out = []
        for t in range(maxlen):
            pos = torch.full((B,), t, device=feats.device)
            tok = self.step(q, ctx, pos).argmax(1)
            out.append(tok)
            ctx = torch.cat([tok[:, None], ctx[:, :-1]], 1)
        out = torch.stack(out, 1).tolist()
        res = []
        for row in out:
            res.append(row[:row.index(0)] if 0 in row else row)
        return res


LMAX = 200
_D = None


def _init_worker(words=None):
    global _D, _SAME
    _D = D.Data()
    _SAME = words is None or words == _D.itos


def _batch(args):
    """Made in a worker process: one batch of examples as plain lists."""
    if not _SAME:
        raise RuntimeError("this worker numbers the words differently from the trainer: is a set being looped over in data.py?")
    seed, nsamp, nctx = args
    rng = random.Random(seed)
    feats, rows_s, rows_c, rows_p, rows_y = [], [], [], [], []
    for s in range(nsamp):
        text, prev, mem, rep, _ = _D.sample(rng)
        f = _D.features(text, prev, mem)[:LMAX]
        feats.append(f + [D.NFEAT] * (LMAX - len(f)))
        ctx = [0] * nctx
        for t, y in enumerate(rep + [D.T_END]):
            rows_s.append(s)
            rows_c.append(list(ctx))
            rows_p.append(t)
            rows_y.append(y)
            ctx = [y] + ctx[:-1]
    return tuple(np.array(x, dtype=np.int32) for x in (feats, rows_s, rows_c, rows_p, rows_y))


def batches(steps, bs, nctx, workers, seed=0, ahead=256, words=None):
    """Batches of examples, made ahead of the GPU by worker processes.  No more than `ahead` of them are
    waiting at any time: workers that are faster than the GPU would otherwise fill the memory."""
    room = threading.Semaphore(ahead)

    def todo():
        for i in range(steps):
            room.acquire()
            yield seed * 1000003 + i, bs, nctx

    ctx = mp.get_context("spawn")
    with ctx.Pool(workers, initializer=_init_worker, initargs=(words,)) as pool:
        try:
            for b in pool.imap(_batch, todo(), chunksize=4):
                room.release()
                yield b
        finally:
            room.release(steps)             # (so that the pool can close if we stop early)


@torch.no_grad()
def evaluate(net, d, dev, n=1500, clean=True, seed=123, show=0, group=None):
    """Share of greedy replies that are exactly one of the replies written for the intent."""
    rng = random.Random(seed)
    feats, want, texts = [], [], []
    while len(feats) < n:
        text, prev, mem, rep, k = d.sample(rng, clean=clean, group=group)
        if k < 0:
            continue
        it = d.intents[k]
        f = d.features(text, prev, mem)[:LMAX]
        feats.append(f + [D.NFEAT] * (LMAX - len(f)))
        want.append(it["rep_ids"])
        texts.append(text)
    got = net.generate(torch.tensor(feats, device=dev))
    ok = 0
    for g, w, t in zip(got, want, texts):
        if g in w:
            ok += 1
        elif show > 0:
            show -= 1
            print("   MISS", repr(t), "->", d.decode(g))
    return ok / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=80000)
    ap.add_argument("--bs", type=int, default=384)
    ap.add_argument("--lr", type=float, default=0.02)
    ap.add_argument("--out", default="model.pt")
    ap.add_argument("--dev", default="mps" if torch.backends.mps.is_available() else "cuda" if torch.cuda.is_available() else "cpu",
                    help="mps = the Mac's GPU, cuda = an NVIDIA GPU (whichever there is), or cpu")
    ap.add_argument("--init", help="start from this model instead of from random weights")
    ap.add_argument("--l1", type=float, default=0.04, help="pressure towards zero weights (a smaller, faster network)")
    ap.add_argument("--workers", type=int, default=8, help="processes making training examples")
    ap.add_argument("--set", nargs="*", default=[], help="override architecture, e.g. H1=256")
    a = ap.parse_args()
    cfg = dict(CFG)
    for kv in a.set:
        k, v = kv.split("=")
        cfg[k] = int(v)
    torch.manual_seed(0)
    dev = torch.device(a.dev)
    d = D.Data()
    net = Net(d.n_out, cfg)
    if a.init:
        net.load_state_dict(torch.load(a.init, map_location="cpu")["state"])
    net = net.to(dev)
    nw = sum(p.numel() for n, p in net.named_parameters()) - cfg["HQ"]
    print(f"{nw} weights; inputs to layer 1: {net.nin}; vocabulary {d.n_vocab}/{d.n_out}; training on {dev}", flush=True)
    opt = torch.optim.Adam(net.parameters(), lr=a.lr)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=a.lr, total_steps=a.steps, pct_start=0.1)
    t0 = time.time()
    for step, batch in enumerate(batches(a.steps, a.bs, cfg["NCTX"], a.workers, words=d.itos), 1):
        feats, rs, rc, rp, ry = (torch.from_numpy(x).long().to(dev) for x in batch)
        # drop some features so no single one is relied on
        rate = 0.25 * torch.rand((feats.shape[0], 1), device=dev)                # some messages lose a few, some many
        drop = (torch.rand(feats.shape, device=dev) < rate) & (feats < D.F_OOV)      # (never the flags)
        feats = torch.where(drop, torch.full_like(feats, D.NFEAT), feats)
        q = net.encode(feats)
        logits = net.step(q[rs], rc, rp) / (1 << cfg["SL"])
        loss = F.cross_entropy(logits, ry)
        if a.l1:
            loss = loss + a.l1 * min(1.0, 3 * step / a.steps) * net.size_loss()
        opt.zero_grad()
        loss.backward()
        opt.step()
        sched.step()
        if step % 1000 == 0 or step == a.steps:
            acc = (logits.argmax(1) == ry).float().mean().item()
            ev = " ".join(f"{g} {evaluate(net, d, dev, n=400, group=g):.3f}" for g in d.groups)
            print(f"step {step:5d} loss {loss.item():.3f} tok-acc {acc:.3f} exact: {ev}  adds {net.additions() // 1000}k  {time.time() - t0:.0f}s", flush=True)
            torch.save(dict(state=net.state_dict(), cfg=cfg, n_out=d.n_out, kb=D.KB), a.out)
    # sums: every pair of numbers, three ways of asking
    feats, want = [], []
    for x in range(11):
        for y in range(11):
            for pat in ("what is {a} + {b}", "{a} plus {b}", "whats {a} plus {b}?"):
                f = d.features(pat.format(a=x, b=y))[:LMAX]
                feats.append(f + [D.NFEAT] * (LMAX - len(f)))
                want.append([d.encode_reply(r.format(a=x, b=y, c=x + y)) for r in D.SUM_REPS])
    got = net.generate(torch.tensor(feats, device=dev))
    print("sums right:", sum(g in w for g, w in zip(got, want)), "of", len(got))
    for g in d.groups:
        print(f"{g:5s} exact replies: as written {evaluate(net, d, dev, n=2000, group=g, show=6):.3f}, "
              f"with noise {evaluate(net, d, dev, n=2000, group=g, clean=False, seed=7):.3f}")


if __name__ == "__main__":
    main()
