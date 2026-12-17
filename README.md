# Futoshiki Blitz solver

Fast batch Futoshiki solver in Python. Reads a batch from the input directory and writes solved grids to the output directory; also accepts stdin/stdout for local checks.

Method: bitmask domains per cell, queue-driven propagation (singleton elimination in rows/columns plus inequality bound trimming through empty cells), and MRV branching.
