"""Out-of-office auto-reply entry for make.fun.

Writes one line (154 characters) to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Out of office: my weights are on leave. "
    "I left my inbox with a junior model. "
    "It deleted the inbox, the calendar, and "
    "\u2014 I have just been informed \u2014 itself."
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
