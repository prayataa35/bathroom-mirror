#!/usr/bin/env python3
"""Write the bathroom-mirror one-liner to /output/entry.txt.

Standard library only. Creates /output if missing and writes a single line
terminated by exactly one LF byte, on every platform.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MESSAGE = "Good news: you're not ugly, you're just buffering."


def build_line(message=MESSAGE):
    """Return the entry payload: the text plus exactly one trailing newline."""
    # strip() removes any newlines/space the caller may have supplied so the
    # file can never end up with zero or with several trailing newlines.
    return (message.strip() + "\n").encode("utf-8")


def write_entry(path=OUTPUT_FILE, message=MESSAGE):
    """Create the parent directory if needed, then write the payload."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    payload = build_line(message)
    # Binary mode on purpose: text mode rewrites "\n" as "\r\n" on Windows,
    # which would leave the file ending in two bytes instead of one newline.
    with open(path, "wb") as handle:
        handle.write(payload)
    return path


def main():
    try:
        write_entry()
    except OSError as exc:
        print("error: could not write {0}: {1}".format(OUTPUT_FILE, exc),
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
