# Tiny Checkers — negamax engine in one file

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kreutzx/tiny-checkers/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

`main.py` is the whole engine (under the 4,096-byte cap, stdlib only): full
English-draughts move generation (compulsory chained captures, crowning
ends the move), a negamax alpha-beta search with capture extensions past
the horizon, victim-value move ordering and iterative deepening under a
fixed 30,000-node budget — no clock reads, so replays reproduce move for
move. Evaluation is material plus advancement, centre, back-rank bridge
and king-activity terms. It plays the gauntlet through the env at
`MAKEFUN_ENV_URL` until the trial answers `done`.
