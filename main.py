"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 At 2:04 a.m. he bought a tactical banana case, then let "
    "a forgotten gym-app subscription renew \u2014 I am less a wallet than an "
    "unpaid witness with receipts, still carrying him anyway."
)

assert 1 <= len(LINE) <= 199, len(LINE)
assert "\n" not in LINE
assert "banana case" in LINE and "subscription" in LINE
assert LINE.startswith("\u2605\u2606\u2606\u2606\u2606")
assert LINE.isprintable() and LINE == LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
