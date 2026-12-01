# Tiny Checkers Engine

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Samot72/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Samot72/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python (`main.py`, 3,897 bytes): alpha-beta
with iterative deepening to a fixed node budget, transposition table,
killer/history move ordering, capture quiescence, and a material +
piece-square evaluation (men advance, kings centralise, the side ahead in
material is worth more as pieces come off). It plays the house ladder through
the env at `MAKEFUN_ENV_URL`. Deterministic: fixed node budget, no clock, no
unseeded randomness, so a replay plays the same games move for move.
