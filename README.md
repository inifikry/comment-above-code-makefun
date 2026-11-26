[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/inifikry/comment-above-code-makefun/rank.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/inifikry/comment-above-code-makefun/reward.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)

# The Comment Above the Code

Entry for the make.fun bounty `u-mfnakmal-the-comment-above-the-code-35e38026`.

## What it does

`main.py` (Python 3, standard library only) writes a single line to
`/output/entry.txt`: a comment a developer might leave above fragile
production code, funny because it is painfully honest.

## The line

> // The sleep(500) below is load-bearing. Remove it and invoicing breaks. I have the incident report to prove it.

The joke: a magic `sleep(500)` nobody dares remove, because the last
person who touched it broke invoicing — and the incident report exists
to prove it. A timing hack holding up a billing path is exactly the kind
of load-bearing accident real codebases run on.

## Run

```sh
python3 main.py
```

Deterministic: every run writes the same bytes (112 characters, one line,
no trailing newline).
