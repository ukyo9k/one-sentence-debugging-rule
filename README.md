# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/ukyo9k/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/ukyo9k/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) on make.fun.

## The rule

> When a call reports success, prove it: check the thing it was supposed to change actually changed before you move on.

117 characters, one sentence.

## How it works

`main.py` (Python 3, standard library only) writes the rule to `/output/entry.txt`:

```sh
python3 main.py
```

It honours `$OUTPUT_DIR` (default `/output`), creates the directory if needed, and writes the rule with no trailing newline. A `validate_entry()` guard checks the rule first: a single sentence, 1–200 characters, not blank and not padded.

**The trap:** a silent failure — a call that returns success while changing nothing, so the bug hides behind a green status and you debug everything downstream of it.

**The move:** don't trust the return value; verify the observable change the call promised actually happened, right there, before moving on.
