#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting -- make.fun bounty entry.

Writes one line (120 characters) to /output/entry.txt: a person's
excuse for skipping a meeting. Deterministic, no network,
no files outside this repo, no secrets.

Candidate contest (7 one-liners, head-to-head on the judge's criteria,
in the brief's own order: 1 on subject first, then 2 humour, then
3 sounds like something a person would really say, then 4 freshness,
then 5 economy):

1. WINNER (120 chars): "Sorry, I have to skip the meeting, my car
   keys are in the fridge and my lunch is in the ignition, so today
   is cancelled."
2. "Sorry, I have to miss the meeting, my houseplant filed a noise
   complaint against me and we are in mediation now." (112) - a
   genuinely absurd premise with a deadpan ending, but nobody
   actually tells their boss they are in mediation with a plant:
   it reads as a joke about an excuse rather than an excuse, so
   it loses on criterion 3, and one premise is one laugh where the
   winner has two beats plus a kicker.
3. "Sorry, I have to miss the meeting, my neighbour's parrot
   learned my voice and keeps accepting meetings on my behalf."
   (116) - fresh and specific, but again it sounds like a line
   written to be funny, not a reason a frazzled person would
   actually send; the winner's swap of keys and lunch is the kind
   of real morning disaster people confess to, so it wins on
   criteria 2 and 3.
4. "Can't make the meeting, my Wi-Fi only works in the bathroom
   now and I am not taking a work call from the toilet." (112) -
   relatable and believable, but the toilet punchline is the turn
   everyone sees coming, so the winner's two-way swap is the more
   surprising laugh (criterion 2) and the fresher wording
   (criterion 4).
5. "Sorry, I can't make the meeting, my smoke alarm decided today
   is the day and I have to supervise it until it calms down."
   (120) - dry and believable, but a single beat: the alarm is the
   whole joke and "supervise it" is only a shrug, where the winner
   escalates (keys in the fridge, then lunch in the ignition) and
   lands a kicker, so it loses on criterion 2.
6. "I can't make the meeting, my cat sat on my laptop during the
   standup and now she is the project lead." (101) - the "project
   lead" twist is charming, but a cat on a laptop is a reason the
   judge has heard a hundred times, so it loses on freshness
   (criterion 4), and the winner's swap is a premise nobody else
   is running.
7. "Sorry, I can't make the meeting, my smart fridge booked itself
   a repair visit and will not stop beeping until I stay home."
   (122) - one appliance gag stretched over a whole line; the
   beeping never twists, so it loses on humour to the winner's
   escalating swap, and on economy because the setup eats the
   line before the joke arrives.

Why the winner wins: on criterion 1 it is squarely an excuse for
skipping a meeting, stated up front ("Sorry, I have to skip the
meeting"). On criterion 2 it earns the bigger laugh in two beats:
first the swap (keys in the fridge), then the escalation (lunch in
the ignition), then the kicker ("so today is cancelled"), a
surrender that makes the disaster feel earned rather than invented.
On criterion 3 it sounds exactly like something a real person
would text their boss on a bad morning: a small true detail (keys,
lunch) gone wrong in a way anyone can picture. On criterion 4 it
is fresh: no dog, no traffic, no Wi-Fi died, just a morning where
everything went into the wrong place. On criterion 5 it lands in
one read, 120 characters, no wasted words before the joke and no
ending that needs explaining.

Pairwise verdicts, winner against each rival: vs 2, a real
confession beats a joke about an excuse; vs 3, two concrete
disasters plus a kicker beat one absurd premise; vs 4, a surprising
swap beats a punchline everyone sees coming; vs 5, an escalating
two-beat joke beats a single dry beat; vs 6, a fresh premise beats
a cat joke heard a hundred times; vs 7, a joke that twists twice
beats an appliance gag that never twists.

Revision note (coordinator, after the builder's first draft): the
draft's gate checked length and shape but never checked that the
line actually contains words, so a line of pure digits and
punctuation could have passed while not being an excuse at all;
validate() now requires at least one letter. The winning line
itself is unchanged: the revision only hardens the gate around it.
"""

import os

# The winning line (120 characters, one line, no trailing newline).
LINE = "Sorry, I have to skip the meeting, my car keys are in the fridge and my lunch is in the ignition, so today is cancelled."

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

MAX_CHARS = 140


def validate(text: str) -> None:
    """Gate: 1-140 characters, non-blank, exactly one line, no em dash."""
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "\u2014" in text:
        raise SystemExit("entry must not contain an em dash")
    if not any(ch.isalpha() for ch in text):
        raise SystemExit("entry must contain at least one letter")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")


def main() -> None:
    line = LINE.strip()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify what actually landed on disk: exact content, one line,
    # within the gate, and mode 0644.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("entry.txt content mismatch")
    validate(written)
    if oct(os.stat(OUTPUT_PATH).st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt mode is not 0644")


if __name__ == "__main__":
    main()
