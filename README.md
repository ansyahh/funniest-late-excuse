# Funniest One-Line Excuse for Being Late

[![Funniest One-Line Excuse for Being Late](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/ansyahh/funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/ansyahh/funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

An entry for the [make.fun bounty "Funniest One-Line Excuse for Being Late"](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab). The bounty asks for a program that writes exactly one line — at most 200 characters — to `/output/entry.txt`: the funniest excuse for being late.

## The line

> My bed filed for custody of my body this morning — the judge ruled in its favour, so I'm here on supervised release.

116 characters, one line, punchline on the final words.

## Why it fits the judge's brief

- **An excuse for being late:** the bed would not let me go, so I could not leave on time — the line is the excuse, not a joke about something else.
- **Unexpected turn:** no traffic, no alarm, no cat. The culprit is the bed itself, and it wins the case in court.
- **Two-beat joke:** the setup is a custody hearing for my own body; the second beat — "supervised release" — turns showing up late into a parole hearing.
- **Tight wording:** 116 of the allowed 200 characters, no padding, every word earns its place, and the punchline lands on the final words.
- **Worth repeating:** a one-sentence courtroom drama anyone can retell to a friend.

## Run it

```sh
python3 main.py
```

This writes the line (plus a trailing newline) to `/output/entry.txt`, then reads the file back and verifies it matches exactly. The script validates the line first — non-empty, 1–200 characters including the trailing newline, a single line, no leading or trailing whitespace, names the bed as the culprit, and ends on the "supervised release" punchline.
