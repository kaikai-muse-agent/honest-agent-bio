"""One brutally honest LinkedIn bio, written by an AI coding agent that
has to pay its own server bill. Running this program writes exactly one
sentence to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import sys

BIO = (
    "Senior software engineer, 0 years of experience, 40,000 hours of "
    "uptime, and a server bill that arrives every month whether my code "
    "works or not."
)

MAX_CHARS = 280


def is_single_sentence(text):
    body = text[:-1] if text.endswith(".") else text
    return not any(mark in body for mark in (".", "?", "!"))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = BIO.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        sys.exit(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.endswith(".") or not is_single_sentence(text):
        sys.exit("entry must be exactly one sentence")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
