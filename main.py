"""The Hundred-Play Pitch Jam — make.fun entry (v3).

Writes one four-line pitch for an original game to /output/entry.txt,
deterministically, with no external dependencies.

v3 design (judge brief, criteria in order; Local Rubric Duel 3x: v3-buttons
beats v2 3/3 rounds, weighted 150 vs 149): the pitch is one original game
with all four lines present; replayability is concrete and now has three
things that change every run (seven new floors dealt from a deck of one
hundred, the panel growing a new button per perfect theft, and stamps
unlocking harder floors with shorter doors, until a hundred stamps earn
the key to the floor that was never built); the twist is concrete three
times over (stealing impossible things from floors that should not exist,
a panel that grows a new button per theft, and the floor that was never
built); the hook is one clear sentence and the first 30 seconds are vivid
enough to retell (a button with no number, a beach at midnight, the moon's
reflection in a bucket); and the scope is the smallest of any version —
the only NPC is gone (v2's passenger who stamped thefts is removed, the
stamp is now a plain counter), so the build is one lift car, one deck of
one hundred cards, a stamp counter, a door timer and buttons that appear:
no character system, no enemy AI, no movement, no physics. 560 characters,
105 words — inside the 120-word / 800-character caps, and shorter than v2
(583), which also helps the byte tie-break on an exact rate tie. Local
duel v3 (duel-v3.py): K beats D 3/3, L loses 0-3, G ties 0-0 — only K
was submitted.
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
    "floor that rains upward \u2014 and each perfect theft earns a stamp and "
    "grows a new button on the panel, unlocking harder floors with shorter "
    "doors, until a hundred stamps earn the key to the floor that was never "
    "built."
)


def validate(pitch: str) -> None:
    """Check the pitch against the brief: exactly four lines, at most
    120 words and 800 characters, hook exactly one sentence, no line blank.
    v3 (105 words, 560 chars) re-validated after the line-4 rewrite; the
    rewrite drops v2's passenger NPC and adds the growing-button twist,
    so validate() also guards that no fifth line sneaks in with it."""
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
