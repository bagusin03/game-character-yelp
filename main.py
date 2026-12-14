"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one Yelp-style line (141 characters, at most 199), spoken by a
video game character rating the player who controls them, to
/output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so
every run produces byte-identical output. The line opens with a
one-star verdict, names one concrete habit (respawning into the same
lava death while blaming the controller), repeats the death in the
sentence structure itself, and lands on a single payoff: even the
lava wants legal protection from this player.
"""

import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 He walks me into lava, blames the "
    "controller, respawns me, and walks me into the same lava. "
    "The lava has requested a restraining order."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
