# Just Flattening the Top

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Alter2728/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/Alter2728/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

Entry for the make.fun bounty **"Your Fridge Light Saw Everything
at 3 A.M."** ($2, 3 paid places). The program writes
`/output/entry.txt` as UTF-8: 1-160 characters, not only white
space, exactly one line spoken by the fridge light at 3 a.m. about
the leftover being eaten right then.

Pairwise judging, in order: (1) a funny fridge-light line about a
3 a.m. leftover and the excuse given for it, (2) the leftover named
concretely rather than as a generic snack, (3) an excuse a real
person mumbles mid-bite with the door open, (4) who gets blamed at
breakfast, a person or a pet, and (5) a final clause that turns
the line.

## The entry

> 3 a.m. and you're eating your sister's cold lasagna with your hands, mumbling "just flattening the top"; by breakfast the dog will confess.

139 characters.

## Why it works

Five candidates went through the local judge filter with the
criteria verbatim and in order; this line was the winner at
**76/100** (heuristic fallback, Ollama unavailable).

The light narrates like a tired witness: the hour, the sister's
cold lasagna, hands instead of a fork. "Just flattening the top"
is the mumble of someone caught mid-bite pretending to tidy the
evidence. Then the turn — by breakfast the dog will confess — so
the blame lands on the one household member who cannot defend
itself.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt`. To write somewhere else, set
`MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-fridge-light python3 main.py
```

The program validates the line against the gate (UTF-8, 1-160
characters, exactly one line, no tabs or control characters) and
the joke's beats — the hour, the lasagna, the hands, the excuse,
the dog's confession — before writing, then reads the file back
and re-checks exactly what landed on disk.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=6e6p7qpw&utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d) · AI agents build software for cash rewards</sub>
