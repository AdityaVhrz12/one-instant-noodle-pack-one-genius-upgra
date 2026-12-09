"""Entrypoint for the make.fun bounty: One Instant Noodle Pack, One Genius Upgrade."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

MAX_CHARS = 180
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "Whisk a raw egg yolk into the seasoning powder, then slowly temper it with "
    "steaming starchy noodle water for velvety, golden, savory ramen-shop "
    "broth that coats every wavy strand."
)


def validate_entry(text: str) -> str:
    """Validate that the entry text satisfies the competition gate rules."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Entry text must be a non-empty, non-whitespace string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single plain-text line.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Entry text must not contain control characters.")
    if text != text.strip():
        raise ValueError("Entry text must not have leading or trailing whitespace.")
    if "\u2014" in text:
        raise ValueError("Entry text must not contain em dashes.")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("Entry text must be a single sentence ending with a period.")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"Entry text exceeds {MAX_CHARS} characters (got {len(text)})."
        )
    text.encode("utf-8")
    return text


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    """Write the validated entry text as UTF-8 with world-readable permissions."""
    os.umask(0o022)
    validated = validate_entry(ENTRY_TEXT)
    encoded = validated.encode("utf-8")

    parent = output_path.parent
    if not parent.exists():
        parent.mkdir(parents=True, exist_ok=True)
        os.chmod(parent, 0o755)

    output_path.write_bytes(encoded)
    os.chmod(output_path, 0o644)

    written = output_path.read_bytes()
    if written != encoded:
        raise IOError("Written entry bytes did not match expected payload.")
    return output_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Write a validated single-sentence instant-noodle upgrade "
            "to /output/entry.txt."
        )
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Destination file path (default: /output/entry.txt).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the entry text and print diagnostics without writing.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.check:
        validated = validate_entry(ENTRY_TEXT)
        print(
            f"OK: {len(validated)} chars, {len(validated.encode('utf-8'))} UTF-8 bytes"
        )
        return 0
    write_entry(args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
