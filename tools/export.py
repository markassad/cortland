#!/usr/bin/env python3
"""
export.py - turn a trained model into the two files the Apple IIgs loads.

    export.py MODEL.pt OUTDIR

  OUTDIR/data0.bin   loaded at $00/4000: header, small tables
  OUTDIR/blob.bin    loaded at $02/0000 up: word embeddings, the vocabulary, all the 4-bit weights
  OUTDIR/model.json  sizes and counts, for the documentation

The layout here and in src/cortland.s must agree (H_ and L_ names there).
"""
import json
import math
import os
import struct
import sys

import torch

# which of the two models this is decides the word list: say so before data.py is read
os.environ["CORTLAND_KB"] = torch.load(sys.argv[1], map_location="cpu").get("kb", "tech")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "train"))
import data as D  # noqa: E402

HDR, LOTBL, HITBL, GUMBEL, BQ, TEXTS = 0x4000, 0x4100, 0x4300, 0x4500, 0x4700, 0x4900
XVEC, TMP, LOGITS, LOGITS_END, D0_END = 0x8000, 0x8300, 0x4C00, 0x8000, 0x4C00
H1VEC, H2VEC = 0x8400, 0x8600
TEMPERATURE = 0.6
BLOB_BANK = 2
CHUNK = 0x4000          # dense rows are read 32 blocks at a time (to $01/6000)
D0_BLOCK = 60          # after the boot block, 16 blocks of program, 32 for the loading picture, 3 + 8 for the chat screen
BLOCK = 512


def nib_signmag(w):
    return (8 if w < 0 else 0) | abs(w)


def pack_nibbles(vals):
    vals = list(vals)
    if len(vals) % 2:
        vals.append(0)
    return bytes(vals[i] | (vals[i + 1] << 4) for i in range(0, len(vals), 2))


def neuron_code_size(row, bias, shift, nin):
    """Bytes of 65816 code that codegen (src/cortland.s) makes for one output."""
    pages = (nin + 127) // 128 if nin > 128 else 0      # one page: set once for the layer
    bits = sum(bin(abs(w)).count("1") for w in row)
    n = 4 + 3 + 3 + 4 + 3          # lda/clc, sta TMP, lda, sec/sbc TMP, sta out
    n += 4                         # four asl
    n += 6 * 4 * pages + 2 * bits  # pea/pld in each of the six fragments, one adc per set bit
    n += 3 if bias != 0 else 0
    if shift is not None:
        n += 17 + shift
    return n, bits


