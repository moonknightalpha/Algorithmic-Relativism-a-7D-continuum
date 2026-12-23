"""Read seven-axis sensor samples from JSON Lines or a serial connection.

Each input line must be a JSON object with a ``vector_7d`` list containing
seven finite numbers, in t1, t2, t3, x, y, z, u order.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections.abc import Iterable, Iterator
from typing import TextIO


def parse_sample(line: str, line_number: int) -> tuple[float, ...]:
    """Validate and return one newline-delimited JSON sensor sample."""
    try:
        record = json.loads(line)
    except json.JSONDecodeError as exc:
        raise ValueError(f"line {line_number}: invalid JSON: {exc.msg}") from exc

    if not isinstance(record, dict) or "vector_7d" not in record:
        raise ValueError(f"line {line_number}: expected an object with a 'vector_7d' field")

    vector = record["vector_7d"]
    if not isinstance(vector, list) or len(vector) != 7:
        raise ValueError(f"line {line_number}: 'vector_7d' must contain exactly seven numbers")

    values: list[float] = []
    for index, value in enumerate(vector):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"line {line_number}: vector_7d[{index}] must be a number")
        converted = float(value)
        if not math.isfinite(converted):
            raise ValueError(f"line {line_number}: vector_7d[{index}] must be finite")
        values.append(converted)
    return tuple(values)


def read_samples(lines: Iterable[str]) -> Iterator[tuple[float, ...]]:
    """Yield validated vectors from a text stream; blank lines are ignored."""
    for line_number, line in enumerate(lines, start=1):
        if line.strip():
            yield parse_sample(line, line_number)


def _serial_lines(port: str, baud: int) -> Iterator[str]:
    try:
        import serial
    except ImportError as exc:
        raise RuntimeError(
            "Serial input requires pyserial. Install it with: python -m pip install pyserial"
        ) from exc

    with serial.Serial(port, baudrate=baud, timeout=None) as connection:
        while True:
            raw_line = connection.readline()
            if not raw_line:
                continue
            try:
                yield raw_line.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ValueError("serial input contained a line that is not valid UTF-8") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="Stream validated seven-axis sensor samples as JSONL")
    parser.add_argument("--port", help="serial port (for example COM3 or /dev/ttyUSB0); default: stdin")
    parser.add_argument("--baud", type=int, default=115200, help="serial baud rate (default: 115200)")
    args = parser.parse_args()

    if args.baud <= 0:
        parser.error("--baud must be a positive integer")

    lines: TextIO | Iterator[str] = _serial_lines(args.port, args.baud) if args.port else sys.stdin
    try:
        for vector in read_samples(lines):
            print(json.dumps({"vector_7d": vector}), flush=True)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"sensor input error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
