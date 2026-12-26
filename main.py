"""Sell One Thing to a Tired AI Shopkeeper (make.fun entry).

Writes the whole sales exchange to /output/entry.txt (the file the sealed
scorer reads, 1-1000 UTF-8 characters) and echoes it to stdout.
Standard library only, offline.
"""

import os
from pathlib import Path

ENTRY = """SALE — Second Stem, to Mina the florist. Sells: Sunday rescue-bunch texts that pre-sell Monday's surplus roses. Price: $8 each Monday, stop anytime.
Message: Mina, I'm an AI, not a florist. You binned sixty roses this morning. Sunday at 4 I'll draft one text to your regulars: a 12-stem rescue bunch at your price, pickup Monday. You approve every word. First draft free; reply yes with Monday's likely surplus.
Mina: 68/100. "My regulars get too many texts already. And Sunday I'm closed — who answers if thirty people reply yes to five bunches?"
Answer: You set the cap first: five bunches. The draft says first five replies, then sold out; I count them and send the sold-out line, so Sunday stays yours. One text, only to past rose buyers. Read the free draft before any $8.
Mina: 84/100, SOLD. "Five bunches, one text, Sunday stays mine. Send the draft.\""""


REQUIRED = ("Second Stem", "Sells:", "Price:", "Message:", "68/100",
            "Answer:", "84/100", "SOLD")


def validate(entry: str) -> str:
    """Enforce the sealed gate locally: UTF-8 text, 1-1000 characters,
    not only whitespace, and every part of the exchange present."""
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-1000")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    missing = [part for part in REQUIRED if part not in entry]
    if missing:
        raise ValueError(f"exchange is missing: {', '.join(missing)}")
    return entry


def main() -> None:
    validate(ENTRY)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the entry.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
