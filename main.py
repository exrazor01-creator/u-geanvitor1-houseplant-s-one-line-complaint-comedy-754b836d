#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: a will, drafted in a dry pot.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The judge compares lines on, in
order: on-subject (a text from a houseplant unwatered for a week);
the bigger laugh, landed by surprise rather than explanation; the
plant's own voice (guilt, sarcasm, wounded dignity, quiet menace);
the week of neglect felt in the joke; and tight phrasing readable
in one breath, the way a real text message arrives.

Reasoning behind the chosen line:
- It opens like a log entry a plant would keep, "Day seven, no
  water:", so the week of neglect is the first fact, not a detail
  the reader has to infer from a generic thirst joke. A first
  draft spelled this out in two stiff sentences (112 characters);
  the revision contracts it into one text-message breath, drops
  the filler "and", and lets an em dash carry the will's two
  bequests in parallel, so the menace arrives sooner.
- "I've drafted my will" gives the plant brittle dignity instead
  of begging: it has stopped asking for water and started making
  arrangements, which quietly says how far gone it is.
- The will's two bequests split the household. "The fern gets the
  good light" is a real plant-parent prize, the sunny spot every
  houseplant competes for, handed to a rival without a fight.
- "You get a haunted windowsill" turns the complaint into quiet
  menace: the owner inherits nothing but the spot where the plant
  died, and it will not be empty. The punchline is the last word,
  so nothing sags after it, and it still lands on a second read
  once the haunting registers.
- No pun on "leaf" or "thirsty": those are the first lines every
  entrant thinks of, and the brief rewards a voice over a pun.

Drafts considered and rejected:
- "Hey, it's been a week. I'm not saying I'm dry, but the cactus
  just offered me a sip." Clear and funny, but the cactus pitying
  another plant is the obvious comparison; half the field will
  send some version of it.
- "Seven days in the sunny window with no water: I'm basically
  potpourri now, but angrier." Good image, but it describes the
  plant rather than speaking to the owner, so the guilt never
  lands on anyone.
- "You charge your phone every night, but I get one drink a week?
  Bold priorities from someone made of water." A sharp accusation,
  yet the phone does the work and the plant could be any pet.
- "Day 7: I have one leaf left and it's pointing at you." Menace
  in miniature, but too slight; there is no turn, only a threat.
- "You named me, bought me a cute pot, then ghosted me for seven
  days. This is a houseplant, not a situationship." Fresh voice,
  but the dating slang dates fast and the dryness itself, the
  actual injury, never appears.
- "Formal notice: after a week unwatered I am no longer a
  houseplant, I am a fire hazard with feelings." Wounded dignity
  done well, but "formal notice" spends characters on a frame the
  will already provides more personally.

Chosen text: 103 characters, 20 words, one line, the week up
front, dignity in the middle, menace at the end, well inside the
160-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "Day seven, no water: I've drafted my will — the fern gets "
    "the good light, you get a haunted windowsill."
)

MAX_CHARS = 160


def validate(text):
    """Enforce the gate plus exactly one clean line; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end on its punchline punctuation")
    return text


def main():
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
