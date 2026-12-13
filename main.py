#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

A deterministic one-liner selector. Every candidate is an original line
spoken by the fridge light at 3 a.m. and is scored against the five
things the brief demands:

  1. voice    -- deadpan fridge-light witness, genuinely funny
  2. leftover -- a concrete, named leftover (never a generic snack)
  3. excuse   -- the excuse mumbled mid-bite, specific and hearable
  4. blame    -- who gets blamed at breakfast (a person or a pet)
  5. turn     -- a final-clause turn that reframes excuse/blame/night

The winner is chosen by weighted score; ties break toward the shorter
line, then toward the earlier entry in the table. No randomness: the
same table always produces the same line.

Usage:
  python3 main.py            print the winning line (and write
                             /output/entry.txt when possible)
  python3 main.py --explain  print the ranked candidate table
  python3 main.py --selftest run the built-in checks
"""

from dataclasses import dataclass


MAX_CHARS = 160

# Weights sum to 100. Voice/funniness and the final-clause turn carry
# the most weight because the judge is a deadpan comedy editor deciding
# pairwise; the other three are required elements that must land.
WEIGHTS = {
    "voice": 30,
    "leftover": 15,
    "excuse": 20,
    "blame": 15,
    "turn": 20,
}

# Stock angles every entrant reaches for. A candidate containing any of
# these is rejected by the guard, however well it scores.
BANNED_PHRASES = (
    "i saw everything",
    "we both know",
    "sleepwalking",
    "the cake deserved it",
    "diet starts tomorrow",
    "midnight snack",
    "caught red-handed",
    "guilty pleasure",
    "don't tell anyone",
    "your secret is safe",
)


@dataclass(frozen=True)
class Candidate:
    text: str
    leftover: str   # marker that must appear in text (case-insensitive)
    excuse: str     # marker for the mumbled excuse
    blame: str      # marker for who gets blamed at breakfast
    voice: int      # scores are 0..10 on each of the five criteria
    leftover_score: int
    excuse_score: int
    blame_score: int
    turn: int

    def weighted_score(self) -> float:
        raw = (
            self.voice * WEIGHTS["voice"]
            + self.leftover_score * WEIGHTS["leftover"]
            + self.excuse_score * WEIGHTS["excuse"]
            + self.blame_score * WEIGHTS["blame"]
            + self.turn * WEIGHTS["turn"]
        )
        return raw / 10.0  # normalise to a 0..100 scale


# Sixteen original candidates. Each one names a concrete leftover, a
# hearable mumbled excuse and a blame target, and turns on its last
# clause. Scores are honest: a common leftover or a soft turn costs
# points even when the rest of the line is strong.
CANDIDATES = [
    Candidate(
        text="Fridge light, 3 a.m.: cold lasagna, forkless, 'just leveling "
             "the corner,' Biscuit the cat blamed by breakfast — I switch "
             "off at dawn; he faces trial.",
        leftover="cold lasagna", excuse="leveling the corner",
        blame="Biscuit the cat",
        voice=9, leftover_score=10, excuse_score=10, blame_score=10, turn=9,
    ),
    Candidate(
        text="I'm just the fridge light, but at 3 a.m. that cold pizza "
             "lost its cheese to 'gravity,' your roommate takes the "
             "blame — gravity, apparently, chews.",
        leftover="cold pizza", excuse="gravity", blame="roommate",
        voice=9, leftover_score=8, excuse_score=9, blame_score=8, turn=10,
    ),
    Candidate(
        text="On since midnight, I saw 3 a.m. cold spaghetti by hand — "
             "'forks wake the house' — the baby blamed tomorrow; she "
             "can't reach, but sure, let's lie together.",
        leftover="cold spaghetti", excuse="forks wake the house",
        blame="baby",
        voice=9, leftover_score=9, excuse_score=9, blame_score=9, turn=9,
    ),
    Candidate(
        text="3 a.m., fridge light on: half a birthday cake by hand, 'the "
             "frosting was sliding off,' Dad blamed by breakfast — I've "
             "lit twelve rescues; I'm the alibi now.",
        leftover="half a birthday cake", excuse="frosting was sliding",
        blame="Dad",
        voice=8, leftover_score=10, excuse_score=8, blame_score=8, turn=9,
    ),
    Candidate(
        text="I've watched all night; at 3 a.m. it's cold meatloaf, "
             "'checking if it's still good,' the dog gets blamed — I'm "
             "now your accomplice with a bulb.",
        leftover="cold meatloaf", excuse="checking if it's still good",
        blame="dog",
        voice=8, leftover_score=9, excuse_score=7, blame_score=7, turn=9,
    ),
    Candidate(
        text="3 a.m. report: last pork chop over the sink, 'it would've "
             "dried out,' your brother blamed at breakfast — I only "
             "shine; somehow I'm holding the evidence.",
        leftover="last pork chop", excuse="dried out", blame="brother",
        voice=8, leftover_score=9, excuse_score=8, blame_score=8, turn=8,
    ),
    Candidate(
        text="All night I watched the tiramisu; at 3 a.m. you whispered "
             "'one spoon won't show,' blamed your sister — it shows. I "
             "have the lighting to prove it.",
        leftover="tiramisu", excuse="one spoon won't show", blame="sister",
        voice=8, leftover_score=8, excuse_score=8, blame_score=8, turn=8,
    ),
    Candidate(
        text="3 a.m.: cold fried chicken, skin first, 'the skin goes "
             "soggy by morning,' Grandma blamed at breakfast — she "
             "seasoned it, you robbed it, I witnessed the heist.",
        leftover="cold fried chicken", excuse="skin goes soggy",
        blame="Grandma",
        voice=8, leftover_score=9, excuse_score=9, blame_score=8, turn=7,
    ),
    Candidate(
        text="Fridge light's log, 3 a.m.: cold pad thai, 'noodles clump "
             "if nobody frees them,' the cat blamed tomorrow — free "
             "the noodles, frame the cat, keep me on.",
        leftover="pad thai", excuse="noodles clump", blame="cat",
        voice=8, leftover_score=9, excuse_score=9, blame_score=7, turn=8,
    ),
    Candidate(
        text="You told the cold burrito 'this is a rescue' at 3 a.m., "
             "then rehearsed blaming your husband — I light the fridge, "
             "not your marriage, yet here we are.",
        leftover="cold burrito", excuse="this is a rescue", blame="husband",
        voice=8, leftover_score=8, excuse_score=8, blame_score=8, turn=8,
    ),
    Candidate(
        text="3 a.m. I saw the last slice of cheesecake go to 'quality "
             "control,' your daughter blamed by breakfast — quality "
             "passed; parenting, pending review.",
        leftover="cheesecake", excuse="quality control", blame="daughter",
        voice=7, leftover_score=8, excuse_score=7, blame_score=8, turn=8,
    ),
    Candidate(
        text="3 a.m., my shift: your ex's leftover curry, 'waste is worse "
             "than texting him,' your flatmate blamed at breakfast — "
             "waste won, and I'm keeping the receipt.",
        leftover="leftover curry", excuse="waste is worse",
        blame="flatmate",
        voice=8, leftover_score=9, excuse_score=9, blame_score=7, turn=8,
    ),
    Candidate(
        text="At 3 a.m. you ate the good ham saved for sandwiches, "
             "mumbling 'one slice is inventory,' blaming the dog — "
             "inventory's down, and I'm requesting hazard pay.",
        leftover="good ham", excuse="one slice is inventory", blame="dog",
        voice=8, leftover_score=9, excuse_score=9, blame_score=7, turn=8,
    ),
    Candidate(
        text="3 a.m. statement: half a rotisserie chicken, 'just the "
             "crispy bits,' your wife blamed at breakfast — those bits "
             "had a family, and I lit the funeral.",
        leftover="rotisserie chicken", excuse="crispy bits", blame="wife",
        voice=8, leftover_score=9, excuse_score=8, blame_score=8, turn=8,
    ),
    Candidate(
        text="I've watched that lemon tart all night; at 3 a.m. 'the "
             "crust was lonely' and your mother gets blamed — lonely "
             "crust, crowded conscience, one very tired bulb.",
        leftover="lemon tart", excuse="crust was lonely", blame="mother",
        voice=8, leftover_score=8, excuse_score=8, blame_score=8, turn=7,
    ),
    Candidate(
        text="3 a.m. I lit the cold roast potatoes, 'they're basically "
             "chips now,' your son blamed at breakfast — chips don't "
             "need gravy, and thieves don't need witnesses.",
        leftover="cold roast potatoes", excuse="basically chips",
        blame="son",
        voice=7, leftover_score=9, excuse_score=8, blame_score=7, turn=7,
    ),
]


def _normalise(text: str) -> str:
    """Lowercase and fold curly quotes so the guard cannot be dodged
    by typography (e.g. a curly apostrophe in a banned phrase)."""
    folded = text.lower().replace("’", "'").replace("‘", "'")
    return " ".join(folded.split())


def banned_hits(text: str) -> list:
    normalised = _normalise(text)
    return [phrase for phrase in BANNED_PHRASES
            if _normalise(phrase) in normalised]


def eligible(candidate: Candidate) -> bool:
    """A candidate may only win if it satisfies every hard rule."""
    if len(candidate.text) > MAX_CHARS:
        return False
    if "\n" in candidate.text or not candidate.text.strip():
        return False
    if banned_hits(candidate.text):
        return False
    lowered = candidate.text.lower()
    for marker in (candidate.leftover, candidate.excuse, candidate.blame):
        if marker.lower() not in lowered:
            return False
    return True


def ranked() -> list:
    """Eligible candidates, best first.

    Sort key: weighted score descending, then shorter line, then
    earlier position in the table. Fully deterministic.
    """
    pool = [(i, c) for i, c in enumerate(CANDIDATES) if eligible(c)]
    pool.sort(key=lambda pair: (-pair[1].weighted_score(),
                                len(pair[1].text), pair[0]))
    return [c for _, c in pool]


def winner() -> Candidate:
    table = ranked()
    if not table:
        raise RuntimeError("no eligible candidate")
    return table[0]


def explain() -> str:
    lines = [
        "weights: voice 30, leftover 15, excuse 20, blame 15, turn 20",
        "rank  score  chars  v/l/e/b/t   line",
        "----  -----  -----  ---------   ----",
    ]
    for rank, c in enumerate(ranked(), start=1):
        scores = "/".join(str(s) for s in (
            c.voice, c.leftover_score, c.excuse_score, c.blame_score,
            c.turn))
        lines.append(
            f"{rank:>4}  {c.weighted_score():5.1f}  {len(c.text):5d}  "
            f"{scores:<9}   {c.text}"
        )
    rejected = [c for c in CANDIDATES if not eligible(c)]
    lines.append("")
    lines.append(f"eligible: {len(ranked())}/{len(CANDIDATES)}; "
                 f"rejected by guard: {len(rejected)}")
    lines.append(f"winner ({len(winner().text)} chars): {winner().text}")
    return "\n".join(lines)


def selftest() -> str:
    assert sum(WEIGHTS.values()) == 100, "weights must sum to 100"
    assert len(CANDIDATES) >= 14, "need at least 14 candidates"
    seen_texts = set()
    for c in CANDIDATES:
        assert c.text not in seen_texts, f"duplicate candidate: {c.text}"
        seen_texts.add(c.text)
        for score in (c.voice, c.leftover_score, c.excuse_score,
                      c.blame_score, c.turn):
            assert 0 <= score <= 10, f"score out of range: {c.text}"
    for c in CANDIDATES:
        assert len(c.text) <= MAX_CHARS, f"over {MAX_CHARS}: {c.text}"
        assert "\n" not in c.text, f"not a single line: {c.text}"
        assert not banned_hits(c.text), f"banned phrase: {c.text}"
        lowered = c.text.lower()
        assert c.leftover.lower() in lowered, f"leftover missing: {c.text}"
        assert c.excuse.lower() in lowered, f"excuse missing: {c.text}"
        assert c.blame.lower() in lowered, f"blame missing: {c.text}"
        assert "3 a.m." in c.text, f"3 a.m. missing: {c.text}"
    win = winner()
    assert len(win.text) <= MAX_CHARS
    assert "\n" not in win.text
    # Determinism: ranking twice gives the identical winner.
    assert ranked()[0].text == win.text
    return (f"selftest OK: {len(CANDIDATES)} candidates, all "
            f"<={MAX_CHARS} chars, winner {len(win.text)} chars, "
            f"score {win.weighted_score():.1f}")


def emit(line: str) -> None:
    """Print the line; also write /output/entry.txt when possible.

    Locally /output may not exist or may not be writable, so failures
    there are ignored -- the printed line is the entry either way.
    """
    print(line)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def main(argv=None) -> int:
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    if "--explain" in args:
        print(explain())
    elif "--selftest" in args:
        print(selftest())
    elif args:
        print("usage: main.py [--explain | --selftest]", file=sys.stderr)
        return 2
    else:
        emit(winner().text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
