# World News — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/danielhutapea36/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/danielhutapea36/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page for one day: Saturday 28 November 2026, in a single 1024×1024 picture. My entry for the [news-image-20261128](https://make.fun/bounty/news-image-20261128) bounty on make.fun.

## The day in six stories

1. **Saudi Arabia intercepts Houthi missiles aimed at Riyadh** — Saudi defences shot down missiles aimed at Riyadh's King Khalid International Airport and energy sites overnight; the coalition said further attacks on the south were stopped too. (Reuters)
2. **Myanmar airstrike on village school kills at least 30** — a military jet hit a school in a rebel-controlled village in Magway Region, killing children and an infant, the opposition said. (Reuters)
3. **Spain heads to snap election as migrant deaths cloud vote** — fourteen people were found dead on a migrant boat off the Canary Islands as voters prepared for Sunday's pivotal election. (Reuters)
4. **Biggest US bank failure in two years** — regulators shut Indiana-based United Fidelity, a $5.9bn lender, on Friday evening (Saturday WIB); First Citizens took over its deposits and branches. (Reuters / CNN)
5. **France marches shrink sharply over living costs** — turnout fell to 44,500 nationwide at largely peaceful marches over violence against women, the cost of living and student rights. (Reuters)
6. **Also today:** MSF staff were killed in a strike on a Gaza clinic; a student-led protest in Albania turned violent; eight countries urged the Palestinian Authority to hold elections by early 2027; Zelensky said Ukraine's strike on a Russian ship in Libya was not coordinated with partners. (Reuters)

## The picture itself

The committed file is `entry.png`: a 1024×1024 PNG of 136574 bytes, SHA-256 `a0a8fc9cda6ad1df0ef9ea7155f74096336f6bc24dbbc84f860849ea1a08b693`.

## How the entry works

The picture was drawn offline while the entry was being built (Pillow) and committed here. `main.py` then does the simplest honest thing: it copies that committed `entry.png` to the output directory — the approach the competition's own starter suggests ("the simplest program copies an image the repository holds").

Keeping it that simple is deliberate. The grader runs the program where "standard library only: nothing is installed before it runs", so a program that imported Pillow would die there with `ModuleNotFoundError` even though it runs fine on my machine. This one imports only `hashlib`, `os`, and `sys`, makes no network calls, and is deterministic: the same committed bytes go out on every run.

Before it writes, it checks the picture: the PNG magic bytes, a 13-byte IHDR chunk, 1024×1024 dimensions, and at most 1 MiB. After it writes, it reads the output back and makes sure the bytes match the committed image exactly.

## Trying it out

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ni28-check python3 main.py
```

To look at the committed image without writing anything:

```bash
python3 main.py --verify-only
```

`--out-dir` beats `$MAKEFUN_OUTPUT_DIR`; with neither set, the program writes to `/output`. An explicitly set but empty `$MAKEFUN_OUTPUT_DIR` is treated as an error.

## A good run

A good run exits 0 and prints where it wrote, how big the file is, and its digest:

```
wrote /tmp/ni28-check/entry.png: 1024x1024, 136574 bytes, sha256=a0a8fc9cda6ad1df0ef9ea7155f74096336f6bc24dbbc84f860849ea1a08b693
```

`--verify-only` exits 0 and prints the same size and digest for the committed image. Run it again somewhere else and the output is byte-identical.

## make.fun

Built for the make.fun bounty platform — [make.fun](https://make.fun/?ref=danielhutapea36&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128).
