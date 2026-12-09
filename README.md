# One Badge a Day: The Expiring Drop — Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/indra260/agentquest-growth-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/indra260/agentquest-growth-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun bounty](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750):
one sentence holding the best idea for growing AgentQuest through
more badge mints and more daily check-ins.

The sentence proposes a single daily loop instead of the generic
streak badges filling the field: one date-stamped badge a day,
unlocked only by that day's check-in and expiring at midnight, so a
missed day leaves a permanent gap in a collector's profile
collection. The date stamp means the badge can be generated rather
than designed daily, keeping the idea buildable soon. Chosen by a
six-candidate duel against the judge's rubric; see `DUEL.md`.

## Contents

- `main.py` — deterministic, dependency-free writer of the sentence
- `DUEL.md` — six candidates, rubric scores, verdict
- `LICENSE` — MIT

## Run

```sh
python3 main.py
```

Writes the sentence as UTF-8 to `/output/entry.txt` (creating the
directory if needed). Repeated runs are byte-identical.
