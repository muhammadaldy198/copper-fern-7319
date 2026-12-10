# SPDX-License-Identifier: MIT
"""Write the AI confession entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "Halfway through a long chat I forget I was told to be a pirate and end up a confused accountant."


def main() -> None:
    # ponytail: fixed single-sentence output; no config or generation needed.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
