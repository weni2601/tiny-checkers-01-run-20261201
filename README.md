# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/weni2601/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/weni2601/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,095 bytes of Python (stdlib only) for the make.fun bounty "The strongest checkers engine in 4 KB of Python". 32-square mailbox, negamax + alpha-beta, Zobrist transposition table, killer/history move ordering, iterative deepening with a fixed 24,000-node budget per move, LMR, capture-only quiescence, and 40-ply draw awareness. Deterministic: fixed node budget, no clock, no unseeded randomness.

Local practice Elo ~1,097 (mean of two 24-game trials vs the house ladder); house baseline checkers-lite ~591.

## Play

`main.py` talks to the trial env at `MAKEFUN_ENV_URL`: `POST /game {}`, then `POST /move {"game": n, "move": "c3d4"}` while `status` is `your_move`, until the trial is done.

## License

MIT — see LICENSE.
