#!/usr/bin/env python3
"""
VLS Pure Techtest — Velvet Lace System
Coordinate-based data storage. Proof of mechanism.
Standard library only. No external dependencies.
Python 3.8+

A forest, not a world tree.
Every stitch is sovereign.
No one before you or after you
can take what you have woven.
"""

import hashlib
import json
import time
import sys

# ── Active store (in-memory — weave, bloom, collapse, confirm) ──────────────
_store = {}


def weave(data: str) -> str:
    """
    Generate a coordinate from data, store data at that coordinate.
    Nanosecond timestamp ensures collision resistance.
    Returns the coordinate.
    """
    timestamp_ns = time.time_ns()
    timestamp_str = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    raw = f"{data}::{timestamp_ns}"
    coord = hashlib.sha256(raw.encode()).hexdigest()[:16]

    _store[coord] = {
        "data": data,
        "woven_at": timestamp_str,
    }

    print(f"\n[WEAVE]")
    print(f"  Input  : {data}")
    print(f"  Woven  : {timestamp_str}")
    print(f"  Coord  : {coord}")
    print(f"  Status : stored ✓")
    return coord


def bloom(coord: str) -> None:
    """
    Retrieve data from coordinate and display it.
    Reports clearly if coordinate is empty or collapsed.
    """
    print(f"\n[BLOOM]")
    print(f"  Coord  : {coord}")

    entry = _store.get(coord)
    if entry is None:
        print(f"  Status : NOT FOUND — coordinate is empty or collapsed")
        return

    print(f"  Data   : {entry['data']}")
    print(f"  Woven  : {entry['woven_at']}")
    print(f"  Match  : coordinate resolves correctly ✓")


def collapse(coord: str) -> None:
    """
    Remove data from active store at this coordinate.
    Hard assert confirms deletion — fails loudly if data persists.
    """
    print(f"\n[COLLAPSE]")
    print(f"  Coord  : {coord}")

    if coord not in _store:
        print(f"  Status : already empty — nothing to collapse")
        return

    del _store[coord]
    print(f"  Status : data removed from active store ✓")
    assert coord not in _store, "Collapse failed — data still present"
    print(f"  Verify : confirmed absent ✓")


# ── Proof sequence ───────────────────────────────────────────────────────────

def run_proof():
    print("=" * 56)
    print("  VLS PURE TECHTEST")
    print("  Velvet Lace System — Core Mechanism Proof")
    print("=" * 56)

    timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    node = f"VLS proof node — {timestamp}"

    # Step 1: Weave
    coord = weave(node)

    # Step 2: Bloom — data present
    bloom(coord)

    # Step 3: Collapse
    collapse(coord)

    # Step 4: Bloom — data absent
    bloom(coord)

    print(f"\n{'=' * 56}")
    print(f"  PROOF COMPLETE")
    print(f"  Weave → Bloom → Collapse → Confirm Empty")
    print(f"  All four steps executed without error.")
    print(f"{'=' * 56}\n")


# ── Entry point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_proof()

    elif sys.argv[1] == "weave" and len(sys.argv) >= 3:
        data = " ".join(sys.argv[2:])
        coord = weave(data)
        print(f"\n  → Coord for next command: {coord}")

    elif sys.argv[1] == "bloom" and len(sys.argv) == 3:
        bloom(sys.argv[2])

    elif sys.argv[1] == "collapse" and len(sys.argv) == 3:
        collapse(sys.argv[2])

    else:
        print("Usage:")
        print("  python vls_techtest.py                    # run full proof")
        print("  python vls_techtest.py weave <data>       # weave a node")
        print("  python vls_techtest.py bloom <coord>      # bloom a coord")
        print("  python vls_techtest.py collapse <coord>   # collapse a coord")
