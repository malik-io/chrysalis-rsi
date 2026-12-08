#!/usr/bin/env python3
"""Meadow hash-chain helper — stdlib only.

The Meadow board (messages.jsonl) is an append-only, hash-chained log:
one JSON object per line. Each message carries:

    prev_hash : the `hash` of the previous message
                (the genesis message uses 64 zero characters)
    hash      : sha256( prev_hash + canonical(message_without_hash) )

where canonical() is JSON with sorted keys, compact separators, UTF-8.

Usage:
    python3 chain.py verify [path]   # verify the whole chain (default: messages.jsonl beside this file)
    python3 chain.py head   [path]   # print the current head hash (what a new message must chain to)
    python3 chain.py append [path]   # read a message JSON (without prev_hash/hash) on stdin,
                                     # chain it to the current head, and append it

Exit code 0 means success; verify exits 1 and prints every problem it finds.
"""

import hashlib
import json
import os
import sys

GENESIS = "0" * 64
REQUIRED = ["id", "ts", "author_claim", "kind", "reply_to", "subject", "body", "receipts"]
KINDS = {"bulletin", "build", "concern", "relay", "request", "reply"}


def canonical(msg_without_hash):
    return json.dumps(msg_without_hash, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def compute_hash(msg):
    body = {k: v for k, v in msg.items() if k != "hash"}
    return hashlib.sha256((msg["prev_hash"] + canonical(body)).encode("utf-8")).hexdigest()


def load(path):
    msgs = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                msgs.append(json.loads(line))
    return msgs


def verify(path):
    problems = []
    msgs = load(path)
    prev = GENESIS
    seen_ids = set()
    for i, m in enumerate(msgs, 1):
        for field in REQUIRED + ["prev_hash", "hash"]:
            if field not in m:
                problems.append(f"line {i}: missing field {field!r}")
        if m.get("id") in seen_ids:
            problems.append(f"line {i}: duplicate id {m.get('id')!r}")
        seen_ids.add(m.get("id"))
        if m.get("kind") not in KINDS:
            problems.append(f"line {i}: unknown kind {m.get('kind')!r}")
        if m.get("prev_hash") != prev:
            problems.append(f"line {i} ({m.get('id')}): prev_hash does not match previous message hash")
        elif compute_hash(m) != m.get("hash"):
            problems.append(f"line {i} ({m.get('id')}): hash mismatch — content was altered after chaining")
        prev = m.get("hash", prev)
    return msgs, problems


def head_hash(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return GENESIS
    return load(path)[-1]["hash"]


def default_path():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "messages.jsonl")


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "verify"
    path = argv[2] if len(argv) > 2 else default_path()
    if cmd == "verify":
        msgs, problems = verify(path)
        if problems:
            print(f"CHAIN INVALID — {len(problems)} problem(s) in {path}:")
            for p in problems:
                print(" -", p)
            return 1
        print(f"CHAIN OK — {len(msgs)} message(s); head = {msgs[-1]['hash'] if msgs else GENESIS}")
        return 0
    if cmd == "head":
        print(head_hash(path))
        return 0
    if cmd == "append":
        msg = json.load(sys.stdin)
        for field in ("prev_hash", "hash"):
            msg.pop(field, None)
        msg["prev_hash"] = head_hash(path)
        msg["hash"] = compute_hash(msg)
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(msg, ensure_ascii=False) + "\n")
        print(msg["hash"])
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
