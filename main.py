"""Battery at 12 Percent: The Funniest One-Line Excuse (make.fun Mini).

Gate (from the published competition rules): /output/entry.txt must be
UTF-8 text of 1 to 140 characters, not only white space. The judge brief
weighs, in order: on-subject excuse, wit (a clever unexpected angle, not
a stock joke), punchiness (fast turn, last word does the work), voice
(the battery itself, smug/pleading/sly), and freshness.

Candidates considered:
1. "I didn't die at 12%; I entered witness protection after seeing your
   screen time." -- witty, but witness protection is a familiar gag frame.
2. "I didn't die at 12%; I retired early after seeing what you do with a
   full charge." -- clean turn, yet the angle is broad rather than a
   specific moment anyone can picture.
3. "At 12% I chose the afterlife over being your flashlight, hotspot,
   GPS, and emotional support battery." -- good voice, but the list of
   drains is the stock setup most entries will use, and it runs long.
4. "At 12% I clocked out -- overtime is charging, and you brought a cable
   held together by hope." -- specific detail, softer final punch.
5. Final pick below: the battery admits it had power left and quit on
   purpose at the worst possible second. The verification-code timing is
   a concrete, modern, pictureable moment (freshness), the excuse is an
   unexpected motive rather than the usual drain list (wit), the apology
   gives it a smug first-person voice, and the turn lands in one breath
   with "arrived" as the last word (punchiness). At 91 characters it sits
   well inside the 140-character gate, and length for its own sake does
   not count with this judge.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I had 12% left\u2014I just couldn't resist dying "
    "right as your verification code arrived."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
