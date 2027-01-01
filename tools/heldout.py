#!/usr/bin/env python3
"""
heldout.py - ask a trained Tech model the 866 questions that training never saw (one for each fact).

    heldout.py BUILD_DIR [-v]      BUILD_DIR as written by tools/export.py

The same whole-number arithmetic as tools/infer.py, done for all the questions at once.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from infer import MAXREPLY, Cortland  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def answer_all(c, questions):
    """What c.reply() would say to each question as the first message of a chat, for all of them together."""
    layers = [(np.array([w for _, w in rows], np.int64), np.array([b for b, _ in rows], np.int64), shift)
              for rows, shift in c.layers]
    embs = np.array([c.emb(t) for t in range(c.n_out)], np.int64)
    enc, state = [], []
    for q in questions:
        c.name, c.prev = None, []
        enc.append(c.encode(q))
        state.append((c.oov, c.last))
    enc, n = np.array(enc, np.int64), len(questions)
    ctx, toks, live = np.zeros((n, c.nctx), np.int64), [[] for _ in range(n)], np.ones(n, bool)
    for t in range(MAXREPLY):
        pos = np.tile([15 if i < t else 0 for i in range(c.npos)], (n, 1))
        x = np.concatenate([enc, embs[ctx].reshape(n, -1), pos], 1)
        for w, b, shift in layers:
            x = x @ w.T + b
            if shift is not None:
                x = np.clip(x >> shift, 0, 15)
        tok = x.argmax(1)                       # (the first of equals, as in infer.py)
        live &= tok != 0
        for i in np.flatnonzero(live):
            toks[i].append(int(tok[i]))
        if not live.any():
            break
        ctx = np.concatenate([tok[:, None], ctx[:, :-1]], 1)
    return toks


def main():
    data = json.load(open(os.path.join(ROOT, "train", "kb_questions.json")))
    c = Cortland(sys.argv[1])
    got = answer_all(c, [x["held"] for x in data])
    for i in range(0, len(data), len(data) // 6):            # the short cut must agree with the long way
        c.name, c.prev = None, []
        assert c.reply(data[i]["held"])[0] == got[i], data[i]["held"]
    said = [" ".join(c.words[t] for t in g) for g in got]
    flat = lambda s: "".join(ch for ch in s.lower() if ch.isalnum())
    miss = [(x["held"], s, x["answer"]) for x, s in zip(data, said) if flat(s) != flat(x["answer"])]
    if "-v" in sys.argv:
        for q, r, a in miss[:60]:
            print(f"{q!r}\n   said   {r}\n   wanted {a}")
    ok = len(data) - len(miss)
    print(f"{ok} of {len(data)} held-out questions answered exactly right ({100 * ok / len(data):.1f}%)")


if __name__ == "__main__":
    main()
