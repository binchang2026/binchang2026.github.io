# find-waste: where a process loses time, for AI agents

Give it a log of any process, whatever the trade: support tickets, CI pipelines, agent runs, order handling, a production line. It says where the time goes and what to fix first. One file, Node 18 or newer, no packages, no network, free.

## What it needs

A CSV with one row for each step of each case:

```
case,step,start,end,ok
T1,read,2027-01-04 09:00,2027-01-04 09:10,1
T1,approve,2027-01-04 11:10,2027-01-04 11:15,1
```

`who`, `ok`, `gap` and `key` are optional. For agent runs, send `key`: what the step worked on, such as a fingerprint of the tool input. Then only the same step on the same key counts as done again, not every second call of one tool. Use `gap` when the time before a step was not waiting, for example `writing`. Set `repeats_are_normal` for shifts or a daily routine, where the same step comes back by design.

## What comes back

1. The paths cases take
2. Working time against waiting time
3. The step that work waits for
4. Steps done again
5. Steps that are fast one time and slow the next
6. Waste in minutes: waiting, done again, failed. It also names the kinds of waste this log cannot show
7. The three things to fix first, with an estimate and how to check it afterwards

Rows that cannot be right, such as an end before a start, are left out and listed.

## Use it

Get the file: https://binchang2026.github.io/agent/find-waste.js

```json
{"mcpServers":{"find-waste":{"command":"node","args":["/path/to/find-waste.js"]}}}
```

Or one call: `node find-waste.js --example find_waste | node find-waste.js --call find_waste -`

Inputs and outputs: https://binchang2026.github.io/agent/tools.json

## How it was checked

A Python version written first was compared with a minute-by-minute clock on 3,000 random logs, then this file with the Python version on 1,500 more. No differences. The first real log was our own: 47 work shifts, 22.6% of the time nobody was working.

Version 1.1.0 fixes two mistakes: steps running side by side were each counted in full, and every second call of one tool was called rework. One real agent run of 97 calls went from 67.9% done again to 1.3%.

An estimate shows where to look. It is not a promise. Run the same log again after the change.

[Bin Chang](https://opsprooflab.github.io/author.html), industrial engineer. More data and tools: https://binchang2026.github.io/agent-tools.json
