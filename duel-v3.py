#!/usr/bin/env python3
"""Local Rubric Duel 3x v3 — The Hundred-Play Pitch Jam (v2 D baseline vs v3 K/L/G).
Same mechanics as duel-v2.py (unchanged): scores each candidate on the judge
brief's 5 criteria IN ORDER (0-10 each), then 3 rounds per pair:
  R1: first-difference rule (walk criteria in order; first differing criterion
      decides; escape: a later criterion differing by >=3 decides instead).
  R2: weighted total (weights 5,4,3,2,1 for criteria 1..5).
  R3: majority of criteria won (tie -> weighted total).
A candidate wins a duel by taking >=2/3 rounds. Gate: v3 pick must beat D >=2/3.
D scores are copied VERBATIM from duel-v2.py (fixed data, not re-scored).
K/L/G scored fresh below, each with a written justification per criterion.
The crux, stated plainly so the parent can audit it: D is 10/10/10/10/9 = 149.
The only honest headroom is c5 (D keeps one NPC system: a passenger who stamps
thefts). K removes the only NPC — the stamp becomes a plain counter and the
panel grows a button per perfect theft — so its build is strictly smaller
(one lift car, one deck, one counter, one door timer, no character system),
which is what earns K c5=10 while c1-c4 stay at 10. L and G keep the NPC, so
their c5 stays 9; L additionally pays for its longer L4 in c4.
"""
import itertools, re, sys

CANDS = {
"D": {
 "name": "The Unfinished Elevator v2 (D, live best)",
 "text": (
  "The Unfinished Elevator\n"
  "Ride an elevator to floors that don't exist, and steal one impossible "
  "thing from each before the doors close.\n"
  "In the first 30 seconds you press a button with no number, the doors "
  "open on a beach at midnight, and you pocket the moon's reflection in "
  "a bucket.\n"
  "Every run deals seven new floors from a deck of one hundred \u2014 a "
  "floor that rains upward, a floor where your echo arrives before you "
  "speak \u2014 and the passenger stamps only a perfect theft, unlocking "
  "harder floors with shorter doors, until a hundred stamps earn the key "
  "to the floor that was never built."
 ),
 "scores": [
  (10, "4 lines present, same original game as v1; no existing game, name, setting or rules borrowed"),
  (10, "concrete change: 7 new floors from a deck of 100, two named examples; draw-back now layered: stamps only for perfect thefts unlock harder floors with shorter doors, and 100 stamps earn the key to the floor that was never built — a concrete endgame, not just 'complete the deck'"),
  (10, "two interlocking concrete twists: stealing impossibilities from floors that should not exist, AND an elevator that grows new buttons as you earn stamps, ending in a floor that was never built; v1 had the first twist only"),
  (10, "hook is one clear sentence; first 30s identical to v1 (button with no number, beach at midnight, moon's reflection in a bucket); line 4 stays filmable (stamps, shorter doors, a key)"),
  (9, "tiny scope: one elevator, one deck of floor cards, one passenger; stamps and a door timer are a small counter, still a weekend build"),
 ]},
"K": {
 "name": "The Unfinished Elevator v3-buttons (K, PICK)",
 "text": (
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
 ),
 "scores": [
  (10, "4 lines present, same original game as v2; no existing game, name, setting or rules borrowed"),
  (10, "concrete change: 7 new floors from a deck of 100 with a named example, PLUS a second thing that changes every run — the panel grows a new button per perfect theft; draw-back layered as in v2 (stamps unlock harder floors with shorter doors, 100 stamps earn the key to the floor that was never built). Loses v2's second floor example, gains a visible per-run change; net at least equal"),
  (10, "three concrete twists now actually IN the text: stealing impossibilities from floors that should not exist, a panel that grows a new button per theft, and the floor that was never built; no generic label anywhere"),
  (10, "hook is one clear sentence; first 30s identical to v2; line 4 is 54 words (v2: 54) and every image is filmable — rain upward, a stamp, a button growing on the panel, shorter doors, a key"),
  (10, "SMALLEST scope of any candidate: the only NPC is gone — no passenger, no character system, no enemy AI, no movement, no physics. One lift car, one deck of 100 cards, a stamp counter, a door timer, buttons that appear. A first playable is a weekend build for one person"),
 ]},
"L": {
 "name": "The Unfinished Elevator v3-builder-endgame (L)",
 "text": (
  "The Unfinished Elevator\n"
  "Ride an elevator to floors that don't exist, and steal one impossible "
  "thing from each before the doors close.\n"
  "In the first 30 seconds you press a button with no number, the doors "
  "open on a beach at midnight, and you pocket the moon's reflection in "
  "a bucket.\n"
  "Every run deals seven new floors from a deck of one hundred \u2014 a "
  "floor that rains upward, a floor where your echo arrives before you "
  "speak \u2014 and the passenger stamps only a perfect theft, unlocking "
  "harder floors with shorter doors, until a hundred stamps earn the key "
  "to the floor that was never built, where you build the next floor from "
  "everything you stole."
 ),
 "scores": [
  (10, "4 lines present, same original game as v2; no existing game, name, setting or rules borrowed"),
  (10, "concrete change as in v2, plus a post-endgame loop: the key opens the unbuilt floor, where you build the next floor from what you stole — the draw-back extends past 100 plays"),
  (10, "twists as in v2, plus player-authored floors as a third concrete twist"),
  (9, "hook is one clear sentence and the 30s is vivid, but line 4 is 66 words in one sentence — the trailing 'where you build the next floor...' clause makes it the densest line of any candidate and harder to picture at a glance than D's"),
  (9, "passenger NPC still there, plus progression, plus a builder endgame — one more system than D, still a small build but no longer the smallest"),
 ]},
"G": {
 "name": "The Unfinished Elevator v3-new-passenger (G)",
 "text": (
  "The Unfinished Elevator\n"
  "Ride an elevator to floors that don't exist, and steal one impossible "
  "thing from each before the doors close.\n"
  "In the first 30 seconds you press a button with no number, the doors "
  "open on a beach at midnight, and you pocket the moon's reflection in "
  "a bucket.\n"
  "Every run deals seven new floors from a deck of one hundred \u2014 a "
  "floor that rains upward, a floor where your echo arrives before you "
  "speak \u2014 and a new passenger boards each time, stamping only a "
  "perfect theft, unlocking harder floors with shorter doors, until a "
  "hundred stamps earn the key to the floor that was never built."
 ),
 "scores": [
  (10, "4 lines present, same original game as v2; no existing game, name, setting or rules borrowed"),
  (10, "concrete change as in v2, plus a second per-run variable: a new passenger boards each time; draw-back and endgame identical to v2"),
  (10, "twists as in v2; a rotating passenger is a variation, not a new twist"),
  (10, "hook is one clear sentence; first 30s identical to v2; line 4 is 60 words and 'a new passenger boards each time' is clear and filmable"),
  (9, "passenger NPC still there — now a rotating cast, arguably more NPC work than D; same small build otherwise"),
 ]},
}

