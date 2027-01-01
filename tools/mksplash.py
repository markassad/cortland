#!/usr/bin/env python3
"""
mksplash.py - draw the loading screen and pack it for the disk.

    mksplash.py OUT.bin [PREVIEW.png]

The picture is a Super Hi-Res screen exactly as it sits in bank $E1 from $2000
to $9FFF: 200 lines of 160 bytes (two pixels a byte, 16 colours), then one
control byte per line (which of 16 palettes the line uses), then 16 palettes
of 16 colours (12 bits each).  The 16 palettes are what make the smooth
background: each band of the screen has its own two background shades.

Colours 10-15 are used only by the lines of the network.  The IIgs rotates
those six palette entries while it loads, so light runs along the lines.

File: word 0 = length in blocks, then run-length packed data (src/cortland.s,
"unpack"):  a byte 0-127: that many + 1 bytes follow as they are;
            a byte 128-255: the next byte, repeated (byte - 127) times.
"""
import struct
import sys
import zlib

import numpy as np

W, H = 320, 200
MAXBLOCKS = 32            # SPLBLKS in src/cortland.s, SPLASH_BLOCKS in mkdisk.py

BG, BG2, TITLE, DARK, WHITE, GREY, GREEN, RED, DKRED, AMBER, CYC = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
NCYC = 6
BAR_X0, BAR_X1, BAR_Y0, BAR_Y1 = 40, 280, 165, 172     # the part the IIgs fills in (gbar in cortland.s)

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110", "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110", "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111", "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001", "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "W": "10001 10001 10001 10101 10101 11011 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100",
    "g": "00000 00000 01111 10001 01111 00001 01110", "s": "00000 00000 01111 10000 01110 00001 11110",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def rgb(r, g, b):
    return (r << 8) | (g << 4) | b


