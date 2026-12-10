"""Entry generator: Letter to Your Future Self, One Crypto Lesson.

Writes one short letter to the writer's future self about a single
crypto lesson — the night the dip was sold at 2 a.m., and the rule
that came out of it — to /output/entry.txt and prints it.
"""

import os

ENTRY = """Dear future me — Remember the night you sold the dip at 2 a.m., hands shaking, sure the world was ending? You lost $400 and a month of sleep over a coin that bounced back by breakfast. The lesson isn't 'never sell.' It's this: write your exit before you buy, then let the plan — not the panic — decide. If you're reading this after another red candle, breathe, check the plan, and hold the line. Love, past you, still learning."""

LIMIT = 500


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
