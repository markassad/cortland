#!/usr/bin/env python3
"""
check.py - compare the Apple IIgs (run in MAME) with the Python reference.

    check.py expect MESSAGES.txt BUILD_DIR     print the replies the reference gives
    check.py compare EXPECT.txt GOT.txt        compare with what mame_chat.lua wrote down
    check.py phrasing TESTS.txt BUILD_DIR      questions worded in unusual ways: how many does it get?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    if sys.argv[1] == "expect":
        from infer import Cortland
        c = Cortland(sys.argv[3])
        for m in open(sys.argv[2]).read().splitlines():
            if m:
                print(m + "\t" + c.reply(m)[1])
        return
    if sys.argv[1] == "phrasing":
        from infer import Cortland
        ok = n = 0
        for line in open(sys.argv[2]):
            if line.startswith("#") or "|" not in line:
                continue
            q, want = (x.strip() for x in line.split("|"))
            reply = Cortland(sys.argv[3]).reply(q)[1]          # a fresh conversation for each
            good = want == "?" or want in reply
            ok += good
            n += 1
            if not good and "-q" not in sys.argv:
                print(f"MISSED {q!r}\n   -> {reply}")
        print(f"{ok} of {n} unusually worded questions answered right")
        return
    want = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]
    got, boot = [], []
    for l in open(sys.argv[3]):
        if l.startswith("#"):
            boot.append(l.rstrip())
        elif l.strip():
            got.append(l.rstrip("\n").split("\t"))
    print("\n".join(boot))
    bad, secs, words = 0, 0.0, 0
    for (m, w), g in zip(want, got):
        t, gm, gr = (g + ["", ""])[:3]
        if " ".join(gr.split()) != " ".join(w.split()):   # the screen wraps long replies
            bad += 1
            print(f"DIFFERENT for {m!r}:\n   IIgs:   {gr}\n   Python: {w}")
        secs += float(t)
        words += len(w.split())
    if len(got) != len(want):
        bad += 1
        print(f"{len(got)} replies from the IIgs, {len(want)} expected")
    print(f"{len(want) - bad} of {len(want)} replies identical; {words / max(secs, 0.01):.1f} words a second "
          f"({secs / max(len(got), 1):.1f} s a reply)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
