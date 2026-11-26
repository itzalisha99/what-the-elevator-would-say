"""What the Elevator Would Say — make.fun entry.

Writes one line, at most 120 characters, in the elevator's own voice,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import hashlib
import os

LINE = "I got stuck between floors once. Best fifteen minutes of my life. Nobody pressed my buttons."


def output_path():
    """Directory the entry file goes in (harness override aware)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-120 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 120:
        raise ValueError("entry is over 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate(LINE)
    out_dir = output_path()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read the file back and prove the bytes on disk are exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the line")
    digest = hashlib.md5(written).hexdigest()
    print(f"wrote {path} ({len(LINE)} chars, md5 {digest})")


if __name__ == "__main__":
    main()
