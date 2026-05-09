#!/usr/bin/env python3
"""Small argv-safe wrapper for the Obsidian CLI."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import shlex
import subprocess
import sys
from pathlib import Path


PARAM_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
KNOWN_OBSIDIAN_PATHS = (
    Path("/usr/local/bin/obsidian"),
    Path("/opt/homebrew/bin/obsidian"),
    Path.home() / ".local/bin/obsidian",
    Path("/Applications/Obsidian.app/Contents/MacOS/obsidian-cli"),
)


def resolve_obsidian_binary() -> str:
    candidates: list[Path] = []
    candidates.extend(KNOWN_OBSIDIAN_PATHS)

    discovered = shutil.which("obsidian")
    if discovered:
        candidates.append(Path(discovered))

    seen: set[str] = set()
    for candidate in candidates:
        candidate_key = str(candidate)
        if candidate_key in seen:
            continue
        seen.add(candidate_key)

        try:
            resolved = candidate.resolve(strict=True)
        except OSError:
            continue

        if resolved.is_file() and os.access(resolved, os.X_OK):
            return candidate_key

    raise FileNotFoundError("obsidian CLI binary was not found")


def split_assignment(raw: str, label: str) -> tuple[str, str]:
    if "=" not in raw:
        raise ValueError(f"{label} must be in key=value form: {raw!r}")
    key, value = raw.split("=", 1)
    if not key or not PARAM_RE.match(key):
        raise ValueError(f"{label} has an invalid parameter name: {key!r}")
    if key == "vault":
        raise ValueError("Use --vault instead of passing vault= as a parameter")
    return key, value


def encode_control(value: str, should_escape: bool) -> str:
    if not should_escape:
        return value
    normalized = value.replace("\r\n", "\n").replace("\r", "\n")
    return normalized.replace("\n", r"\n").replace("\t", r"\t")


def read_param_file(raw: str, encoding: str, should_escape: bool) -> str:
    key, file_name = split_assignment(raw, "--param-file")
    value = Path(file_name).read_text(encoding=encoding)
    return f"{key}={encode_control(value, should_escape)}"


def build_obsidian_argv(args: argparse.Namespace, command_parts: list[str]) -> list[str]:
    if not command_parts:
        raise ValueError("Missing Obsidian command, for example: version")

    command = command_parts[0]
    if command.startswith("-"):
        raise ValueError(f"Expected an Obsidian command, got option-like token: {command}")

    for token in command_parts:
        if token.startswith("vault="):
            raise ValueError("Use --vault so the wrapper can place vault= before the command")

    obsidian_args: list[str] = [resolve_obsidian_binary()]

    if args.vault:
        obsidian_args.append(f"vault={args.vault}")

    obsidian_args.extend(command_parts)

    should_escape = not args.no_escape_control
    for raw in args.param:
        key, value = split_assignment(raw, "--param")
        obsidian_args.append(f"{key}={encode_control(value, should_escape)}")

    for raw in args.param_file:
        obsidian_args.append(read_param_file(raw, args.encoding, should_escape))

    for flag in args.flag:
        if not flag or flag.startswith("-") or "=" in flag:
            raise ValueError(f"--flag expects a bare Obsidian flag name, got: {flag!r}")
        obsidian_args.append(flag)

    return obsidian_args


def parse_args(argv: list[str]) -> tuple[argparse.Namespace, list[str]]:
    parser = argparse.ArgumentParser(
        usage="%(prog)s [wrapper options] <obsidian-command> [obsidian args...]",
        description="Run Obsidian CLI commands with safer parameter handling.",
        epilog=(
            "Wrapper options may appear before or after the Obsidian command. "
            "Unknown tokens are passed to Obsidian."
        ),
    )
    parser.add_argument("--vault", help="Vault name or ID. Inserted before the command.")
    parser.add_argument("--param", action="append", default=[], metavar="KEY=VALUE", help="Add an Obsidian parameter.")
    parser.add_argument(
        "--param-file",
        action="append",
        default=[],
        metavar="KEY=PATH",
        help="Read an Obsidian parameter value from a UTF-8 text file.",
    )
    parser.add_argument("--flag", action="append", default=[], metavar="NAME", help="Add a bare Obsidian flag.")
    parser.add_argument("--encoding", default="utf-8", help="Encoding for --param-file values.")
    parser.add_argument(
        "--no-escape-control",
        action="store_true",
        help="Pass literal newlines and tabs instead of encoding them as \\n and \\t.",
    )
    parser.add_argument("--timeout", type=float, default=60.0, help="Subprocess timeout in seconds.")
    parser.add_argument("--dry-run", action="store_true", help="Print the argv that would be executed.")
    args, command_parts = parser.parse_known_args(argv)
    return args, command_parts


def main(argv: list[str] | None = None) -> int:
    args, command_parts = parse_args(sys.argv[1:] if argv is None else argv)

    try:
        obsidian_args = build_obsidian_argv(args, command_parts)
    except (OSError, ValueError) as exc:
        print(f"obsidian_cli.py: {exc}", file=sys.stderr)
        return 2

    if args.dry_run:
        print(
            json.dumps(
                {
                    "argv": obsidian_args,
                    "shell_hint": shlex.join(obsidian_args),
                },
                indent=2,
            )
        )
        return 0

    try:
        completed = subprocess.run(
            obsidian_args,
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=args.timeout,
        )
    except FileNotFoundError:
        print("obsidian_cli.py: obsidian CLI binary was not found", file=sys.stderr)
        return 127
    except subprocess.TimeoutExpired as exc:
        print(f"obsidian_cli.py: command timed out after {exc.timeout} seconds", file=sys.stderr)
        return 124

    if completed.stdout:
        print(completed.stdout, end="")
    if completed.stderr:
        print(completed.stderr, end="", file=sys.stderr)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
