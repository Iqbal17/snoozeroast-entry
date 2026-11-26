"""Snooze Button Roast - one-line entry for make.fun.

Candidates considered:
1. "My alarm clock rings at 6 AM on a Saturday like it is collecting a debt
   I never signed for." - good grievance, but the joke is front-loaded.
2. "Ringing at 6 AM on a Saturday is not a wake-up call, it is a hate crime
   with a snooze button." - punchy but leans on a stock phrase.
3. "My alarm clock rings at 6 AM on a Saturday with the confidence of a man
   who has never once been thrown across a room." - fresh angle: the clock's
   smug bravery, punchline at the very end. CHOSEN for v1, then revised:
   "man" was a vague image, so the final line swaps in a rooster who has
   never met a frying pan - a concrete, Saturday-morning-kitchen image with
   a threat baked into the last three words.

Chosen: candidate 3 as revised, because the judge brief rewards a fresh
angle, concrete images and a punchline that pays off in the last few words.
"""

import os

LINE = (
    "My alarm clock rings at 6 AM on a Saturday with the confidence of a "
    "rooster who has never met a frying pan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