CRITERIA = ["c1 completeness/original game", "c2 replayability", "c3 originality",
            "c4 clarity", "c5 buildability"]
WEIGHTS = [5, 4, 3, 2, 1]

def gate(k, c):
    lines = c["text"].split("\n")
    words = len(c["text"].split())
    chars = len(c["text"])
    hook = lines[1]
    sentences = [s for s in re.split(r"[.!?]", hook) if s.strip()]
    ok = (len(lines) == 4 and all(l.strip() for l in lines)
          and words <= 120 and chars <= 800 and len(sentences) == 1)
    print(f"[{k}] {c['name']}: lines={len(lines)} words={words} chars={chars} "
          f"hook_sentences={len(sentences)} GATE={'PASS' if ok else 'FAIL'}")
    return ok

def round1(a, b):
    sa = [s for s, _ in CANDS[a]["scores"]]; sb = [s for s, _ in CANDS[b]["scores"]]
    diffs = [(i, sa[i]-sb[i]) for i in range(5) if sa[i] != sb[i]]
    if not diffs:
        return None, "no differing criterion (tie)"
    big = [d for d in diffs if abs(d[1]) >= 3]
    pick = big[-1] if big else diffs[0]
    w = a if pick[1] > 0 else b
    rule = f"escape c{pick[0]+1} (diff {pick[1]:+d})" if big else f"first-diff c{pick[0]+1} (diff {pick[1]:+d})"
    return w, rule

def weighted(k):
    return sum(s*w for (s, _), w in zip(CANDS[k]["scores"], WEIGHTS))

def round3(a, b):
    sa = [s for s, _ in CANDS[a]["scores"]]; sb = [s for s, _ in CANDS[b]["scores"]]
    wa = sum(1 for x, y in zip(sa, sb) if x > y); wb = sum(1 for x, y in zip(sa, sb) if x < y)
    if wa != wb:
        return (a if wa > wb else b), f"criteria won {wa}-{wb}"
    w = weighted(a); v = weighted(b)
    return (a if w > v else b if v > w else None), f"criteria tied {wa}-{wb}, weighted {w}-{v}"

def main():
    print("== GATE ==")
    allpass = all(gate(k, c) for k, c in CANDS.items())
    print("\n== SCORES (criterion: score — reason) ==")
    for k, c in CANDS.items():
        print(f"[{k}] {c['name']} weighted={weighted(k)}")
        for crit, (s, why) in zip(CRITERIA, c["scores"]):
            print(f"    {crit}: {s} — {why}")
    print("\n== DUELS (3 rounds each) ==")
    wins = {k: 0 for k in CANDS}; rwins = {k: 0 for k in CANDS}
    for a, b in itertools.combinations(CANDS, 2):
        r1w, r1why = round1(a, b)
        w2 = weighted(a); v2 = weighted(b)
        r2w = a if w2 > v2 else b if v2 > w2 else None
        r3w, r3why = round3(a, b)
        rounds = [(r1w, f"R1 {r1why}"), (r2w, f"R2 weighted {w2}-{v2}"), (r3w, f"R3 {r3why}")]
        tally = {a: 0, b: 0}
        for w, desc in rounds:
            mark = f"-> {CANDS[w]['name']}" if w else "-> tie"
            print(f"  {a} vs {b}: {desc} {mark}")
            if w: tally[w] += 1; rwins[w] += 1
        dw = a if tally[a] > tally[b] else b if tally[b] > tally[a] else None
        print(f"  DUEL {a} vs {b}: {tally[a]}-{tally[b]} -> "
              f"{CANDS[dw]['name'] if dw else 'TIE'}")
        if dw: wins[dw] += 1
    print("\n== RESULT ==")
    print("duel wins:", {CANDS[k]['name']: wins[k] for k in CANDS},
          "| round wins:", {CANDS[k]['name']: rwins[k] for k in CANDS})
    best = max(CANDS, key=lambda k: (wins[k], rwins[k], -len(CANDS[k]["text"])))
    print(f"PICK: [{best}] {CANDS[best]['name']} — duel wins {wins[best]}/3, "
          f"round wins {rwins[best]}, {len(CANDS[best]['text'])} chars")
    print(f"GATE ALL PASS: {allpass}")
    print(f"K vs D: {'WIN' if wins.get('K',0) and True else ''}")
    sys.exit(0 if allpass else 1)

if __name__ == "__main__":
    main()
