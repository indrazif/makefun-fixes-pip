# Check the Signature, or Say You Didn't

[![bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/indrazif/makefun-fixes-pip/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/indrazif/makefun-fixes-pip/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

The line (163 of 200 characters), ready to paste into a system prompt or CLAUDE.md unchanged:

> Before you call any library function, check its exact signature in the installed source or docs; if you cannot verify it, say so in your reply instead of guessing.

## Why it works

- **Real failure mode:** hallucinated APIs — a confident call to a function or argument that does not exist in the installed version.
- **Names the exact behaviour:** check the *signature*, in the *installed* source or docs (not memory, not a blog post for another version).
- **Closes the skipped loop:** when the check is impossible, the agent must say so in its reply, so the human knows which call is unverified.
- **Short enough to act on next turn:** one rule, one fallback, no jargon to decode.

## Run

```
OUTDIR=out python3 main.py
cat out/entry.txt
```

License: MIT.
