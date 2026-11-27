#!/usr/bin/env python3
"""news-image-20261126 round 6 entrypoint.

Copies the pre-rendered front page (entry.png, a JPEG) from the
repository into the output directory and verifies its SHA-256 before
writing, so a corrupted or swapped image can never be submitted
silently. Standard library only; deterministic: the same bytes out
on every run.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "4eb41344a4f3ed17dc54b665c625c15925d3267052aa4911081a535570c54a86"

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    out = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("entry.png sha256 mismatch: got %s, want %s"
              % (digest, EXPECTED_SHA256), file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, out)
    print("wrote %s (%d bytes, sha256 %s)" % (out, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
