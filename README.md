[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/isaj17/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/isaj17/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

# tiny-checkers-01

An 8x8 English draughts engine in under 4 KB of Python 3.13 (standard library only).

`main.py` plays through the make.fun env (`MAKEFUN_ENV_URL`), or, given a
position string on the command line, prints its best move.

Negamax alpha-beta with a transposition table, capture quiescence and a fixed
node budget. Deterministic: no clock, no unseeded randomness.
