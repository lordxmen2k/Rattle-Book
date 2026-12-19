#!/usr/bin/env python3
"""Check one chapter: python3 build/check_chapter.py NN"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gate_lib

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 build/check_chapter.py NN")
    num = int(sys.argv[1])
    rows = gate_lib.load_ledger()
    listings = gate_lib.load_listings()
    res = gate_lib.check_chapter(num, rows, listings=listings)
    fails = [r for r in res if not r[1]]
    print("%d checks, %d failed" % (len(res), len(fails)))
    sys.exit(1 if fails else 0)
