#!/usr/bin/env python3
"""One-line entry: funniest one-line alarm clock review.

Judge-first: a review blurb for the snooze button itself, specific
and sharp, capped at 140 characters. Writes entry.txt into the
grader output dir when set, else next to this file.
"""
import os

LINE = (
    "Five stars: wakes me like a fire drill, then lets me "
    "negotiate five more minutes like a tiny hostage negotiator."
)
assert len(LINE) <= 140, len(LINE)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "line.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
