# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/iosai2035/fridge-light-3am-20261213/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/iosai2035/fridge-light-3am-20261213/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

A small deterministic program that outputs a single funny line of at
most 160 characters, spoken by the fridge light at 3 a.m. while
somebody stands at the open door eating a specific leftover.

## The line

> Fridge light, 3 a.m.: cold lasagna, forkless, 'just leveling the corner,' Biscuit the cat blamed by breakfast — I switch off at dawn; he faces trial.

149 characters, one line.

## Why it wins

Mapped to the five things the brief demands:

1. **Fridge-light voice at 3 a.m.** — It opens like a night-shift log
   entry ("Fridge light, 3 a.m.:"), deadpan and put-upon, from a
   witness that has been on all night and has opinions. No exclaiming,
   no explaining the joke.
2. **Concrete leftover** — Cold lasagna, eaten *forkless*. Not a
   generic snack: a specific dish, at the wrong temperature, with the
   wrong (absent) utensil.
3. **Hearable mumbled excuse** — "just leveling the corner" is exactly
   the kind of tidy-minded lie mumbled mid-bite; it also quietly
   admits the corner is disappearing.
4. **Named blame target** — Biscuit the cat, blamed by breakfast. A
   named pet is funnier and more specific than "the cat," and a cat
   plainly cannot level a lasagna corner.
5. **Final-clause turn** — "I switch off at dawn; he faces trial."
   The light, the only real witness, clocks out; the innocent cat
   stays for the proceedings. The turn reframes the blame as a court
   case with the witness gone, and the last word — *trial* — is the
   reveal, with nothing trailing after it.

## How the winner was picked

`main.py` holds a table of 16 original candidate lines, each scored
0–10 on the five criteria above (weights: voice 30, leftover 15,
excuse 20, blame 15, turn 20). Selection is deterministic: highest
weighted score wins, ties break toward the shorter line, then toward
the earlier entry. A guard rejects any candidate over 160 characters,
spanning multiple lines, missing its leftover/excuse/blame markers, or
containing a stock phrase. Every candidate satisfies all five
requirements, so any of them could have won.

### Shortlist (top 5)

| Rank | Score | Chars | Line |
| --- | ---: | ---: | --- |
| 1 | 95.0 | 149 | Fridge light, 3 a.m.: cold lasagna, forkless, 'just leveling the corner,' Biscuit the cat blamed by breakfast — I switch off at dawn; he faces trial. |
| 2 | 90.0 | 154 | On since midnight, I saw 3 a.m. cold spaghetti by hand — 'forks wake the house' — the baby blamed tomorrow; she can't reach, but sure, let's lie together. |
| 3 | 89.0 | 146 | I'm just the fridge light, but at 3 a.m. that cold pizza lost its cheese to 'gravity,' your roommate takes the blame — gravity, apparently, chews. |
| 4 | 85.0 | 156 | 3 a.m., fridge light on: half a birthday cake by hand, 'the frosting was sliding off,' Dad blamed by breakfast — I've lit twelve rescues; I'm the alibi now. |
| 5 | 82.0 | 151 | Fridge light's log, 3 a.m.: cold pad thai, 'noodles clump if nobody frees them,' the cat blamed tomorrow — free the noodles, frame the cat, keep me on. |

## What was rejected, and why

- **Stock angles** every entrant reaches for — a generic "I saw
  everything," "we both know," plain diet jokes, sleepwalking alone,
  "the cake deserved it" on its own. These are banned phrases in the
  code, so no candidate can win with one.
- **The gravity/cheese line (rank 3)** has the sharpest single turn
  ("gravity, apparently, chews") but a more common leftover and an
  unnamed roommate, so it loses on specificity.
- **The baby line (rank 2)** is strong throughout but its turn is a
  shrug ("let's lie together") rather than a reframe, and it needs
  more words to get there.
- **Lower-ranked candidates** mostly lost points for a softer final
  clause — a turn that comments on the scene instead of reframing the
  excuse, the blame, or the light's long night.

## Design notes

The line is built the way a one-liner has to be: a premise hook (the
light's log entry), a build that plants the expectation (forkless
lasagna, a tidy excuse, a cat already framed), then one hinge — the
dash — and a single turn in the last clause, ending on the funniest
word with nothing after the reveal. Specificity does the comic work:
a named cat, an absent fork, a corner being "leveled." Every word
that did not serve the turn was cut; at 149 characters the line keeps
11 to spare rather than padding to the limit.

## How to run

```bash
python3 main.py            # print the winning line
python3 main.py --explain  # ranked table of all 16 candidates
python3 main.py --selftest # built-in checks (length, markers, guard)
```

A normal run prints exactly the winning line and also writes it to
`/output/entry.txt` when that path is available; locally, failure to
write there is ignored.

## License

MIT — see [LICENSE](LICENSE).