def main():
    ck = torch.load(sys.argv[1], map_location="cpu")
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    cfg, st = ck["cfg"], ck["state"]
    d = D.Data()
    assert d.n_out == ck["n_out"] and ck["state"]["eq"].shape[0] in (D.NFEAT, D.NFEAT + 1), \
        "the corpus changed since this model was trained"
    HQ, NCTX, DEMB, NPOS = cfg["HQ"], cfg["NCTX"], cfg["DEMB"], cfg["NPOS"]
    assert HQ in (64, 96, 128) and DEMB % 2 == 0
    qshift = {64: 5, 96: 4 + 0x100, 128: 6}[HQ]          # bytes in an encoder row: (1 or 3) << shift

    def ri(name, lo, hi):
        return torch.round(torch.clamp(st[name], lo, hi)).to(torch.int64).tolist()

    eq = ri("eq", -7, 7)[:D.NFEAT]
    bq = torch.round(st["bq"]).to(torch.int64).tolist()
    emb = ri("emb", 0, 15)
    layers = []
    nin1 = HQ + NCTX * DEMB + NPOS
    for w, b, nin, inb, outb, sh in (("w1", "b1", nin1, XVEC, H1VEC, cfg["S1"]),
                                     ("w2", "b2", cfg["H1"], H1VEC, H2VEC, cfg["S2"]),
                                     ("w3", "b3", cfg["H2"], H2VEC, LOGITS, None)):
        W = ri(w, -7, 7)
        B = torch.round(st[b]).to(torch.int64).tolist()
        assert len(W[0]) == nin and nin % 2 == 0
        assert nin * 15 * 7 < 65536 and all(abs(x) < 2048 for x in B)
        layers.append(dict(W=W, B=B, nin=nin, nout=len(W), inbase=inb, outbase=outb, shift=sh))
    assert nin1 * 2 <= TMP - XVEC and cfg["H1"] * 2 <= H2VEC - H1VEC and cfg["H2"] * 2 <= 0x8E00 - H2VEC
    assert d.n_out * 2 <= LOGITS_END - LOGITS

    # ---- blob: embeddings, encoder rows, dense rows --------------------------
    blob = bytearray()
    # the vocabulary: a table of addresses, then each word as length + letters (all in the first bank)
    voc_off = len(blob)
    addr = voc_off + 2 * d.n_vocab
    strings = bytearray()
    for w in d.itos:
        w = w.encode("ascii")
        assert len(w) < 40
        blob += struct.pack("<H", addr + len(strings))
        strings += bytes([len(w)]) + w
    blob += strings
    assert len(blob) < 0x10000
    while len(blob) % (DEMB // 2):
        blob.append(0)
    emb_off = len(blob)                       # (a row of these never crosses a bank either)
    for row in emb:
        blob += pack_nibbles(row)
    while len(blob) % (HQ // 2):
        blob.append(0)
    eq_off = len(blob)
    for row in eq:
        blob += pack_nibbles(v & 15 for v in row)
    while len(blob) % BLOCK:
        blob.append(0)
    # The dense rows are only needed while the IIgs turns them into code, so they never sit in
    # memory whole: it reads them from the disk a chunk at a time.  A row never crosses a chunk.
    dense_off = len(blob)
    for L in layers:
        rb = 2 + L["nin"] // 2
        L["rowbytes"] = rb
        L["wptr"] = None
        for row, b in zip(L["W"], L["B"]):
            if (len(blob) - dense_off) % CHUNK + rb > CHUNK:
                blob += bytes(-(len(blob) - dense_off) % CHUNK)
            if L["wptr"] is None:
                L["wptr"] = len(blob)
            blob += struct.pack("<h", b) + pack_nibbles(nib_signmag(w) for w in row)
    while len(blob) % BLOCK:
        blob.append(0)
    blob_banks = (dense_off + 0xFFFF) >> 16

    # ---- how much code the IIgs will generate -------------------------------
    code_bank = BLOB_BANK + blob_banks
    bank, off, total_code, total_bits, nweights, nzero = code_bank, 0, 0, 0, 0, 0
    per_layer = []
    for L in layers:
        lb = 0
        if L["nin"] <= 128:                           # pea/pld once for a one-page layer
            off += 4
            total_code += 4
        for row, b in zip(L["W"], L["B"]):
            if off >= 0xF000:
                bank, off = bank + 1, 0
                total_code += 4
            n, bits = neuron_code_size(row, b, L["shift"], L["nin"])
            off += n
            total_code += n
            lb += bits
            nweights += len(row)
            nzero += sum(1 for w in row if w == 0)
        off += 1                                      # rtl
        total_code += 1
        per_layer.append(lb)
        total_bits += lb
    top_bank = bank
    print(f"blob {len(blob)} bytes, code {total_code} bytes, banks up to ${top_bank:02X}, zero weights {nzero}/{nweights}")
    # banks $02-$11 are what a 1 megabyte card adds to a 256K ROM 01 machine (1.25 megabytes in all)
    assert top_bank <= 0x11, "this does not fit an Apple IIgs with 1.25 megabytes"
    need_k = (top_bank + 1) * 64 if top_bank > 1 else 128
    # a ROM 3 has 1 megabyte in banks $00-$0F; a ROM 01 has $00-$01 and its card from $02 (and 128K in $E0-$E1)
    need = next(t for k, t in ((512, "512K"), (768, "768K"), (1024, "1 megabyte (ROM 3) or 1.25 (ROM 01)"), (1152, "1.25 megabytes")) if need_k <= k)
    n_all = nweights + len(eq) * HQ + len(emb) * DEMB

    # ---- bank-0 file ----------------------------------------------------------
    d0 = bytearray(D0_END - HDR)

    def put(addr, data):
        d0[addr - HDR:addr - HDR + len(data)] = data

    def sext(n):
        return n - 16 if n >= 8 else n
    put(LOTBL, b"".join(struct.pack("<h", sext(b & 15)) for b in range(256)))
    put(HITBL, b"".join(struct.pack("<h", sext(b >> 4)) for b in range(256)))
    scale = TEMPERATURE * (1 << cfg["SL"])
    gum = [round(scale * -math.log(-math.log((k + 0.5) / 256))) for k in range(256)]
    put(GUMBEL, b"".join(struct.pack("<h", g) for g in gum))
    put(BQ, b"".join(struct.pack("<h", b) for b in bq))
    addr = TEXTS
    info = (f"{n_all:,} 4-bit weights. {d.n_vocab:,} words. "
            f"{total_code // 1024}K of code, {total_bits:,} additions a word.\r")
    assert len(info) <= 80
    info_addr = addr
    put(addr, info.encode("ascii") + b"\0")
    addr += len(info) + 1
    mem_addr = addr
    mem = f"\rNot enough memory: Cortland needs an Apple IIgs with {need}."
    put(addr, mem.encode("ascii") + b"\0")
    addr += len(mem) + 1
    assert addr <= D0_END, "bank-0 file too big"
    d0 = d0[:((addr - HDR + BLOCK - 1) // BLOCK) * BLOCK]
    d0_blocks = len(d0) // BLOCK
    blob_first = 0                            # (the blob follows this file on the disk, wherever that is)

    hdr = struct.pack("<2s7H", b"CL", d0_blocks, blob_first, dense_off // BLOCK, top_bank, d.n_out, d.n_vocab, info_addr)
    hdr += struct.pack("<II", (BLOB_BANK << 16) + eq_off, (BLOB_BANK << 16) + emb_off)
    hdr += struct.pack("<11H", HQ * 2, qshift, cfg["SQ"], NCTX, DEMB * 2, DEMB // 2, NPOS,
                       XVEC + HQ * 2, (NCTX - 1) * DEMB * 2, XVEC + (HQ + NCTX * DEMB) * 2, code_bank)
    assert len(hdr) == 0x2E
    hdr += struct.pack("<HI", mem_addr, (BLOB_BANK << 16) + voc_off)
    hdr += struct.pack("<6H", D.F_PAIR, D.F_TRI, D.F_HIST, D.F_OOV, D.F_MEM, D.F_PREV)
    assert len(hdr) == 0x40
    assert len(hdr) <= 0x40
    put(HDR, hdr)
    for i, L in enumerate(layers):
        put(HDR + 0x70, struct.pack("<3H", d.n_both, d.n_gap, (len(blob) - dense_off) // BLOCK))
        put(HDR + 0x40 + 16 * i, struct.pack("<5HIH", L["nin"], L["nout"], L["inbase"], L["outbase"],
                                             0xFFFF if L["shift"] is None else L["shift"],
                                             (BLOB_BANK << 16) + L["wptr"], L["rowbytes"]))
    open(os.path.join(out, "data0.bin"), "wb").write(d0)
    open(os.path.join(out, "blob.bin"), "wb").write(blob)
    stats = dict(cfg=cfg, weights=n_all, dense_weights=nweights, dense_zero=nzero, adds_per_word=total_bits,
                 adds_per_layer=per_layer, code_bytes=total_code, code_bank=code_bank, top_bank=top_bank, memory=need,
                 blob_bytes=len(blob), data0_bytes=len(d0), vocab=d.n_vocab, n_out=d.n_out, features=D.NFEAT,
                 intents=len(d.intents), sl=cfg["SL"], temperature=TEMPERATURE,
                 disk_blocks=d0_blocks + len(blob) // BLOCK, kb=D.KB)
    json.dump(stats, open(os.path.join(out, "model.json"), "w"), indent=1)
    print(info.strip())
    print(f"data0 {len(d0)} bytes, blob {len(blob)} bytes ({blob_banks} banks), code banks ${code_bank:02X}-${top_bank:02X}, "
          f"{stats['disk_blocks']} blocks on disk; {100 * nzero // nweights}% of dense weights are zero")


if __name__ == "__main__":
    main()
