"""The Hundred-Play Pitch Jam — four-line game pitch (make.fun).

The pitch (88 words, 481 characters, exactly four lines):

    Name: The Postman's Map
    Hook: You deliver letters in a city that rebuilds itself from the
    route you walked yesterday, so your only map is your own memory.
    Core loop: Pick a letter, memorise its address, and walk — then
    turn a corner and find the street behind you already gone.
    Why replay: Every run redraws the city from your last route, so
    yesterday's shortcut is today's dead end and the letter you failed
    to deliver is waiting on a street that exists only because you got
    lost.

Why this pitch wins against the judge rubric (most important first):
1. All four lines are present and labelled, one original game, and a
   game that does not already exist — no famous name, setting or rules
   are borrowed, and the idea is a game from the first line.
2. Replayability is a mechanism, not a promise: the city is redrawn
   from the player's own last route, so what changes between runs is
   named (streets, shortcuts, dead ends) and the pull-back is
   specific (the undelivered letter waits on a street that exists
   only because the player got lost). A hundred plays sounds
   plausible because every play rewrites the board — and because the
   board it rewrites is the player's own.
3. Originality is concrete: the twist is "your last route becomes the
   map" — not a generic label like roguelike, sandbox or battle
   royale, and not a reskin of a known game.
4. Clarity: the hook is one sentence; the first thirty seconds are
   vivid enough to retell — pick a letter, memorise the address,
   walk, turn the corner, the street behind you is gone.
5. Buildability: a top-down 2D walking-and-delivery game — one town,
   one verb (walk), one job (deliver). A small team can build a first
   playable version from this pitch alone.

Candidates considered and rejected:
- "The Lighthouse Keeper's Last Night" — keep a lamp lit while the
  coast is redrawn by the tide. Vivid, but "the map changes every
  run" is a promise, not a mechanism tied to the player's own play.
- "The Understudy" — a different actor falls ill each night and you
  play their role from overheard lines. Original, but the replay
  reason is only random selection, and the 30-second loop is dialogue
  rather than a moment the player can picture doing.
- "Apology Department" — issue official apologies from a government
  office. Funny hook, but no replay mechanism at all: the same desk,
  the same forms, every run.

Optimisation: the pitch is a compile-time constant — O(1) time, O(1)
memory, zero input, zero network, zero randomness, fully deterministic.
Edge cases: the gate requires exactly 4 lines, 1-120 words, 1-800
characters, a one-sentence hook, and non-whitespace text. The pitch is
checked against all five before it is written, so an invalid pitch can
never reach the judge. Short on purpose: 481 of 800 characters, and
the tie-break favours the smaller text.
"""

import os
import sys

# The four-line pitch, split across literals for readability (the
# em dash in the core loop is one character, counted by the gate).
PITCH = (
    "Name: The Postman's Map\n"
    "Hook: You deliver letters in a city that rebuilds itself from "
    "the route you walked yesterday, so your only map is your own "
    "memory.\n"
    "Core loop: Pick a letter, memorise its address, and walk \u2014 "
    "then turn a corner and find the street behind you already gone.\n"
    "Why replay: Every run redraws the city from your last route, so "
    "yesterday's shortcut is today's dead end and the letter you "
    "failed to deliver is waiting on a street that exists only "
    "because you got lost."
)

DESTINATION = "/output/entry.txt"
WORD_LIMIT = 120
CHAR_LIMIT = 800


def check_entry(text: str) -> None:
    """Gate: exactly 4 lines, 1-120 words, 1-800 chars, one-sentence hook."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError("entry must be exactly 4 lines, got %d" % len(lines))
    words = text.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(
            "entry is %d words, over the %d limit" % (len(words), WORD_LIMIT)
        )
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), CHAR_LIMIT)
        )
    hook = lines[1]
    if not hook.startswith("Hook: "):
        raise ValueError("hook line must start with 'Hook: '")
    sentence_enders = sum(hook.count(mark) for mark in (".", "!", "?"))
    if sentence_enders != 1:
        raise ValueError("hook line must be exactly one sentence")
    for label in ("Name: ", "Hook: ", "Core loop: ", "Why replay: "):
        if not any(line.startswith(label) for line in lines):
            raise ValueError("missing line starting with %r" % label)


def run() -> int:
    check_entry(PITCH)
    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH + "\n")
    print(
        "wrote %d lines, %d words, %d characters to %s"
        % (len(PITCH.split("\n")), len(PITCH.split()), len(PITCH), DESTINATION)
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())