def build():
    px = np.zeros((H, W), dtype=np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]

    # ---- background: 16 bands, each dithered from its own shade to the next
    band = yy * 16 // H
    frac = yy * 16 / H - band
    thresh = np.array([[1, 5], [7, 3], [2, 6], [8, 4]])[yy & 3, xx & 1] / 9.0
    px[:] = np.where(frac > thresh, BG2, BG)

    def disc(cx, cy, r, c, mask=None):
        m = (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r
        if mask is not None:
            m &= mask
        px[m] = c

    def text(s, x, y, c, scale=1, skip=""):
        for ch in s:
            if ch not in skip:
                for r, row in enumerate(FONT[ch].split()):
                    for k, bit in enumerate(row):
                        if bit == "1":
                            px[y + r * scale:y + (r + 1) * scale, x + k * scale:x + (k + 1) * scale] = c
            x += 6 * scale

    def width(s, scale=1):
        return len(s) * 6 * scale - scale

    # ---- the network: every node of a layer joined to every node of the next
    xs = [30, 95, 160, 225, 290]
    counts = [4, 6, 7, 6, 3]
    top, bot = 74, 146
    nodes = []
    for x, n in zip(xs, counts):
        span = (bot - top) * (n - 1) / 6
        nodes.append([(x, round((top + bot) / 2 - span / 2 + span * i / max(n - 1, 1))) for i in range(n)])
    for a, b in zip(nodes, nodes[1:]):
        for (x0, y0) in a:
            for (x1, y1) in b:
                for x in range(x0, x1 + 1):
                    y = round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
                    px[y, x] = CYC + (x // 5) % NCYC
    for layer in nodes:
        for (x, y) in layer:
            disc(x, y, 5, DARK)
            disc(x, y, 4, WHITE)
            disc(x, y, 3, AMBER)

    # ---- the title, with an apple for its O
    S = 5
    tx = (W - width("CORTLAND", S)) // 2
    ty = 14
    text("CORTLAND", tx + 2, ty + 2, DARK, S, skip="O")
    text("CORTLAND", tx, ty, TITLE, S, skip="O")
    ax, ay = tx + 6 * S + 12, ty + 20                     # middle of the O
    disc(ax + 2, ay + 2, 15, DARK)
    body = ((xx - ax) / 15.0) ** 2 + ((yy - ay) / 14.0) ** 2 <= 1
    body &= ~((xx - ax) ** 2 + (yy - (ay - 17)) ** 2 <= 25)          # the dip at the top
    px[body] = RED
    px[body & (((xx - (ax - 4)) / 15.0) ** 2 + ((yy - (ay - 3)) / 14.0) ** 2 > 1)] = DKRED    # shade, lower right
    disc(ax - 6, ay - 5, 2, WHITE, body)                  # a highlight
    for i in range(7):                                    # the stalk
        px[ay - 12 - i, ax + i // 3:ax + i // 3 + 2] = DARK
    leaf = ((xx - (ax + 9)) / 6.0) ** 2 + ((yy - (ay - 17)) / 3.0) ** 2 <= 1
    px[leaf] = GREEN

    sub = "A TINY LANGUAGE MODEL FOR THE APPLE IIgs"
    text(sub, (W - width(sub)) // 2 + 1, 57, DARK)
    text(sub, (W - width(sub)) // 2, 56, WHITE)

    # ---- the progress bar (empty) and its caption
    px[BAR_Y0 - 3:BAR_Y1 + 3, BAR_X0 - 3:BAR_X1 + 3] = GREY
    px[BAR_Y0 - 2:BAR_Y1 + 2, BAR_X0 - 2:BAR_X1 + 2] = DARK
    cap = "LOADING WEIGHTS AND BUILDING THE NETWORK"
    text(cap, (W - width(cap)) // 2, 182, GREY)

    # ---- palettes
    def shade(p):
        t = min(p, 16) / 16
        return rgb(round(1 + 5 * t), round(0 + 1 * t), round(4 + 4 * t))
    pulse = [rgb(2, 3, 7), rgb(2, 3, 7), rgb(2, 4, 8), rgb(3, 6, 10), rgb(5, 10, 14), rgb(12, 15, 15)]
    title = [rgb(15, 15, 10), rgb(15, 14, 5), rgb(15, 11, 2), rgb(15, 8, 1)]
    pals = []
    for p in range(16):
        pals.append([shade(p), shade(p + 1), title[min(p, 3)], rgb(0, 1, 2), rgb(15, 15, 15), rgb(9, 11, 13),
                     rgb(3, 14, 5), rgb(13, 2, 3), rgb(8, 1, 2), rgb(15, 11, 3)] + pulse)
    scb = [y * 16 // H for y in range(H)]                 # 320 mode, palette = band
    return px, scb, pals


def screen_bytes(px, scb, pals):
    out = bytearray()
    for row in px:
        out += bytes((int(row[i]) << 4) | int(row[i + 1]) for i in range(0, W, 2))
    out += bytes(scb) + bytes(56)
    for pal in pals:
        out += b"".join(struct.pack("<H", c) for c in pal)
    assert len(out) == 0x8000
    return bytes(out)


def pack(data):
    out, i, lit = bytearray(), 0, bytearray()

    def flush():
        nonlocal lit
        while lit:
            out.append(min(len(lit), 128) - 1)
            out.extend(lit[:128])
            lit = lit[128:]
    while i < len(data):
        n = 1
        while i + n < len(data) and data[i + n] == data[i] and n < 128:
            n += 1
        if n >= 3:
            flush()
            out += bytes([127 + n, data[i]])
        else:
            lit += data[i:i + n]
        i += n
    flush()
    return bytes(out)


def unpack(p):
    out, i = bytearray(), 0
    while i < len(p):
        c = p[i]
        if c < 128:
            out += p[i + 1:i + 2 + c]
            i += 2 + c
        else:
            out += bytes([p[i + 1]]) * (c - 127)
            i += 2
    return bytes(out)


def png(px, scb, pals, path, scale=2):
    rows = bytearray()
    for y in range(H):
        line = bytearray()
        for x in range(W):
            c = pals[scb[y]][px[y, x]]
            line += bytes([(c >> 8) * 17, ((c >> 4) & 15) * 17, (c & 15) * 17]) * scale
        rows += (b"\0" + line) * scale

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W * scale, H * scale, 8, 2, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))


def main():
    px, scb, pals = build()
    raw = screen_bytes(px, scb, pals)
    packed = pack(raw)
    assert unpack(packed) == raw
    blocks = (2 + len(packed) + 511) // 512
    assert blocks <= MAXBLOCKS, f"the picture packs to {blocks} blocks; {MAXBLOCKS} is the limit"
    data = struct.pack("<H", blocks) + packed
    open(sys.argv[1], "wb").write(data + bytes(blocks * 512 - len(data)))
    if len(sys.argv) > 2:
        png(px, scb, pals, sys.argv[2])
    print(f"{sys.argv[1]}: loading screen, {len(packed)} bytes packed, {blocks} blocks")


if __name__ == "__main__":
    main()
