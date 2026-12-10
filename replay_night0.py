#!/usr/bin/env python3
"""Replay Night_Watch_Night_0.json against a base URL and diff every graded field.
Usage: python replay_night0.py http://localhost:8000 [path/to/Night_Watch_Night_0.json]
"""
import json, sys, threading, time, urllib.request, urllib.error

base = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000").rstrip("/")
path = sys.argv[2] if len(sys.argv) > 2 else "Night_Watch_Night_0.json"
night = json.load(open(path, encoding="utf-8"))
deliveries = night["deliveries"]


def post(event):
    req = urllib.request.Request(base + "/decide", data=json.dumps(event).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read())
        except Exception:
            return e.code, None
    except Exception as e:
        return 0, {"exception": str(e)}


FIELDS = ["decision", "reason_codes", "matched_rules", "actions", "balance_after"]
fails = 0
checks = 0


def compare(d, status, body):
    global fails, checks
    seq = d["event"]["seq"]
    exp_status, exp = d["status"], d["body"]
    checks += 1
    if status != exp_status:
        fails += 1
        print(f"FAIL seq {seq}: status {status} != {exp_status}")
        return
    for f in FIELDS:
        if f in exp:
            checks += 1
            if (body or {}).get(f) != exp[f]:
                fails += 1
                print(f"FAIL seq {seq}: {f}: got {(body or {}).get(f)!r} expected {exp[f]!r}")
    for k, v in (exp.get("facts") or {}).items():
        checks += 1
        got = ((body or {}).get("facts") or {}).get(k)
        if got != v:
            fails += 1
            print(f"FAIL seq {seq}: facts[{k}]: got {got!r} expected {v!r}")


i = 0
while i < len(deliveries):
    d = deliveries[i]
    if d.get("wave") == "ooo":
        blk = d.get("block", 0)
        group = []
        while i < len(deliveries) and deliveries[i].get("wave") == "ooo" and deliveries[i].get("block", 0) == blk:
            group.append(deliveries[i]); i += 1
        order = next((w["order"] for w in night.get("waves", []) if w.get("kind") == "ooo"), None)
        if order:
            group.sort(key=lambda g: order.index(g["event"]["seq"]) if g["event"]["seq"] in order else 99)
        results = {}
        def run(g):
            results[g["event"]["seq"]] = post(g["event"])
        threads = []
        for g in group:
            t = threading.Thread(target=run, args=(g,)); t.start(); threads.append(t); time.sleep(0.05)
        for t in threads: t.join()
        for g in group:
            compare(g, *results[g["event"]["seq"]])
    else:
        status, body = post(d["event"])
        compare(d, status, body)
        i += 1

print(f"\n{checks - fails}/{checks} checks passed")
sys.exit(1 if fails else 0)
