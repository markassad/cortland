#!/usr/bin/env python3
"""
mkdisk.py - build the 800K boot disk.

    mkdisk.py BUILD_DIR MODEL_DIR [MODEL_DIR] OUT.2mg OUT.po

BUILD_DIR holds boot.bin, cortland.bin, splash.bin, uidata.bin and ui_tech.bin /
ui_games.bin; each MODEL_DIR holds the data0.bin and blob.bin of one model
(tools/export.py).  A screen at the start asks which one to load.

    block 0        the boot block
    1-16           the program
    17-48          the loading picture
    49-51          the font; its last four bytes say where each model starts
    52-59, 60-67   the chat screen of each model
    68-77          the screen that asks which model to load
    78 on          for each model: its bank-0 file, then its weights

There is no file system: the disk only boots.
"""
import json
import os
import struct
import sys

BLOCK, NBLOCKS, PROG_BLOCKS, SPLASH_BLOCKS, FONT_BLOCKS, UI_BLOCKS = 512, 1600, 16, 32, 3, 8
PICK_BLOCKS = 10
MODELTAB = 0x5FC        # in the font's blocks: the first block of each model


def main():
    build, models, out2mg, outpo = sys.argv[1], sys.argv[2:-2], sys.argv[-2], sys.argv[-1]
    assert 1 <= len(models) <= 2
    rd = lambda *p: open(os.path.join(*p), "rb").read()
    boot, prog, splash, font = (rd(build, f) for f in ("boot.bin", "cortland.bin", "splash.bin", "uidata.bin"))
    assert len(boot) <= BLOCK and boot[0] == 1
    assert len(prog) <= PROG_BLOCKS * BLOCK, "program too big: raise PROGBLKS in boot.s and here"
    assert len(splash) <= SPLASH_BLOCKS * BLOCK and len(font) == FONT_BLOCKS * BLOCK
    disk = bytearray(NBLOCKS * BLOCK)

    def put(block, data, room=None):
        assert room is None or len(data) <= room * BLOCK
        assert block * BLOCK + len(data) <= len(disk), "the disk is full"
        disk[block * BLOCK:block * BLOCK + len(data)] = data
        return block + (room if room else (len(data) + BLOCK - 1) // BLOCK)

    put(0, boot)
    put(1, prog)
    at = put(1 + PROG_BLOCKS, splash, SPLASH_BLOCKS)
    font_at = at
    at += FONT_BLOCKS
    starts, names = [], []
    for k in range(2):
        kb = json.load(open(os.path.join(models[k], "model.json")))["kb"] if k < len(models) else "tech"
        names.append(kb)
        at = put(at, rd(build, f"ui_{kb}.bin"), UI_BLOCKS)
    at = put(at, rd(build, "pick.bin"), PICK_BLOCKS)
    for m in models:
        starts.append(at)
        at = put(at, rd(m, "data0.bin"))
        at = put(at, rd(m, "blob.bin"))
    font = bytearray(font)
    struct.pack_into("<2H", font, MODELTAB, *(starts + [0])[:2])
    put(font_at, font)
    header = struct.pack("<4s4sHHIIIII", b"2IMG", b"CLLM", 64, 1, 1, 0, NBLOCKS, 64, len(disk)) + bytes(32)
    open(out2mg, "wb").write(header + disk)
    open(outpo, "wb").write(disk)
    print(f"{out2mg}: {' + '.join(names[:len(models)])}, {at} of {NBLOCKS} blocks used ({at * BLOCK // 1024}K)")


if __name__ == "__main__":
    main()
