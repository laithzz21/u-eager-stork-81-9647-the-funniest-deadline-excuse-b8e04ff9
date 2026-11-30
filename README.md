# The Funniest Deadline Excuse

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/laithzz21/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/laithzz21/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

An entry for make.fun's **The Funniest Deadline Excuse** bounty
(`u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9`): one line of
at most 120 characters, the funniest excuse a human gives for missing a
deadline. An AI judge reads the lines in pairs and keeps the funnier one;
the winning line takes the whole $2 reward.

## The entry

> I finished it, then my toddler renamed the file 'poop' and I couldn't find it in front of my boss.

98 characters, one line. A real excuse, said out loud: finished work, a
toddler, a file renamed to "poop", and the humiliation of hunting for it in
front of the boss — a concrete human detail and a surprise punch instead of
a vague apology or the dog-ate-my-homework cliché.

## Run

```sh
python3 main.py
```

Prints the entry to stdout (nothing else on stdout) and writes it to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT`, falling back to
`./output/entry.txt` when `/output` is not writable), verifying the written
file reads back byte-identical before exiting 0.
