# Notebook workflow

Create `01_data_profiling.ipynb` after the real source resources and metadata are available. Do not invent a CADORS schema to make a starter notebook appear complete.

The first notebook should cover purpose, provenance, complete-file row counts, columns, missingness, repeated rows, candidate keys, date coverage, status values, candidate relationships and feasibility conclusions.

Use a small initial sample to understand parsing only. Clearly label sample results; samples cannot establish full-table uniqueness or total row counts. Use chunked processing when full files are too large for memory. Preserve parsing failures for investigation rather than silently skipping rows.

Use project-relative paths, document delimiter and encoding choices, and keep a consistent kernel. Restart and run in order before review. Avoid committing large or sensitive row-level outputs. Every notebook must state what remains unverified.
