[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yugot-coder/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yugot-coder/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

# One Line, No Mercy: Roast Your Codebase

make.fun entry for competition
`u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2` — see the bounty on
[make.fun](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## The entry

One brutally honest line roasting a messy codebase — the repo whose only
passing test asserts nothing:

> My repo's only passing test asserts nothing, making it the most honest code in the project — it promises nothing and delivers exactly that.

139 characters — inside the competition gate of 1–180 characters.

## How to run

```sh
python3 main.py
```

`main.py` (stdlib only) writes the line to `/output/entry.txt`,
creating `/output` if needed, then re-reads the file and validates it:
valid UTF-8, 1–180 characters, a single line, exactly one sentence,
not only whitespace. Any violation fails hard with a non-zero exit.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 180 characters, not
only whitespace. This entry is 139 characters, one line.
