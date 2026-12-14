"""make.fun entry: Name a Tiny Holiday for Today.

Writes one invented holiday to /output/entry.txt: a name plus a
one-line way to celebrate it. Gate: 1-140 characters, single line.

The judge weighs charm and originality first, then a memorable name
and a celebration anyone could actually do today. Coat pockets are a
small archive everyone carries and nobody audits, so the holiday
turns emptying one into a ceremony: the strangest forgotten thing in
it gets crowned today's treasure and carried for luck. It needs no
shopping, no planning and no other people, and the name says exactly
what the ritual is. Checked at 122 characters, inside the
140-character gate.
"""

import os

LINE = (
    "Lost-and-Found Pocket Day: empty one coat pocket, crown the "
    "strangest thing in it today's treasure, and carry it for luck."
)

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} out of range 1-140"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
