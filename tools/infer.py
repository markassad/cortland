#!/usr/bin/env python3
"""
infer.py - Cortland in plain Python integers, reading the very files the
Apple IIgs loads.  It does what src/cortland.s does, step for step, so its
replies (with sampling off) must match the IIgs character for character.

    infer.py BUILD_DIR                  chat
    infer.py BUILD_DIR "hello" "..."    reply to each message in turn (greedy)
"""
import math
import os
import random
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "train"))
from data import (MAXLINE, MAXREPLY, NSPECIAL, T_COPY, T_NAME, T_NEW,  # noqa: E402
                  norm_words, pair_hash, tri_hash)

HDR, GUMBEL, BQ = 0x4000, 0x4500, 0x4700


class Cortland:
    def __init__(self, build):
        self.d0 = open(os.path.join(build, "data0.bin"), "rb").read()
        self.blob = open(os.path.join(build, "blob.bin"), "rb").read()
        h = lambda off, fmt: struct.unpack_from(fmt, self.d0, off)
        assert self.d0[:2] == b"CL"
        (_, _, _, self.top_bank, self.n_out, self.n_vocab, _) = h(2, "<7H")
        eqp, embp = h(0x10, "<II")
        (hq2, qshift, self.sq, self.nctx, demb2, self.embrb, self.npos, _, _, _, _) = h(0x18, "<11H")
        self.hq, self.demb = hq2 // 2, demb2 // 2
        self.eq_off, self.emb_off = eqp - 0x20000, embp - 0x20000
        self.eq_rb = (3 if qshift >> 8 else 1) << (qshift & 255)
        self.bq = list(h(BQ - HDR, f"<{self.hq}h"))
        self.gumbel = list(h(GUMBEL - HDR, "<256h"))
        self.words = []
        voc = h(0x30, "<I")[0] - 0x20000
        for i in range(self.n_vocab):
            a = struct.unpack_from("<H", self.blob, voc + 2 * i)[0]
            self.words.append(self.blob[a + 1:a + 1 + self.blob[a]].decode("ascii"))
        self.lookup = {}
        self.n_both, self.n_gap = h(0x70, "<2H")
        self.F = h(0x34, "<6H")                 # where each kind of feature starts: pairs, triples, history, flags
        for i, w in enumerate(self.words):
            if i >= NSPECIAL and not self.n_both <= i < self.n_out:
                self.lookup.setdefault(w.lower().replace("'", ""), i)
        self.layers = []
        for i in range(3):
            nin, nout, inb, outb, shift, wptr, rb = h(0x40 + 16 * i, "<5HIH")
            off = wptr - 0x20000
            dense = h(6, "<H")[0] * 512            # the dense rows follow the part that stays in memory
            rows = []
            for _ in range(nout):
                if (off - dense) % 0x4000 + rb > 0x4000:      # a row never crosses a chunk (export.py)
                    off += -(off - dense) % 0x4000
                bias = struct.unpack_from("<h", self.blob, off)[0]
                w = []
                for b in self.blob[off + 2:off + rb]:
                    for n in (b & 15, b >> 4):
                        w.append(-(n & 7) if n & 8 else n)
                rows.append((bias, w[:nin]))
                off += rb
            self.layers.append((rows, None if shift == 0xFFFF else shift))
        self.name = None
        self.prev = []
        self.greedy = True
        self.rng = random.Random()

    def emb(self, tok):
        o = self.emb_off + tok * self.embrb
        return [n for b in self.blob[o:o + self.embrb] for n in (b & 15, b >> 4)]

    def encode(self, text):
        words = norm_words(text[:MAXLINE])
        ids = [self.lookup.get(w, T_COPY) for w in words]
        feats = [i if i < self.n_both else i - self.n_gap for i in ids if i != T_COPY]
        seq = [0] + ids + [0]
        F_PAIR, F_TRI, F_HIST, F_OOV, F_MEM, F_PREV = self.F
        feats += [F_PAIR + pair_hash(a, b) for a, b in zip(seq, seq[1:])]
        s = " " + "".join(w + " " for w in words)
        feats += [F_TRI + tri_hash(ord(s[j]), ord(s[j + 1]), ord(s[j + 2])) for j in range(len(s) - 2)]
        oov = [w for w, i in zip(words, ids) if i == T_COPY]
        self.oov = oov[-1][:20] if oov else None
        real = [w for w in words if w not in "?+"]
        self.last = real[-1][:20] if real else None
        if oov:
            feats.append(F_OOV)
        if self.name:
            feats.append(F_MEM)
        if self.prev:
            feats.append(F_PREV)
            feats += [F_HIST + (t & 63) for t in self.prev]
        acc = list(self.bq)
        for f in feats:
            o = self.eq_off + f * self.eq_rb
            for k, b in enumerate(self.blob[o:o + self.eq_rb]):
                lo, hi = b & 15, b >> 4
                acc[2 * k] += lo - 16 if lo >= 8 else lo
                acc[2 * k + 1] += hi - 16 if hi >= 8 else hi
        assert all(-32768 <= a < 32768 for a in acc)
        return [0 if a < 0 else min(a >> self.sq, 15) for a in acc]

    def dense(self, x, layer):
        rows, shift = self.layers[layer]
        out = []
        for bias, w in rows:
            pos = sum(wi * xi for wi, xi in zip(w, x) if wi > 0) + max(bias, 0)
            neg = sum(-wi * xi for wi, xi in zip(w, x) if wi < 0) + max(-bias, 0)
            assert pos < 65536 and neg < 65536
            v = pos - neg
            if shift is None:
                assert -32768 <= v < 32768
                out.append(v)
            else:
                out.append(0 if v < 0 else min(v >> shift, 15))
        return out

    def reply(self, text):
        """Returns (token ids, text as the IIgs prints it, without line wrapping)."""
        q = self.encode(text)
        ctx = [self.emb(0)] * self.nctx
        toks, out, start = [], "", True
        for t in range(MAXREPLY):
            x = q + [v for e in ctx for v in e] + [15 if i < t else 0 for i in range(self.npos)]
            logits = self.dense(self.dense(self.dense(x, 0), 1), 2)
            if not self.greedy:
                logits = [v + self.gumbel[self.rng.randrange(256)] for v in logits]
            tok = max(range(self.n_out), key=lambda i: (logits[i], -i))
            if tok == 0:
                break
            toks.append(tok)
            if tok in (T_NAME, T_NEW):
                if tok == T_NEW:
                    self.name = self.oov or self.last or self.name
                w = (self.name or "friend").capitalize()
            elif tok == T_COPY:
                w = (self.oov or "that").capitalize()
            else:
                w = self.words[tok]
            if NSPECIAL <= tok < NSPECIAL + 4:
                out += w
                start = start or w != ","
            else:
                if start and "a" <= w[0] <= "z":
                    w = w[0].upper() + w[1:]
                out += (" " if out else "") + w
                start = False
            ctx = [self.emb(tok)] + ctx[:-1]
        self.prev = toks
        return toks, out


def main():
    c = Cortland(sys.argv[1])
    if len(sys.argv) > 2:
        for m in sys.argv[2:]:
            print(">", m)
            print(c.reply(m)[1])
        return
    c.greedy = False
    while True:
        try:
            m = input("> ")
        except EOFError:
            break
        if m.strip():
            print(c.reply(m)[1])


if __name__ == "__main__":
    main()
