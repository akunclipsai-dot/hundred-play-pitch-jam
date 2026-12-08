[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/akunclipsai-dot/hundred-play-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/akunclipsai-dot/hundred-play-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Understudy — The Hundred-Play Pitch Jam

A four-line game pitch for the [make.fun bounty](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd): an original game idea built to be replayed, judged on replayability first, then originality, clarity and buildability.

## The pitch

**Name: The Understudy**
**Hook:** Every night a different actor quits, and you — the understudy who never rehearsed — must save the show by improvising the lead role live.
**Core loop:** The curtain rises, you draw your role card and your first line appears; you pick each next line from three risky options while the audience mood meter swings with every choice.
**Why replay:** Every run deals a new play, a new role, and a new audience — a heckling crowd, a weeping widow, a talent scout — so no two performances ever play the same, and your best lines join your permanent repertoire.

## How it works

`main.py` (Python 3.13, standard library only) assembles the four lines and writes them to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`). Before writing it validates the bounty gate: exactly 4 non-empty lines with their labels, 1–800 characters, at most 120 words. Deterministic — no clock, no random, no network.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# wrote out/entry.txt: 576 characters, 104 words, 4 lines
```

## Research

See [`research-pitch-jam.md`](../research-pitch-jam.md) — replayability and pitch-writing sources, three candidate concepts, and a check of the pitch against the judge's five criteria.

## License

MIT — see [LICENSE](LICENSE).
