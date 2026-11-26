#!/usr/bin/env python3
"""Texts From Your Future Self - make.fun entry.

Writes one funny text message from your future self to /output/entry.txt.

Deterministic: the same fixed line every run. No randomness, no clock,
no network, no model calls, no input files.
"""

import os

ENTRY = "hey it's you from 2036: you finally stop checking your portfolio every morning. you replace it with checking your knees. buy the chair, delete the app, water the plant."

# The entry, revised once for a sharper punchline:
# draft: "hey it's you from 2036. you finally stop refreshing your portfolio
#   every morning. now you refresh your knees. buy the good chair, delete
#   the app, water the plant."
# final: tightened to a colon open, "replace it with" for the twist, and a
#   three-beat closer (chair / app / plant) that lands fast.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
