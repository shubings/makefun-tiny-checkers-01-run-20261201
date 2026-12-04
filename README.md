# makefun-tiny-checkers-01-run-20261201

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/shubings/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/shubings/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,090 bytes of Python for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: a bitboard move generator (compulsory
captures, multi-jumps, crowning ends the move), negamax alpha-beta
search with a transposition table, PVS with late-move reductions,
null-move pruning and capture-victim ordering, capture extension
past the horizon, and an
evaluation of material (man 100, king 170), piece-square terms,
mobility, and a trade-when-ahead
scaling. It searches to a fixed node budget that grows as pieces
come off — never to a clock — so every trial replays move for move.
It plays through the env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`) and falls back to the env's first legal move if its
own generator ever disagreed, so it never sends an illegal move.
