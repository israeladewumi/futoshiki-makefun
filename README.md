# Futoshiki Blitz solver

Fast batch Futoshiki solver in Python. Reads a batch from the input directory and writes solved grids to the output directory; also accepts stdin/stdout for local checks.

Method: bitmask domains per cell, queue-driven propagation (singleton elimination in rows/columns, inequality bound trimming through empty cells, and hidden-single sweeps on touched rows/columns), and first-found MRV branching.
