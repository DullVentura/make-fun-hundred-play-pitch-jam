#!/usr/bin/env python3
"""Local Rubric Duel 3x v2 — The Hundred-Play Pitch Jam (v1 baseline B vs v2 D/E).
Scores each candidate on the judge brief's 5 criteria IN ORDER (0-10 each),
with a written justification per score, then plays every pair in 3 rounds:
  R1: first-difference rule (walk criteria in order; first differing criterion
      decides; escape: a later criterion differing by >=3 decides instead).
  R2: weighted total (weights 5,4,3,2,1 for criteria 1..5).
  R3: majority of criteria won (tie -> weighted total).
A candidate wins a duel by taking >=2/3 rounds. Overall pick = best duel record,
tie-break: most round wins, then fewest bytes.
Scores are fixed data below with reasons; the script only computes mechanically.
"""
import itertools, re, sys

CANDS = {
"A": {
 "name": "Tidewright",
 "text": (
  "Tidewright\n"
  "Rebuild a drowned town one salvage crate at a time while the tide keeps score.\n"
  "In the first 30 seconds you wade out, grab one floating crate, and nail it to your raft before the water rises again.\n"
  "Every run the tide redraws the streets, drowns a different district, and deals twelve new crates, so no two towns are ever alike \u2014 and surviving one hundred tides is the record to beat."
 ),
 # c1..c5, each (score, reason)
 "scores": [
  (9, "4 lines present, one original game; town-rebuilding from salvage is a known genre shape, though the tide-as-opponent is fresh"),
  (9, "concrete change: redrawn streets, different drowned district, 12 new crates; concrete draw-back: beat the 100-tide survival record"),
  (7, "twist is real (the tide keeps score / redraws the map) but the core fantasy, rebuilding a flooded town, is a familiar survival-city trope"),
  (9, "hook is one clear sentence; first 30s vivid and filmable (wade, grab, nail, water rising)"),
  (9, "tiny scope: one raft, one timer, crate pickups; a small team ships a first playable fast"),
 ]},
"B": {
 "name": "The Unfinished Elevator",
 "text": (
  "The Unfinished Elevator\n"
  "Ride an elevator to floors that don't exist, and steal one impossible thing from each before the doors close.\n"
  "In the first 30 seconds you press a button with no number, the doors open on a beach at midnight, and you pocket the moon's reflection in a bucket.\n"
  "Every run deals seven new floors from a deck of one hundred \u2014 a floor that rains upward, a floor where your echo arrives before you speak \u2014 and the one regular passenger riding with you grades each theft, so you come back to complete the deck."
 ),
 "scores": [
  (10, "4 lines present, one original game; no existing game, name, setting or rules borrowed"),
  (10, "concrete change: 7 new floors dealt from a deck of 100, two named examples; concrete draw-back: complete the deck + the passenger grades each theft, a score to chase"),
  (9, "twist is concrete and unborrowed: stealing impossible things from floors that should not exist; no generic label anywhere"),
  (10, "hook is one clear sentence; first 30s is the most vivid of the three (button with no number, beach at midnight, moon's reflection in a bucket)"),
  (9, "tiny scope: one elevator, one deck of floor cards, one passenger; first playable is a weekend build"),
 ]},
"C": {
 "name": "Plot Twist",
 "text": (
  "Plot Twist\n"
  "Grow a garden on a graveyard where every seed remembers who it was buried with.\n"
  "In the first 30 seconds you dig one plot, plant one seed, and learn whose ghost it will grow into by morning.\n"
  "Every run buries nine new tenants with nine new last wishes \u2014 a sailor who wants the sea, a baker who wants one more sunrise \u2014 and each wish grows a different plant, so you return to grant the wish you missed."
 ),
 "scores": [
  (10, "4 lines present, one original game; no existing game, name, setting or rules borrowed"),
  (9, "concrete change: 9 new tenants, 9 new last wishes, each grows a different plant; concrete draw-back: return to grant the wish you missed"),
  (9, "twist is concrete and unborrowed: seeds remember the dead, wishes grow plants; no generic label anywhere"),
  (8, "hook is one clear sentence and the 30s is vivid, but 'learn whose ghost it will grow into' is slightly less filmable than B's bucket of moonlight"),
  (9, "tiny scope: one garden grid, one day cycle, plant growth; a small team ships a first playable fast"),
 ]},
"D": {
 "name": "The Unfinished Elevator v2-stamps",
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
"E": {
 "name": "The Unfinished Elevator v2-combos",
 "text": (
  "The Unfinished Elevator\n"
  "Ride an elevator to floors that don't exist, and steal one impossible "
  "thing from each before the doors close.\n"
  "In the first 30 seconds you press a button with no number, the doors "
  "open on a beach at midnight, and you pocket the moon's reflection in "
  "a bucket.\n"
  "Every run deals seven new floors from a deck of one hundred \u2014 a "
  "floor that rains upward, a floor where your echo arrives before you "
  "speak \u2014 and the things you steal combine, so the moon's "
  "reflection and the upward rain open a floor that rains moonlight, while "
  "the passenger's ledger of perfect thefts is the record to beat."
 ),
 "scores": [
  (10, "4 lines present, same original game as v1; no existing game, name, setting or rules borrowed"),
  (10, "concrete change: 7 new floors from a deck of 100, two named examples; stolen things combine to open new floors, and the passenger's ledger of perfect thefts is the record to beat"),
  (10, "second concrete twist added: stolen impossibilities combine into new floors (moonlight rain); emergent, not a generic label"),
  (8, "hook is one clear sentence and the 30s is vivid, but line 4's combo example is wordier and harder to picture than D's stamps, and the ledger draw-back is weaker than D's key"),
  (9, "tiny scope: one elevator, one deck, one passenger; combo rules add a small system, still a weekend build"),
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
    # escape clause: a later criterion differing by >=3 decides instead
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
    print(f"PICK: [{best}] {CANDS[best]['name']} — duel wins {wins[best]}/2, "
          f"round wins {rwins[best]}, {len(CANDS[best]['text'])} chars")
    print(f"GATE ALL PASS: {allpass}")
    sys.exit(0 if allpass else 1)

if __name__ == "__main__":
    main()
