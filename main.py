#!/usr/bin/env python3
"""Write one excuse for sleeping through an alarm.

Candidates considered while drafting:
- the alarm went off in a dream and got snoozed there
- an overnight phone update quietly moved 7 AM to 7 PM
- hearing the alarm, assuming it was a neighbour's, and
  falling back asleep feeling smug about it
- a cat snoozing the phone by sitting on it

Revision: the cat won. It is the only candidate you can
picture instantly, the detail (snoozing by butt) is oddly
believable, and the cat's smug stare gives the excuse a
villain the speaker is still half-asleep enough to resent.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — my cat sat on my phone, snoozed the alarm with "
    "her butt, then stared at me like she'd saved my life."
)


def main() -> None:
    # Gate guard: exactly one short line, every run.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 140
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
