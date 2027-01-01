#!/usr/bin/env python3
"""
mkui.py - the chat screen: its font and its picture.

    mkui.py UIDATA.bin UI_TECH.bin UI_GAMES.bin PICK.bin [PREVIEW.png]

The chat screen is a Super Hi-Res screen that mixes the two modes line by line:
the header is 320 pixels wide with 16 colours, everything below it 640 pixels
wide with 4 colours a line (sharp text).  Every line also picks one of 16
palettes, which is how a grey bubble and a blue one can share a 4-colour screen:
their lines use different palettes.

UIDATA.bin (loaded at $3800, see src/cortland.s):
    768 bytes   the font: 96 characters from space, 8 rows each, left pixel = bit 7
     96 bytes   how far each character moves the pen (the font is proportional)
    512 bytes   a table that doubles every bit of a byte (640 mode is 2 bits a pixel)
UI_*.bin        the empty chat screen of each of the two models, packed like the loading picture (mksplash.py)
PICK.bin        the screen that asks which model to load, packed the same way

The font is font8x8_basic by Daniel Hepper (public domain, from the public
domain IBM VGA font), with each character moved to the left edge of its cell
and given its own width.

The bubble code at the bottom is the specification for the 65816 code: it is
used to draw the preview, and it does the same steps in the same order.
"""
import os
import re
import struct
import sys

import numpy as np

from mksplash import pack, unpack, png

W, H = 640, 200
HEADER_LINES = 16             # 320 mode
CHAT_TOP, CHAT_BOT = 18, 170  # chat lines [top, bot)
FIELD_TOP, FIELD_BOT = 173, 197
INPUT_Y, INPUT_X = 181, 76    # where typed text goes
INPUT_MAX = 520               # typed text is not drawn past this pixel (the send button is there)
COL0, COL1 = 12, 148          # the column the conversation sits in, in bytes (4 pixels)
BOT_X0, USER_XR, MAXW = COL0, COL1, 124
IND_BOT, IND_USER = 6, 2      # where text starts inside a message: after the icon / after the padding
ROW, PAD, GAP = 9, 3, 4       # lines: a row of text, above and below the text, between messages
P_BOT, P_USER, P_INPUT, P_HEAD = 0, 1, 2, 3
ICON = chr(127)               # the mark in front of Cortland's replies: the last character of the font


