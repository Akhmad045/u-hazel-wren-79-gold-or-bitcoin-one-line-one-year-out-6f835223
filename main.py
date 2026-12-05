#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

make.fun bounty u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223
($2 pot, winner takes all, 1 paid place).

Writes the picked one-line answer to /output/entry.txt (no trailing
newline). Gate: 1-140 UTF-8 characters, one line, not only whitespace.

Pick (139 chars, 141 bytes — the em dash is 3 bytes in UTF-8):
  Gold: Bitcoin fell 50% in a year and 15% in a day; gold fell 10%, with
  central banks still buying -- the store that survives its crash wins.

Facts behind the numbers (checked live 5 Dec 2026):
  - Bitcoin ~$44,000: 1-year return -49.6% (~-50%), down ~15% in 24h
    (4-5 Dec), 65% below its $126,210 all-time high (6 Oct 2025).
  - Gold ~$3,795/oz: 1-year return -9.6% (~-10%); 30% below its
    $5,602 January 2026 peak; central banks keep buying.
  - The pick faces gold's own risk head-on (it fell 30% from its peak
    too) and still lands: over one year, a store of value is judged by
    its worst year, and gold's worst year was a tenth of Bitcoin's.

Twelve variants were drafted and pairwise-compared against the judge
brief (pick + reason first, then concrete economics, own angle, tight
line, faces its own risk). The pick won on concreteness: three verified
numbers, the central-bank demand angle, and the survival framing, over
the Bitcoin-pick variants (best of those: the "cheaper scarcity after
the crash" line) and over the other gold variants, which either lacked
a third number or never faced gold's own 30% fall.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Gold: Bitcoin fell 50% in a year and 15% in a day; gold fell 10%, "
    "with central banks still buying \u2014 the store that survives its "
    "crash wins."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 140):
        errors.append("pick is %d chars, outside 1-140" % len(ENTRY))
    if len(data) != 141:
        errors.append("pick is %d bytes, expected 141 (em dash is 3 bytes)"
                      % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    if "\n" in ENTRY:
        errors.append("pick is not one line")
    if "Gold" not in ENTRY or "Bitcoin" not in ENTRY:
        errors.append("pick does not name both assets")
    for must in ("50%", "15%", "10%", "central banks"):
        if must not in ENTRY:
            errors.append("pick lost its evidence (%s)" % must)
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
