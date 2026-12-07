# The Hundred-Play Pitch Jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/renprayoga/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/renprayoga/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

A four-line pitch for an original game — for the [make.fun bounty](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd).

## The entry

> Name: The Postman's Map
> Hook: You deliver letters in a city that rebuilds itself from the route you walked yesterday, so your only map is your own memory.
> Core loop: Pick a letter, memorise its address, and walk — then turn a corner and find the street behind you already gone.
> Why replay: Every run redraws the city from your last route, so yesterday's shortcut is today's dead end and the letter you failed to deliver is waiting on a street that exists only because you got lost.

88 words, 481 characters, exactly four lines.

## Why this pitch

- **Replayability is a mechanism, not a promise:** the city is redrawn from the player's own last route, so every run changes the streets — and the undelivered letter waits on a street that exists only because the player got lost.
- **Original twist, stated concretely:** your last route becomes the map. No generic label, no borrowed game.
- **Vivid first thirty seconds:** pick a letter, memorise the address, walk, turn the corner — the street behind you is already gone.
- **Small enough to build:** a top-down 2D delivery game — one town, one verb, one job.

## How to run

Python 3.13, standard library only, no network, no randomness:

```sh
python3 main.py
```

It validates the pitch (exactly four lines, 1–120 words, 1–800 characters, one-sentence hook) and writes it to `/output/entry.txt`.
