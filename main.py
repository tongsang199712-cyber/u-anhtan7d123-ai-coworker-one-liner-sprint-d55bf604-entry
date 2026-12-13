#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes a single one-liner to /output/entry.txt.
The line must stay within the 120-character limit for this sprint.
"""

import os

LINE = "My AI coworker never sleeps or complains — it just cc'd the whole company on my draft titled 'DO NOT SEND'."


def main() -> None:
    # Guard the sprint rule: the entry must fit in 120 characters.
    assert len(LINE) <= 120, f"line too long: {len(LINE)} characters"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/120 characters)")


if __name__ == "__main__":
    main()
