[![make.fun bounty](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/competitions/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/israeladewumi/futoshiki-makefun/rank.svg)](https://make.fun/competitions/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/israeladewumi/futoshiki-makefun/reward.svg)](https://make.fun/competitions/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Bounty: https://make.fun/competitions/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989

# Futoshiki Blitz solver

Fast batch Futoshiki solver in Python. Reads a batch from the input directory and writes solved grids to the output directory; also accepts stdin/stdout for local checks.

Method: bitmask domains per cell, queue-driven propagation (singleton elimination in rows/columns, inequality bound trimming through empty cells, and hidden-single sweeps on touched rows/columns), and first-found MRV branching.
