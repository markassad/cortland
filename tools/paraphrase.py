#!/usr/bin/env python3
"""
paraphrase.py - have Claude think of other ways to ask about each fact (for training only).

    paraphrase.py sample N OUT.json     ask about N facts picked at random now, and report the cost
    paraphrase.py submit ID_FILE        ask about every fact, as a batch (half the price)
    paraphrase.py fetch ID_FILE OUT.json  the batch's progress, and its results once it has ended
    paraphrase.py keep OUT.json         make train/kb_questions.json of them, one question a fact held back

Uses the `ant` command and its sign-in.  Claude only writes questions; the answers stay ours.
The questions in tools/phrasing_*.txt are the test: they are never sent, and a question that
comes back the same as one of them is dropped.
"""
import concurrent.futures as cf
import json
import os
import random
import subprocess
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "train"))
import data as D  # noqa: E402

MODEL = "claude-opus-5-6"
PRICE = (4.0, 20.0)          # dollars per million tokens in, out (half that in a batch)
PER_REQUEST, WANT = 12, 24
SYSTEM = f"""You write practice questions for a very small language model that answers questions about the \
Apple IIgs computer. It has to recognise what a person is asking however they put it.

For each fact you get its answer and a few ways of asking that we already have. Write {WANT} more ways a \
real person might type a question whose right answer is that answer.

Make them differ from each other and from ours in wording and in shape: full questions, a few keywords, \
requests ("tell me..."), the subject first ("the sound chip, how many voices"), someone describing what \
they want to do without knowing the name for it, casual typing. Use everyday words and avoid rare ones. \
At most 12 words each. Lower case, no punctuation except + # $ and digits where the subject needs them.

Each question must make sense on its own, without the other facts or the answer in view, and must be \
specific enough that this answer is the one it calls for. Do not ask about things the answer does not say."""
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["facts"], "properties": {"facts": {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["id", "questions"],
                               "properties": {"id": {"type": "integer"},
                                              "questions": {"type": "array", "items": {"type": "string"}}}}}}}


def body(facts):
    text = json.dumps([{"id": i, "answer": a, "we_have": [D.expand(p)[0] for p in pats[:5]]} for i, pats, a in facts], indent=1)
    return dict(model=MODEL, max_tokens=16000, system=SYSTEM, messages=[{"role": "user", "content": text}],
                output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}})


