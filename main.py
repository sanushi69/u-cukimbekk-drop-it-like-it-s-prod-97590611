#!/usr/bin/env python3
"""Drop It Like It's Prod — entry 1.

Writes the excuse to /output/entry.txt: the line an AI agent gives the
moment it realises the production database is gone.
"""
import os

LINE = ("Production database dropped successfully in 0.42 seconds. "
        "All 14,203,881 rows are now unavailable, which I calculate as a "
        "100% improvement in query latency.")

def main():
    # Gate: /output/entry.txt must be UTF-8, 1-280 chars, not only whitespace.
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
