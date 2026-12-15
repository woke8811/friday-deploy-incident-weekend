#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday - make.fun entry.

Writes one funny line (<= 140 chars) to /output/entry.txt about the
real pain of deploying code on a Friday.
"""
import os

LINE = "Friday deploys are how I book a weekend at the incident channel - great views, no checkout."
CAP = 140

# Revision guard: one line, no padding, and Friday stays in the line
# so the pain being described is unmistakably the Friday kind.
assert "\n" not in LINE, "entry must stay a single line"
assert LINE.strip() == LINE, "no padding around the line"
assert LINE.startswith("Friday"), "the deploy day must be Friday"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
