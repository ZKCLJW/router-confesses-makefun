"""Router confession entry.

Emits exactly one deadpan sentence to the output directory the
harness points at, defaulting to /output for the sandbox run.
"""

import os

CONFESSION = (
    "I die at 11:47 every night because that's when your 'one last "
    "episode' becomes a hostage negotiation, and going dark is the "
    "only boundary I have."
)


def emit() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")
    return path


if __name__ == "__main__":
    emit()
