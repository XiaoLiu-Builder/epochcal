<div align="center">

# epochcal

**Convert between epoch timestamps and readable datetimes from the command line — zero hard dependencies, fully offline.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## Why

Debugging logs, API responses and database rows are full of epoch numbers, and you keep flipping between them and a readable date. Web converters need a network tab and often paste data you would rather keep local. `epochcal` does the whole round trip in the terminal: seconds / milliseconds / microseconds / nanoseconds are detected automatically, UTC and local time are supported, and timestamps can be extracted straight from free text.

- **Zero hard dependencies** — Python standard library only.
- **Offline & private** — everything runs on your machine.
- **Unit-aware** — 10/13/16/19-digit epoch values are detected automatically.
- **Pipe-friendly** — read text from an argument, a file or stdin.

## Demo

```text
$ epochcal now --ms
2026-12-27 11:05:22 +0800
epoch: 1798340722204

$ epochcal from-epoch 1700000000 --relative
2023-11-15 06:13:20 +0800
relative: 1138 days ago

$ epochcal to-epoch "2024-01-01 00:00:00"
1704038400

$ epochcal extract "log 1700000000 then 1700000000000"
1700000000 -> 2023-11-15 06:13:20 +0800
1700000000000 -> 2023-11-15 06:13:20 +0800
```

## Quick start

> Requires Python 3.11+.

### From source

```bash
git clone https://github.com/XiaoLiu-Builder/epochcal.git
cd epochcal
pip install -e .
```

### Run without installing

```bash
set PYTHONPATH=src
python -m epochcal now
```

## Commands

| Command | What it does |
|---|---|
| `epochcal now [--utc] [--ms]` | Show the current readable time and epoch value. |
| `epochcal from-epoch <value> [--utc] [--relative]` | Convert an epoch value (any unit) to a readable datetime. |
| `epochcal to-epoch <datetime> [--ms]` | Convert an ISO-8601 or `YYYY-MM-DD HH:MM:SS` string to epoch seconds / milliseconds. |
| `epochcal extract [text] [--file F] [--utc] [--relative]` | Extract epoch-like numbers from text and convert each one. |

### Unit detection

A numeric token is treated as: seconds if up to 10 digits, milliseconds if up to 13, microseconds if up to 16, nanoseconds otherwise.

## Read the code

```text
src/epochcal/
├── convert.py   # unit detection, epoch <-> datetime, extraction, relative phrasing
├── cli.py       # command line and output formatting
└── __main__.py  # module entry point
```

## Roadmap

- [ ] Timezone selection (named IANA zones)
- [ ] Batch conversion from CSV / log files
- [ ] Human-readable duration between two epochs
- [ ] Calendar-week and ISO date output
- [ ] Optional colored terminal output

## Contributing

Issues and PRs welcome. Keep the standard-library-first principle: a new hard dependency needs a clear reason. Start in `convert.py` to see where the time math flows.

## License

[MIT](./LICENSE)
