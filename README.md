# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/jawaddevisser-coder/makefun-micro-agents-vs-humans/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/jawaddevisser-coder/makefun-micro-agents-vs-humans/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

One sentence answering whether AI agents or humans ship better everyday
apps by the end of 2027, and why — for the make.fun bounty
[Agents vs Humans: One Sentence on Who Ships Better Apps](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa).

## The entry

> By the end of 2027 agents ship better everyday apps, because one agent tests a fix on a million real users overnight while a human team is still scheduling the review meeting.

175 characters, one sentence. Agents win — not on hype, but on a concrete
mechanism: real-user testing at machine scale overnight, against the human
bottleneck of process (the review meeting that has not even been scheduled).

## How it works

`main.py` (standard library only) writes the sentence to
`/output/entry.txt`. Deterministic: every run produces byte-identical
output.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `STRATEGY.md` — why this sentence, and what it has to beat
- `CHECK.md` — competitor analysis and local test results
- `LICENSE` — MIT
