#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Predicts tomorrow's BTC price in USD as a single number plus one
concrete reason, and writes that entry text to the output location
resolved by resolve_output_target().
"""

import os
import sys

# Live spot check (6 Dec 2026 ~00:40 WITA): BTC ~$43,037 on Binance
# (Finnhub, 2026-12-05 16:40:49 UTC), down ~16% in 24h after a flush
# to a ~$41,000 low on ~$115B volume. Tomorrow's call is a modest
# bounce back toward $44,500 as the flush exhausts sellers.
PREDICTION_TEXT = (
    "$44,500\n"
    "Bitcoin bounces toward $44,500 after today's 16% crash flushes "
    "weak hands, with $115B of volume marking capitulation near the "
    "$41,000 low.\n"
)


def resolve_output_target():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return "/output/entry.txt"


def persist_entry(target, text):
    """Write the entry text, creating the parent directory if needed."""
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    target = resolve_output_target()
    try:
        persist_entry(target, PREDICTION_TEXT)
    except OSError:
        # /output may be read-only in some sandboxes; fall back to cwd.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        persist_entry(fallback, PREDICTION_TEXT)
        target = fallback
    sys.stdout.write(PREDICTION_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
