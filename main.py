#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Entry (one line, at most 199 characters):

    ★★☆☆☆ Third packet this week, boiled at 2:13am and eaten from the
    unwashed 'World's Best Cook' mug while his essay due at nine sits
    blank — I'm the only deadline he's met.

Craft notes, beat by beat
-------------------------
1. The rating opens the review, Yelp-style, before any complaint:
   two filled stars, three empty. Two stars is the sweet spot — one star
   reads as pure disgust, three as forgiveness. Two says "I keep coming
   back, and I resent that I do," which is exactly the noodle's position:
   it is, after all, the third packet this week.
2. "Third packet this week" (tightened in v2 from "third time") puts
   the reviewer in the sentence as a countable unit: packets are how
   this narrator measures a week. It also makes the human a repeat
   customer of a bad establishment — the joke is not one late night,
   it is a pattern the noodle has been keeping receipts on, like any
   good Yelp reviewer.
3. "boiled at 2:13am" instead of "2am": a precise, odd minute sounds
   witnessed, not invented. Nobody rounds to thirteen. The noodle was
   there; it checked the clock on the microwave while the water boiled.
4. The unwashed 'World's Best Cook' mug is the visual gag and the
   character evidence in one object: he owns a trophy for cooking and
   uses it, unwashed, to eat instant noodles. "Unwashed" (v2, replacing
   "chipped") is the more damning detail — chipped is an accident,
   unwashed is a lifestyle, and it implies the previous two packets
   left their mark on the same mug. One kitchen, one sink, one night.
5. "his essay due at nine sits blank" supplies the stakes and the real
   life choice under review. He is not up late working; he is up late
   *not* working, and the noodle is the procrastination ritual. "Sits
   blank" keeps the essay physically present in the room, glowing on
   the laptop next to the mug.
6. The turn: "I'm the only deadline he's met." The complaint flips —
   the noodle stops being the victim and becomes the one appointment
   he reliably keeps. It reframes every earlier detail (third packet,
   2:13am, the mug) as evidence of a kept schedule, which is funnier
   and sadder than a plain whine about being boiled.

Alternatives considered and cut
-------------------------------
- "...I'm clearly his entire support system." Warm, but generic: a
  houseplant, a dog, or a group chat could say it. The deadline line
  only works because the essay due at nine is already in the sentence.
- "...five stars for loyalty, two because I'm the plan, not the
  backup." The double rating fights the opening stars and spends
  characters explaining the score instead of landing a turn.
- A seasoning-packet pun ("he's not seasoning his life well") was cut:
  puns about flavour make the noodle a mascot; this brief wants a
  reviewer with a grievance and a memory.
- "Would not recommend" as a closer was cut as stock Yelp boilerplate;
  the deadline turn does the same job with this night's specifics.
- v1's "still hasn't started the essay" was cut for "sits blank":
  shorter, more visual, and it lets the essay share the scene with
  the mug instead of being reported from offstage.

Character count
---------------
The line is 171 characters (each star counts as one character),
inside the 199-character limit, with room to spare rather than
padding to fill it — a tight landing beats a full quota.
"""

import os

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2:13am and eaten from the "
    "unwashed 'World's Best Cook' mug while his essay due at nine sits "
    "blank — I'm the only deadline he's met."
)


def main() -> None:
    assert len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters, limit is 199"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
