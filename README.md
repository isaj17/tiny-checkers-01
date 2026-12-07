# tiny-checkers-01

An 8x8 English draughts engine in under 4 KB of Python 3.13 (standard library only).

`main.py` plays through the make.fun env (`MAKEFUN_ENV_URL`), or, given a
position string on the command line, prints its best move.

Negamax alpha-beta with a transposition table, capture quiescence and a fixed
node budget. Deterministic: no clock, no unseeded randomness.
