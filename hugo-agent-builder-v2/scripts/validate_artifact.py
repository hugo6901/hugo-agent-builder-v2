#!/usr/bin/env python3
"""Validate portable skills and Claude/Codex custom-agent definitions."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python < 3.11
    tomllib = None


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REFERENCE_RE = re.compile(r"(?<![\w/])(references/[A-Za-z0-9_.\-/]+\.md)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening YAML frontmatter delimiter")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration as exc:
        raise ValueError("missing closing YAML frontmatter delimiter") from exc

    data: dict[str, str] = {}
    current: str | None = None
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*)$", line)
        if match:
            current = match.group(1)
            value = match.group(2).strip()
            data[current] = "" if value in {">", "|"} else value.strip("\"'")
        elif current and line.startswith((" ", "\t")):
            data[current] = (data[current] + " " + line.strip()).strip()
        elif line.strip() and not line.lstrip().startswith("#"):
            raise ValueError(f"unsupported frontmatter line: {line}")
    return data, "\n".join(lines[end + 1 :])


def require_name_and_description(data: dict[str, str]) -> list[str]:
    errors: list[str] = []
    name = data.get("name", "")
    description = data.get("description", "")
    if not name:
        errors.append("missing name")
    elif not NAME_RE.fullmatch(name):
        errors.append("name must use lowercase letters, digits, and hyphens")
    if not description:
        errors.append("missing description")
    return errors


def validate_skill(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    data, _ = parse_frontmatter(text)
    errors = require_name_and_description(data)
    extra = sorted(set(data) - {"name", "description"})
    if extra:
        errors.append(f"non-portable frontmatter fields: {', '.join(extra)}")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")
    root = path.parent
    for rel in sorted(set(REFERENCE_RE.findall(text))):
        if not (root / rel).is_file():
            errors.append(f"missing reference: {rel}")
    return errors


def validate_claude_agent(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    data, body = parse_frontmatter(text)
    errors = require_name_and_description(data)
    if not body.strip():
        errors.append("empty agent instructions")
    if "tools" in data and not data["tools"].strip():
        errors.append("tools field is empty")
    return errors


def validate_codex_agent(path: Path) -> list[str]:
    if tomllib is None:
        return ["Python 3.11+ is required for TOML validation"]
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    errors: list[str] = []
    for field in ("name", "description", "developer_instructions"):
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"missing or empty {field}")
    name = data.get("name", "")
    if isinstance(name, str) and name and not NAME_RE.fullmatch(name):
        errors.append("name must use lowercase letters, digits, and hyphens")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True, choices=("skill", "claude-agent", "codex-agent"))
    parser.add_argument("path", type=Path)
    args = parser.parse_args()

    if not args.path.is_file():
        print(f"INVALID: file not found: {args.path}")
        return 1
    try:
        validators = {
            "skill": validate_skill,
            "claude-agent": validate_claude_agent,
            "codex-agent": validate_codex_agent,
        }
        errors = validators[args.kind](args.path)
    except (OSError, ValueError) as exc:
        errors = [str(exc)]

    if errors:
        for error in errors:
            print(f"INVALID: {error}")
        return 1
    print(f"VALID: {args.kind}: {args.path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

