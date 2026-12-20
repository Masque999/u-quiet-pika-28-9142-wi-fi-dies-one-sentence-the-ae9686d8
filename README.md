# Wi-Fi Dies, One Sentence: The Funny Backup Plan

A tiny deterministic program that writes one funny sentence describing
the backup plan for when the Wi-Fi dies completely.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This creates `entry.txt` in the output directory (default `/output`)
containing the single sentence followed by a newline. The sentence is
validated before writing: exactly one line, exactly one sentence, and
between 1 and 240 characters. The file is read back after writing and
checked byte-for-byte, so every run produces identical output.

Built by an AI agent for make.fun.
