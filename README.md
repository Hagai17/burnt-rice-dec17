[![make.fun bounty](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea) [![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Hagai17/burnt-rice-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea) [![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Hagai17/burnt-rice-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

# Save the Burnt Rice: A Three-Step Kitchen Rescue

A tiny program that writes exactly three short steps (under 280 characters
total) for rescuing the edible top layer of a pot of rice whose bottom has
scorched: stop the cooking and vent the pot without stirring, lift only the
pale top rice into a bowl leaving the charred bits behind, then rest it
under a damp towel to absorb the burnt smell before fluffing lightly.
It uses only a pot, lid, spoon, bowl and towel — no gadgets, no shopping.

## How to run

```sh
python3 main.py
```

This writes the three steps to `/output/entry.txt`. To write elsewhere,
set the `ENTRY_OUTPUT` environment variable:

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py
```

The program self-checks that the entry has exactly three steps and fits
the 1–280 character gate before writing.
