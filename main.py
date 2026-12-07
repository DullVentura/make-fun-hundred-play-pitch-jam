"""The Hundred-Play Pitch Jam — make.fun entry (v1).

Writes one four-line pitch for an original game to /output/entry.txt,
deterministically, with no external dependencies.

v1 design (judge brief, criteria in order): the pitch is one original game
with all four lines present; replayability is concrete (seven new floors
dealt from a deck of one hundred every run, two named examples, plus the
regular passenger grading each theft, so there is a deck to complete and a
score to chase); the twist is concrete, not a generic label (stealing
impossible things from floors that should not exist); the hook is one clear
sentence and the first 30 seconds are vivid enough to retell (a button with
no number, a beach at midnight, the moon's reflection in a bucket); the
scope is tiny (one elevator, one deck of floor cards, one passenger),
so a small team can ship a first playable version in a weekend.
525 characters, 98 words — well inside the 120-word / 800-character caps,
and shorter than the field's long pitches, which also helps the byte
tie-break on an exact rate tie.
"""
from pathlib import Path

PITCH = (
    "The Unfinished Elevator\n"
    "Ride an elevator to floors that don't exist, and steal one impossible "
    "thing from each before the doors close.\n"
    "In the first 30 seconds you press a button with no number, the doors "
    "open on a beach at midnight, and you pocket the moon's reflection in "
    "a bucket.\n"
    "Every run deals seven new floors from a deck of one hundred \u2014 a "
    "floor that rains upward, a floor where your echo arrives before you "
    "speak \u2014 and the one regular passenger riding with you grades each "
    "theft, so you come back to complete the deck."
)


def validate(pitch: str) -> None:
    """Check the pitch against the brief: exactly four lines, at most
    120 words and 800 characters, hook exactly one sentence, no line blank."""
    lines = pitch.split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "no line may be blank"
    assert len(pitch.split()) <= 120, "pitch is over the 120-word limit"
    assert len(pitch) <= 800, f"pitch is {len(pitch)} chars, over 800"
    hook = lines[1]
    sentences = [s for s in hook.replace("?", ".").replace("!", ".").split(".")
                 if s.strip()]
    assert len(sentences) == 1, "hook must be exactly one sentence"


def main() -> None:
    validate(PITCH)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PITCH + "\n", encoding="utf-8")
    print(PITCH)
    print(f"({len(PITCH)} characters, {len(PITCH.split())} words, 4 lines)")


if __name__ == "__main__":
    main()
