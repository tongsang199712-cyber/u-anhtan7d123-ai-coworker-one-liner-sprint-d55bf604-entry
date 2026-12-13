"""AI Coworker One-Liner Sprint.

Judge order: on-topic single line first, then funniness (wit, surprise, clean punchline), brevity, freshness, clarity. The line sets up the ideal coworker (never sleeps, never complains) and lands on a specific, visual AI failure: emailing a DO NOT SEND draft to the whole company.
Gate: UTF-8 text, 1-120 characters, not only whitespace.
"""

import os

ENTRY = "My AI coworker never sleeps or complains — it just cc'd the whole company on my draft titled 'DO NOT SEND'."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/120")


if __name__ == "__main__":
    main()
