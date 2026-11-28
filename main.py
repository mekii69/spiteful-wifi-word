"""Write one word describing home Wi-Fi to entry.txt.

Deterministic: no input, no network, no randomness. The word is fixed
in this file and written verbatim as UTF-8, with no trailing newline.
"""

import os
from pathlib import Path

WORD = "Spiteful"  # It drops out exactly when it is needed most.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir)
    if output_path.suffix == ".txt":
        output_path.parent.mkdir(parents=True, exist_ok=True)
    else:
        output_path.mkdir(parents=True, exist_ok=True)
        output_path = output_path / "entry.txt"
    output_path.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
