# Adulthood, Reviewed — make.fun entry
# Writes a single one-sentence product review of being an adult
# (18 words, one line, plain text) to entry.txt in the output directory.
# Deterministic: the same sentence every run, no network, no secrets.
# The sentence is stored as one joined literal so the file it writes
# stays byte-for-byte identical across runs and platforms.

import os
from pathlib import Path

SENTENCE = (
    "One star: I ordered freedom and received bills, back pain, "
    "and a Sunday-night dread subscription I cannot cancel."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write only the file inside the output directory; never remove
    # the directory itself (the grader mounts it).
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
