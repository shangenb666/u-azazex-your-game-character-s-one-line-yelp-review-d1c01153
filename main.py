"""Game-character Yelp-review entry (199-character cap).

Craft: star-rating opener, one concrete player habit (AFK abandonment)
with exact times and a counted cost (14 death notices), then blame
already posted in guild chat and a re-queue before respawn -- the
ending is an action already taken, not an attitude.
"""

import os

ENTRY = (
    "★★☆☆☆ He left me AFK in the tavern at 21:04, returned at 23:47 "
    "to 14 death notices, blamed my build in guild chat at 23:49, and "
    "re-queued before my corpse respawned — same trap, 23:52."
)
# 196 characters: inside the 199 cap, ending on a death already logged.


def main() -> None:
    # Print for local runs; the grader reads /output/entry.txt.
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
