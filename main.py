"""Chaos Forecast 2027: one-line forecast of the 2027 economic crisis.

Writes a single line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line pictures the crisis through a job-centre queue that hands out
deli numbers: mine is 4,812, the woman ahead of me has held 4,811 since
March and greets the queue with "Same time tomorrow."
"""

import os

LINE = (
    "In 2027 the job centre queue hands out numbers like a deli; "
    "mine was 4,812, the woman on 4,811 since March "
    "just says, 'Same time tomorrow.'"
)


def main():
    if len(LINE) > 140 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be 1-140 chars, single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
