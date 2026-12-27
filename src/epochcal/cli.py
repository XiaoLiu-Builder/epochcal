"""Command-line interface for epochcal."""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from . import convert


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="epochcal",
        description="Convert between epoch timestamps and readable datetimes, offline.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_now = sub.add_parser("now", help="show the current time")
    p_now.add_argument("--utc", action="store_true", help="render in UTC")
    p_now.add_argument("--ms", action="store_true", help="emit milliseconds")

    p_from = sub.add_parser("from-epoch", help="convert an epoch value to a datetime")
    p_from.add_argument("value", help="epoch seconds / ms / us / ns")
    p_from.add_argument("--utc", action="store_true", help="render in UTC")
    p_from.add_argument(
        "--relative", action="store_true", help="append a human-relative phrase"
    )

    p_to = sub.add_parser("to-epoch", help="convert a datetime to epoch seconds")
    p_to.add_argument("datetime", help="ISO-8601 or 'YYYY-MM-DD HH:MM:SS'")
    p_to.add_argument("--ms", action="store_true", help="emit milliseconds")

    p_ext = sub.add_parser("extract", help="extract epoch-like numbers from text")
    p_ext.add_argument("text", nargs="?", help="text to scan (or use --file)")
    p_ext.add_argument("--file", help="read text from a file")
    p_ext.add_argument("--utc", action="store_true", help="render in UTC")
    p_ext.add_argument(
        "--relative", action="store_true", help="append a human-relative phrase"
    )

    return parser


def _read_text(args: argparse.Namespace) -> str:
    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            return fh.read()
    return args.text or sys.stdin.read()


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "now":
            epoch = float(convert.now_epoch(ms=args.ms))
            if args.ms:
                epoch = epoch / 1000.0
            print(convert.format_epoch(epoch, utc=args.utc))
            print("epoch:", convert.now_epoch(ms=args.ms))
            return 0

        if args.command == "from-epoch":
            epoch = convert.epoch_to_seconds(args.value)
            print(convert.format_epoch(epoch, utc=args.utc))
            if args.relative:
                print("relative:", convert.humanize_delta(epoch))
            return 0

        if args.command == "to-epoch":
            epoch = convert.parse_datetime(args.datetime)
            if args.ms:
                print(str(int(round(epoch * 1000))))
            else:
                print(str(int(round(epoch))))
            return 0

        if args.command == "extract":
            text = _read_text(args)
            for token in convert.extract_timestamps(text):
                epoch = convert.epoch_to_seconds(token)
                line = f"{token} -> {convert.format_epoch(epoch, utc=args.utc)}"
                if args.relative:
                    line += f" ({convert.humanize_delta(epoch)})"
                print(line)
            return 0

    except (ValueError, OSError) as exc:
        print(f"epochcal: {exc}", file=sys.stderr)
        return 1

    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
