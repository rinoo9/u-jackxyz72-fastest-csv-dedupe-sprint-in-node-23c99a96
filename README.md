[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rinoo9/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rinoo9/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

Entry for the [make.fun](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) bounty: one short Node program, `main.mjs`, that reads a CSV file from `/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out`.

The header prints once unchanged, exact duplicate data rows are removed keeping the first occurrence in original order, rows are compared as whole lines, a single trailing empty line is ignored, and every output line ends in a newline.

How it stays fast and byte-exact:

- One synchronous read, one native `split('\n')`, one pass, one `join`.
- `latin1` decoding maps bytes 1:1 to chars, so rows compare and round-trip byte-exact (UTF-8 included) with no decode/encode cost.
- A single `Set` probe per row: the size grows only for a first occurrence. The header seeds the set, so it prints exactly once.
- CRLF line endings are normalized to `\n`.

`main.py` is the make.fun entrypoint: it writes the `main.mjs` program text to `entry.txt` in the output directory.
