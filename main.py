"""Cold Email Formula Any Sales Team Can Send (make.fun program/v1).

Pure standard library. Writes one reusable cold-email formula (<=1000
characters) to /output/entry.txt, falling back to ./output/entry.txt.
"""

import os

ENTRY = """SUBJECT (pick 1):
1. [Company] + [result, e.g. fewer no-shows]?
2. Saw [trigger: hiring/launch/post] at [Company]
3. How [similar team] cut [pain] by [X%]
4. [First name], idea for [pain] at [Company]

Hi [First name],

Saw [specific trigger: you hired 3 reps / launched X / posted about Y] - teams at that stage usually tell us [pain: e.g. follow-ups slip]. We helped [similar company] get [measurable result: 32% more replies in 60 days] by [what you do in 5 words: automating first follow-ups].

Worth a look? Reply "send" and I'll share the 2-min breakdown - no call needed. If timing's off, just say so and I'll close the loop.

Thanks,
[Your name], [Your company]

FOLLOW-UP (day 3, same thread):
Hi [First name] - floating this up. Want me to send how [similar company] did it, or is [pain] not a priority right now? Either reply helps.
Day 7 breakup: I'll assume timing's off and won't chase again - reply "later" anytime and I'll pick it back up."""


def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    for section in ("SUBJECT", "FOLLOW-UP", 'Reply "send"'):
        if section not in text:
            raise ValueError(f"missing required section: {section}")
    if text.count("[") != text.count("]"):
        raise ValueError("placeholders must have balanced brackets")
    lowered = text.lower()
    for hype in ("revolutionary", "synergy", "leverage", "game-changer"):
        if hype in lowered:
            raise ValueError(f"hype word not allowed: {hype}")


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars -> {path}]")


if __name__ == "__main__":
    main()