def load_font():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "font8x8_basic.h")).read()
    rows = re.findall(r"\{\s*((?:0x[0-9A-Fa-f]{2},?\s*){8})\}", src)
    assert len(rows) == 128
    glyphs, widths = [], []
    for code in range(32, 128):
        g = [int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", rows[code])]
        if code == 127:                                      # Cortland's mark: a small apple
            g = [0b00001100, 0b00011000, 0b01101100, 0b11111110, 0b11111110, 0b11111110, 0b01111100, 0b00101000]
            g = [int(f"{b:08b}"[::-1], 2) for b in g]
        g = [int(f"{b:08b}"[::-1], 2) for b in g]            # bit 7 = left
        used = 0
        for b in g:
            used |= b
        if used:
            while not used & 0x80:                           # to the left edge
                g = [(b << 1) & 0xFF for b in g]
                used = (used << 1) & 0xFF
            w = 8 - (used & -used).bit_length() + 1
            widths.append(min(w + 1, 8))
        else:
            widths.append(4)
        glyphs.append(g)
    return glyphs, widths


GLYPHS, WIDTHS = load_font()


def text_width(s):
    return sum(WIDTHS[ord(c) - 32] for c in s)


class Screen:
    def __init__(self):
        self.px = np.zeros((H, W), dtype=np.uint8)      # 640 wide; 320-mode lines use even columns, values 0-15
        self.scb = [0x80 | P_BOT] * H

    def fill(self, y0, y1, b0, b1, c):
        """Lines [y0,y1), bytes [b0,b1), colour c (640 mode)."""
        if b1 > b0:
            self.px[y0:y1, b0 * 4:b1 * 4] = c

    def glyph(self, ch, x, y, c):
        g = GLYPHS[ord(ch) - 32]
        for r in range(8):
            for k in range(8):
                if g[r] & (0x80 >> k) and x + k < W:
                    self.px[y + r, x + k] = c
        return x + WIDTHS[ord(ch) - 32]

    def text(self, s, x, y, c):
        for ch in s:
            x = self.glyph(ch, x, y, c)
        return x

    def text320(self, s, x, y, c):
        """A 320-mode line: x in 320 pixels, every font pixel one (wide) pixel."""
        for ch in s:
            g = GLYPHS[ord(ch) - 32]
            for r in range(8):
                for k in range(8):
                    if g[r] & (0x80 >> k):
                        self.px[y + r, (x + k) * 2:(x + k) * 2 + 2] = c
            x += WIDTHS[ord(ch) - 32]
        return x

    def scroll(self, n):
        self.px[CHAT_TOP:CHAT_BOT - n] = self.px[CHAT_TOP + n:CHAT_BOT]
        self.scb[CHAT_TOP:CHAT_BOT - n] = self.scb[CHAT_TOP + n:CHAT_BOT]
        self.px[CHAT_BOT - n:CHAT_BOT] = 0
        self.scb[CHAT_BOT - n:CHAT_BOT] = [0x80 | P_BOT] * n

    def bytes(self):
        out = bytearray()
        for y in range(H):
            row = self.px[y]
            if self.scb[y] & 0x80:
                out += bytes((int(row[i]) << 6) | (int(row[i + 1]) << 4) | (int(row[i + 2]) << 2) | int(row[i + 3])
                             for i in range(0, W, 4))
            else:
                out += bytes((int(row[i]) << 4) | int(row[i + 2]) for i in range(0, W, 4))
        out += bytes(self.scb) + bytes(56)
        for pal in PALETTES:
            out += b"".join(struct.pack("<H", c) for c in pal)
        assert len(out) == 0x8000
        return bytes(out)


def four(c0, c1, c2, c3):
    return [c0, c1, c2, c3] * 4       # 640 mode: each of the four pixels of a byte has its own four entries


BG = 0x222                            # the dark grey of a modern chat page
PALETTES = [four(BG, 0x333, 0xE74, 0xEEE),            # Cortland's lines: text, and orange for its mark
            four(BG, 0x334, 0x99A, 0xFFF),            # your lines: a soft grey bubble
            four(BG, 0x334, 0x889, 0xFFF),            # the composer
            #  page  white  grey   red    dkred  leaf   stalk  orange                       line
            [BG, 0xFFF, 0x99A, 0xD33, 0x912, 0x4D5, 0x642, 0xE74, 0, 0, 0, 0, 0, 0, 0x333, 0x666]]
PALETTES += [four(BG, 0x334, 0xE74, 0xFFF),          # the picker: the chosen card (orange edge, white text)
             four(BG, 0x223, 0x445, 0x889),           # the other card
             four(BG, BG, BG, BG)]                    # a line that is not shown
PALETTES += [four(BG, 0x333, 0xE74, 0xEEE)] * 9
P_SEL, P_DIM, P_HIDE = 4, 5, 6
CARDS = (58, 108)                     # first line of each card
CARD_H = 42
BACK_Y = 180                          # "Esc: back to your chat", only shown when there is a chat
PLACEHOLDER = "Ask anything"
HEADING = "How can I help you today?"
MODELS = {"tech": ("Tech", "Ask about the Apple IIgs, its hardware, the 65816 or Applesoft BASIC.", "Games"),
          "games": ("Games", "Ask about any Apple IIgs game: who made it, who published it and when.", "Tech")}


def apple320(s, ax, ay):
    """A small apple on 320-mode lines: colours 3-6 of the header palette."""
    for y in range(ay - 7, ay + 6):
        for x in range(ax - 7, ax + 8):
            dx, dy = (x - ax) / 5.2, (y - ay) / 5.0
            c = None
            if dx * dx + dy * dy <= 1 and not ((x - ax) ** 2 + (y - (ay - 6)) ** 2 <= 2):
                c = 4 if ((x - ax + 1.5) / 5.2) ** 2 + ((y - ay + 1) / 5.0) ** 2 > 1 else 3
            if ((x - (ax + 3)) / 2.4) ** 2 + ((y - (ay - 6)) / 1.2) ** 2 <= 1:
                c = 5
            if c is not None:
                s.px[y, x * 2:x * 2 + 2] = c
    s.px[ay - 6:ay - 4, ax * 2:ax * 2 + 2] = 6


def chrome(kb="tech"):
    name, subhead, other = MODELS[kb]
    s = Screen()
    # header: 320 mode, 16 colours.  The name of the model, the way chat pages show it.
    for y in range(HEADER_LINES):
        s.scb[y] = P_HEAD
    apple320(s, 12, 8)
    x = s.text320("Cortland", 24, 4, 1)
    x = s.text320(" " + name, x, 4, 2)
    for k in range(3):                                # a small "v", as on a model picker
        s.px[7 + k, (x + 5 + k) * 2:(x + 10 - k) * 2] = 2
    hint = "tab: models   esc: text"
    s.text320(hint, 312 - text_width(hint), 4, 15)
    # the empty page: a big heading (320-mode lines: wide letters) and a line under it
    for y in range(70, 82):
        s.scb[y] = P_HEAD
    s.text320(HEADING, (320 - text_width(HEADING)) // 2, 72, 1)
    s.text(subhead, (W - text_width(subhead)) // 2, 92, 2)
    more = "Press Tab to choose the other model."
    s.scb[104:114] = [0x80 | P_INPUT] * 10            # (the composer's palette: grey text)
    s.text(more, (W - text_width(more)) // 2, 105, 2)
    # the composer: a big rounded box with a round send button
    for y in range(CHAT_BOT, H):
        s.scb[y] = 0x80 | P_INPUT
    x0, x1 = COL0, COL1
    s.fill(FIELD_TOP, FIELD_BOT, x0, x1, 1)
    for k, inset in enumerate((5, 3, 2, 1, 1)):
        for y in (FIELD_TOP + k, FIELD_BOT - 1 - k):
            s.fill(y, y + 1, x0, x0 + inset, 0)
            s.fill(y, y + 1, x1 - inset, x1, 0)
    s.text("+", 56, INPUT_Y, 2)
    s.text(PLACEHOLDER, INPUT_X + 6, INPUT_Y, 2)          # (the caret stands in front of it)
    cx, cy = 556, 185                                 # send: a white disc with an arrow
    for y in range(cy - 8, cy + 9):
        for x in range(cx - 18, cx + 19):
            if ((x - cx) / 17.0) ** 2 + ((y - cy) / 7.6) ** 2 <= 1:
                s.px[y, x] = 3
    for k in range(5):                                # arrow head
        s.px[cy - 5 + k, cx - 2 * k - 1:cx + 2 * k + 1] = 1
    s.px[cy - 1:cy + 5, cx - 2:cx + 2] = 1            # arrow shaft
    return s


# ---------------------------------------------------------------- bubbles
class Message:
    """One message.  Words are added one at a time.  Yours sits in a bubble that grows with the
    words; Cortland's is plain text on the page behind its mark."""

    def __init__(self, s, y, user, x0):
        self.s, self.user, self.x0 = s, user, x0
        self.pal = P_USER if user else P_BOT
        self.ind = IND_USER if user else IND_BOT
        self.top = y
        self.y = y + PAD                              # top line of the current row of text
        self.need(PAD + ROW + PAD)
        self.x = (x0 + self.ind) * 4                  # pen, in pixels
        self.cur = x0                                 # bytes filled so far on this row
        self.wrapped = False
        self.first = True
        if not user:
            s.text(ICON, x0 * 4 + 4, self.y, 2)

    def need(self, lines):
        """Make sure the message has `lines` lines from its top; scroll the chat if it has not."""
        over = self.top + lines - CHAT_BOT
        if over > 0:
            self.s.scroll(over)
            self.top -= over
            self.y -= over
        for y in range(self.top, self.top + lines):
            self.s.scb[y] = 0x80 | self.pal

    def grow(self, to):
        """Fill the current row (and the rounded edge above and below it) out to byte `to`."""
        s, y = self.s, self.y
        if to <= self.cur:
            return
        a = self.cur
        if self.user:
            s.fill(y, y + ROW, a, to, 1)
            if not self.wrapped:                      # one row: the top edge follows
                s.fill(y - PAD + 1, y, a, to, 1)
                s.fill(y - PAD, y - PAD + 1, max(a - 1, self.x0 + 1), to - 1, 1)
            s.fill(y + ROW, y + ROW + PAD - 1, a, to, 1)
            s.fill(y + ROW + PAD - 1, y + ROW + PAD, max(a - 1, self.x0 + 1), to - 1, 1)
        self.cur = to

    def word(self, w, space=True):
        gap = 0 if self.first or not space else WIDTHS[0]
        limit = (self.x0 + MAXW - 2) * 4
        if self.x + gap + text_width(w) > limit and not self.first:
            self.grow(self.x0 + MAXW)                 # this row, and the ones above, become full width
            self.wrapped = True
            self.need(self.y - self.top + ROW + ROW + PAD)
            self.y += ROW                             # the old bottom edge becomes part of the new row
            self.cur = self.x0
            self.grow(self.x0 + MAXW)
            self.x = (self.x0 + self.ind) * 4
            self.first = True
            gap = 0
        self.x += gap
        end = self.x + text_width(w)
        self.grow(min((end + 3) // 4 + 2, self.x0 + MAXW))
        self.x = self.s.text(w, self.x, self.y, 3)
        self.first = False

    def end(self):
        return self.y + ROW + PAD + GAP               # where the next message starts


def say(s, y, text, user):
    if user:
        w = text_width(text)
        x0 = USER_XR - MAXW if w > (MAXW - 4) * 4 else USER_XR - ((w + 3) // 4 + 4)
        b = Message(s, y, True, x0)
    else:
        b = Message(s, y, False, BOT_X0)
    for w in text.split():
        b.word(w)
    return b.end()


def wide(s, text, x, y, c):
    """Text on 640-mode lines with every pixel doubled sideways: the look of the headings."""
    for ch in text:
        g = GLYPHS[ord(ch) - 32]
        for r in range(8):
            for k in range(8):
                if g[r] & (0x80 >> k):
                    s.px[y + r, x + 2 * k:x + 2 * k + 2] = c
        x += 2 * WIDTHS[ord(ch) - 32]


def picker():
    """The screen that asks which model to talk to.  The chosen card differs from the other only in
    the palette of its lines, so moving the choice is 84 bytes of work for the IIgs."""
    s = Screen()
    for y in range(8, 50):
        s.scb[y] = P_HEAD
    w = 24 + text_width("Cortland")
    apple320(s, 160 - w // 2 + 6, 20)
    s.text320("Cortland", 160 - w // 2 + 20, 16, 1)
    q = "Who would you like to talk to?"
    s.text320(q, (320 - text_width(q)) // 2, 36, 2)
    b0, b1 = 22, 138
    for n, (top, name, lines) in enumerate((
            (CARDS[0], "Tech", ("The Apple IIgs and its hardware, the 65816 and the sound chip,", "writing software, and Applesoft BASIC.")),
            (CARDS[1], "Games", ("328 Apple IIgs games: what they are, who made them,", "who published them and when.")))):
        s.scb[top:top + CARD_H] = [0x80 | (P_DIM if n else P_SEL)] * CARD_H
        for y in range(top, top + CARD_H):
            inset = {0: 2, 1: 1}.get(min(y - top, top + CARD_H - 1 - y), 0)
            s.fill(y, y + 1, b0 + inset, b1 - inset, 2)                      # the edge
            if top < y < top + CARD_H - 1:
                s.px[y, (b0 + inset) * 4 + 2:(b1 - inset) * 4 - 2] = 1       # the inside
        wide(s, str(n + 1), b0 * 4 + 20, top + 7, 2)
        wide(s, name, b0 * 4 + 52, top + 7, 3)
        for k, line in enumerate(lines):
            s.text(line, b0 * 4 + 52, top + 20 + 10 * k, 3)
    hint = "Arrow keys to choose, Return to start"
    s.scb[160:172] = [0x80 | P_INPUT] * 12
    s.text(hint, (W - text_width(hint)) // 2, 162, 2)
    back = "Esc: back to your chat"
    s.scb[BACK_Y:BACK_Y + 9] = [0x80 | P_HIDE] * 9
    s.text(back, (W - text_width(back)) // 2, BACK_Y, 2)
    return s


def expand_table():
    out = bytearray()
    for b in range(256):
        v = 0
        for k in range(8):
            if b & (0x80 >> k):
                v |= 3 << (14 - 2 * k)
        out += bytes([v >> 8, v & 255])               # left byte first
    return bytes(out)


def main():
    data = b"".join(bytes(g) for g in GLYPHS) + bytes(WIDTHS) + expand_table()
    assert len(data) == 768 + 96 + 512
    open(sys.argv[1], "wb").write(data + bytes(-len(data) % 512))
    for kb, path in (("tech", sys.argv[2]), ("games", sys.argv[3]), ("pick", sys.argv[4])):
        s = picker() if kb == "pick" else chrome(kb)
        raw = s.bytes()
        packed = pack(raw)
        assert unpack(packed) == raw
        blocks = (2 + len(packed) + 511) // 512
        assert blocks <= (10 if kb == "pick" else 8), blocks
        out = struct.pack("<H", blocks) + packed
        open(path, "wb").write(out + bytes(blocks * 512 - len(out)))
        print(f"{path}: chat screen, {len(packed)} bytes packed, {blocks} blocks; font {len(data)} bytes")
        if len(sys.argv) > 5:
            shot(s, sys.argv[5].replace(".png", f"_{kb}.png"))
    s = chrome("tech")
    if len(sys.argv) > 5:                             # a preview with a conversation in it
        s.px[CHAT_TOP:CHAT_BOT] = 0
        s.scb[CHAT_TOP:CHAT_BOT] = [0x80 | P_BOT] * (CHAT_BOT - CHAT_TOP)
        y = CHAT_TOP + 2
        for user, text in ((True, "what is the sound chip"),
                           (False, "The IIgs has an Ensoniq 5503 DOC, a wavetable synthesizer chip."),
                           (True, "what does xba do"),
                           (False, "XBA stands for exchange B and A. It swaps the high byte and the low byte of the accumulator."),
                           (True, "how do i clear the screen in applesoft"),
                           (False, "HOME clears all text in the text window and moves the cursor to the upper left."),
                           (True, "thanks!"),
                           (False, "You are welcome!")):
            y = say(s, y, text, user)
        s.px[INPUT_Y - 1:INPUT_Y + 9, INPUT_X - 4:INPUT_X + 200] = 1
        x = s.text("how many colors does the iigs have", INPUT_X, INPUT_Y, 3)
        s.px[INPUT_Y - 1:INPUT_Y + 9, x + 1:x + 3] = 3
        shot(s, sys.argv[5])


def shot(s, path):
    import zlib
    rows = bytearray()
    for yy in range(H):
        pal = PALETTES[s.scb[yy] & 15]
        line = bytearray()
        for xx in range(W):
            c = pal[s.px[yy, xx]]
            line += bytes([(c >> 8) * 17, ((c >> 4) & 15) * 17, (c & 15) * 17])
        rows += (b"\0" + line) * 2                   # 640 x 400 on a modern screen

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H * 2, 8, 2, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))


if __name__ == "__main__":
    main()