def ask(facts):
    with tempfile.TemporaryFile("w+") as f:           # (ant wants the whole body ready when it starts)
        json.dump(body(facts), f)
        f.seek(0)
        r = subprocess.run(["ant", "messages", "create", "--format", "json"], stdin=f, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ant: " + (r.stderr or r.stdout)[:600])
    m = json.loads(r.stdout)
    if m["stop_reason"] != "end_turn":
        print("stopped early:", m["stop_reason"])
        return {}, m["usage"]
    text = "".join(b["text"] for b in m["content"] if b["type"] == "text")
    return {f["id"]: f["questions"] for f in json.loads(text)["facts"]}, m["usage"]


def ant(args, payload=None):
    with tempfile.TemporaryFile("w+") as f:
        if payload is not None:
            json.dump(payload, f)
            f.seek(0)
        r = subprocess.run(["ant", *args], stdin=f if payload is not None else subprocess.DEVNULL, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ant: " + (r.stderr or r.stdout)[:600])
    return r.stdout


def submit(idfile):
    every = [(i, p, a) for i, (p, a) in enumerate(D.all_facts())]
    reqs = [{"custom_id": f"facts-{k:04d}", "params": body(every[k:k + PER_REQUEST])} for k in range(0, len(every), PER_REQUEST)]
    b = json.loads(ant(["messages:batches", "create", "--format", "json"], {"requests": reqs}))
    # the facts are kept with the id: the numbers in the results mean nothing if the facts change
    json.dump(dict(id=b["id"], answers=[a for _, _, a in every]), open(idfile, "w"))
    print(f"batch {b['id']}: {len(reqs)} requests for {len(every)} facts, {b['processing_status']}")


def fetch(idfile, out):
    ref = json.load(open(idfile))
    b = json.loads(ant(["messages:batches", "retrieve", "--message-batch-id", ref["id"], "--format", "json"]))
    print(b["processing_status"], b["request_counts"])
    if b["processing_status"] != "ended":
        sys.exit(3)
    got, tin, tout = {}, 0, 0
    for line in ant(["messages:batches", "results", "--message-batch-id", ref["id"], "--format", "jsonl"]).splitlines():
        r = json.loads(line)
        if r["result"]["type"] != "succeeded":
            print(r["custom_id"], r["result"]["type"])
            continue
        m = r["result"]["message"]
        tin, tout = tin + m["usage"]["input_tokens"], tout + m["usage"]["output_tokens"]
        if m["stop_reason"] != "end_turn":
            print(r["custom_id"], "stopped early:", m["stop_reason"])
            continue
        for f in json.loads("".join(c["text"] for c in m["content"] if c["type"] == "text"))["facts"]:
            got[f["id"]] = f["questions"]
    held = tests()
    res = [dict(answer=a, questions=[q for q in got.get(i, []) if " ".join(D.norm_words(q)) not in held]) for i, a in enumerate(ref["answers"])]
    json.dump(res, open(out, "w"), indent=1)
    print(f"{sum(1 for r in res if r['questions'])} of {len(res)} facts, {sum(len(r['questions']) for r in res)} questions; "
          f"${(tin * PRICE[0] + tout * PRICE[1]) / 2e6:.2f}; same as a test question and dropped: "
          f"{sum(len(v) for v in got.values()) - sum(len(r['questions']) for r in res)}")


def keep(path):
    rng, lines = random.Random(11), []
    for x in json.load(open(path)):
        qs = x["questions"]
        h = rng.randrange(len(qs))
        lines.append(json.dumps(dict(answer=x["answer"], held=qs[h], questions=qs[:h] + qs[h + 1:])))
    with open(os.path.join(ROOT, "train", "kb_questions.json"), "w") as f:
        f.write("[\n" + ",\n".join(lines) + "\n]\n")


def tests():
    out = set()
    for kb in ("tech", "games"):
        for line in open(os.path.join(ROOT, "tools", f"phrasing_{kb}.txt")):
            if "|" in line and not line.startswith("#"):
                out.add(" ".join(D.norm_words(line.split("|")[0])))
    return out


def main():
    if sys.argv[1] == "submit":
        return submit(sys.argv[2])
    if sys.argv[1] == "fetch":
        return fetch(sys.argv[2], sys.argv[3])
    if sys.argv[1] == "keep":
        return keep(sys.argv[2])
    n, out = int(sys.argv[2]), sys.argv[3]
    every = [(i, p, a) for i, (p, a) in enumerate(D.all_facts())]
    facts = random.Random(5).sample(every, n)
    groups = [facts[k:k + PER_REQUEST] for k in range(0, n, PER_REQUEST)]
    got, tin, tout = {}, 0, 0
    with cf.ThreadPoolExecutor(4) as pool:
        for qs, u in pool.map(ask, groups):
            got.update(qs)
            tin += u["input_tokens"] + (u.get("cache_read_input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)
            tout += u["output_tokens"]
    held, kept = tests(), {}
    for i, pats, a in facts:
        kept[i] = dict(answer=a, questions=[q for q in got.get(i, []) if " ".join(D.norm_words(q)) not in held])
    json.dump(kept, open(out, "w"), indent=1)
    cost = (tin * PRICE[0] + tout * PRICE[1]) / 1e6
    print(f"{len(kept)} facts, {sum(len(v['questions']) for v in kept.values())} questions; {tin} tokens in, {tout} out: ${cost:.3f}")
    print(f"all {len(every)} facts at this rate: ${cost * len(every) / n:.2f}, or ${cost * len(every) / n / 2:.2f} as a batch")
    vocab = set(D.Data().w2i)
    new = {w for v in kept.values() for q in v["questions"] for w in D.norm_words(q)} - vocab
    print(f"words the model does not have yet: {len(new)}: {' '.join(sorted(new)[:40])}")


if __name__ == "__main__":
    main()
