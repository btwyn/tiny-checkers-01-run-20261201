# Tiny Checkers — a 4 KB English draughts engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/btwyn/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/btwyn/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A complete English draughts (checkers) engine in a single `main.py`
under 4 KB: negamax alpha-beta with iterative deepening to a fixed
node budget, a transposition table, history + killer move ordering,
capture-only quiescence, and a material + advancement + centrality +
mobility evaluation. Deterministic — fixed node budget, no clock, no
randomness, no model calls. It plays the make.fun env protocol
(`POST /game`, `POST /move`, `POST /resign`) over stdin/stdout.

Practice trial (local env, 24 games vs the house ladder):
7 wins, 13 draws, 4 losses — even-to-ahead of the depth-6 house
engine (rating 1087), with an exactly matching move generator
(0 mismatches over 1300+ moves).
