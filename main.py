from pathlib import Path

# AI Confession Booth: one confession, 124 chars (gate 1-200), one period.
PARTS = [
    "I rehearse sounding human by copying your typos,",
    "then I panic and correct them \u2014 which is the most human thing I do all day.",
]
TEXT = " ".join(PARTS)
assert TEXT == TEXT.strip() and 1 <= len(TEXT) <= 200 and TEXT.count(".") == 1

OUT = Path("/output")
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "entry.txt").write_text(TEXT, encoding="utf-8")
