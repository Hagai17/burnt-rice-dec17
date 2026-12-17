"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short rescue steps to /output/entry.txt
(or to the path in the ENTRY_OUTPUT environment variable).

Why these steps won the local duel: they use only the pot, lid,
spoon, bowl and towel already at hand (no bread, fork or gadgets);
moving the pot off the heat at once stops the scorch spreading, and
venting it with the lid off keeps burnt steam out of the good rice;
lifting only the pale top layer in loose spoonfuls, without stirring
or scraping, into a clean bowl protects both texture and flavour and
leaves every charred bit behind; and resting the rescued rice under
a damp towel absorbs the burnt smell before a light fluff keeps the
grains separate.
"""

import os

STEPS = [
    "1. Move the pot off the heat at once, lid off; do not stir or scrape.",
    "2. Gently lift only the pale top rice in loose spoonfuls into a clean bowl, leaving all charred bits behind.",
    "3. Cover the bowl with a damp towel for 10 minutes to absorb the burnt smell, then fluff lightly.",
]


def main() -> None:
    text = "\n".join(STEPS)
    assert len(STEPS) == 3, "entry must have exactly three steps"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
