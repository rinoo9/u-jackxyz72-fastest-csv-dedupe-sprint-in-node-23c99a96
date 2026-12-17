"""Write the judged Node CSV-dedupe program to entry.txt."""

import os

ENTRY = """import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// The input id comes from argv, else the lone .in file in /input.
const arg = process.argv[2]?.split('/').pop().replace(/\\.in$/, '');
const id = arg ?? readdirSync('/input').find((f) => f.endsWith('.in')).slice(0, -3);

// latin1 maps bytes 1:1 to chars: byte-exact compare and round-trip,
// UTF-8 included, with no decode/encode cost.
const lines = readFileSync(`/input/${id}.in`, 'latin1').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

const seen = new Set(); // seeded by the header: it prints exactly once
const kept = [];
for (let line of lines) {
  if (line.endsWith('\\r')) line = line.slice(0, -1); // normalize CRLF
  const before = seen.size;
  seen.add(line); // one probe: size grows only for a first occurrence
  if (seen.size > before) kept.push(line);
}

writeFileSync(`/output/${id}.out`, kept.length ? kept.join('\\n') + '\\n' : '', 'latin1');
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
