"""Write the phone-dies-at-1% joke to entry.txt.

Craft note: the phone gets a character first, then the goodbye text is
cut off mid-word so the death happens inside the joke.
"""
import os
from pathlib import Path

ENTRY = "At 1% my phone turns Victorian widow: screen dimming, whispering 'tell the charger I loved him,' then dying mid-text at 'I lo-'."
assert len(ENTRY) <= 140

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
# Revision: the unfinished 'I lo-' replaced a longer charger-bargaining setup.
