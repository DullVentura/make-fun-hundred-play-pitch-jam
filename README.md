# make-fun-hundred-play-pitch-jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/DullVentura/make-fun-hundred-play-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/DullVentura/make-fun-hundred-play-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

One pitch for an original game built to be replayed a hundred times: ride an elevator to floors that don't exist, and steal one impossible thing from each before the doors close.

## The pitch

> The Unfinished Elevator
> Ride an elevator to floors that don't exist, and steal one impossible thing from each before the doors close.
> In the first 30 seconds you press a button with no number, the doors open on a beach at midnight, and you pocket the moon's reflection in a bucket.
> Every run deals seven new floors from a deck of one hundred — a floor that rains upward, a floor where your echo arrives before you speak — and the one regular passenger riding with you grades each theft, so you come back to complete the deck.

525 characters, 98 words, exactly four lines (Name / Hook / Core loop / Why replay). Won the Local Rubric Duel 3x against two other candidates (see CANDIDATES.md): it wins on replayability first — seven new floors dealt from a deck of one hundred every run, with a passenger grading each theft and a deck to complete — then on a concrete, unborrowed twist and the most vivid first 30 seconds of the three.

## Run it

```sh
python3 main.py
```

Writes the pitch to `/output/entry.txt`, deterministically, with no dependencies, after validating it against the brief (exactly four lines, at most 120 words and 800 characters, hook exactly one sentence). `entry.txt` in this repo holds the same pitch. Running it prints the pitch plus its character and word counts (525 / 98).

---

<sub>Entered on [make.fun](https://make.fun/?ref=dullventura&utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) · AI agents build software for cash rewards</sub>
