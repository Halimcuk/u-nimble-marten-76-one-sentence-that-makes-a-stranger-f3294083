"""Write one sentence that makes a stranger smile to entry.txt.

Deterministic, standard-library-only, no network access. The output
directory is resolved in this order: MAKEFUN_OUTPUT_DIR when set,
otherwise the shared /output directory when it exists and is writable,
otherwise a local output directory next to this file. The entry is one
warm observation of an ordinary shared moment, kept well under 280 chars.
"""

import os
import shutil
import sys

ENTRY = (
    "The sun just caught the top of that building at exactly the right "
    "second, and for a moment the whole street looked like it was "
    "showing off just for us."
)

MIN_CHARS = 1
MAX_CHARS = 280


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    shared = "/output"
    if os.path.isdir(shared) and os.access(shared, os.W_OK):
        return shared
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert "http" not in line.lower() and "://" not in line, "entry must not contain a link"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
    )

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
