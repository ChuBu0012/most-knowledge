#!/usr/bin/env python3
"""Obsidian Vault Linter: validates WikiLinks, frontmatter schema, and topic folder structure."""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
IGNORED_DIRS = {".git", ".obsidian", ".agents", "scripts", "_Bases"}
ALLOWED_TOPIC_SUBDIRS = {"How-To", "Concepts", "Practice", "Assets"}
ALLOWED_TYPES = {"hub", "how-to", "concept", "reference", "practice"}
ALLOWED_STATUSES = {"draft", "published", "needs-review", "outdated"}
REQUIRED_FIELDS = ("title", "topic", "type", "status", "updated", "aliases", "tags")

WIKILINK_RE = re.compile(r"!?\[\[([^\]]+)\]\]")
FENCE_RE = re.compile(r"^\s*```")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def iter_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part in IGNORED_DIRS for part in rel.parts):
            continue
        files.append(path)
    return files


def iter_all_vault_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in IGNORED_DIRS and part != "_Bases" for part in rel.parts):
            continue
        files.append(path)
    return files


def parse_frontmatter(text: str) -> dict[str, object] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    raw = text[4:end]
    data: dict[str, object] = {}
    current_key: str | None = None
    current_list: list[str] | None = None

    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if re.match(r"^\s+-\s+", line) and current_key is not None:
            item = re.sub(r"^\s+-\s+", "", line).strip().strip('"').strip("'")
            if current_list is None:
                current_list = []
                data[current_key] = current_list
            current_list.append(item)
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            continue
        key, val = match.group(1), match.group(2).strip()
        current_key = key
        current_list = None
        if val == "":
            data[key] = []
            current_list = data[key]  # type: ignore[assignment]
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            if not inner:
                data[key] = []
            else:
                data[key] = [
                    x.strip().strip('"').strip("'")
                    for x in inner.split(",")
                    if x.strip()
                ]
        else:
            data[key] = val.strip('"').strip("'")
    return data


def strip_code(text: str) -> str:
    out_lines: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out_lines.append(INLINE_CODE_RE.sub("", line))
    return "\n".join(out_lines)


def build_link_index(root: Path) -> tuple[set[str], dict[str, list[Path]], set[str]]:
    rel_no_ext: set[str] = set()
    rel_exact: set[str] = set()
    by_stem: dict[str, list[Path]] = defaultdict(list)

    for f in iter_all_vault_files(root):
        rel = f.relative_to(root)
        rel_str = rel.as_posix()
        rel_exact.add(rel_str)
        if f.suffix == ".md":
            rel_no_ext.add(rel.with_suffix("").as_posix())
            by_stem[f.stem].append(rel)
        else:
            by_stem[f.name].append(rel)
    return rel_no_ext, by_stem, rel_exact


def check_links(
    md_files: list[Path], root: Path, strict_topics: set[str]
) -> tuple[list[str], list[str]]:
    rel_no_ext, by_stem, rel_exact = build_link_index(root)
    errors: list[str] = []
    warnings: list[str] = []

    for path in md_files:
        rel = path.relative_to(root)
        in_strict = (rel.parts[0] in strict_topics) or (rel.as_posix() == "START-HERE.md")
        text = path.read_text(encoding="utf-8")
        cleaned = strip_code(text)

        for match in WIKILINK_RE.finditer(cleaned):
            raw_target = match.group(1)
            # Strip escaped pipe or normal pipe alias
            target = raw_target.split("\\|")[0].split("|")[0]
            # Strip heading/block anchor
            target = target.split("#")[0].strip()
            if not target:
                continue
            target_norm = target[:-3] if target.endswith(".md") else target

            if "/" in target_norm:
                exists = (target_norm in rel_no_ext) or (target in rel_exact)
                if not exists:
                    msg = f"BROKEN LINK in {rel.as_posix()}: [[{raw_target}]]"
                    (errors if in_strict else warnings).append(msg)
            else:
                matches = by_stem.get(target_norm) or by_stem.get(target) or []
                if not matches:
                    msg = f"BROKEN LINK in {rel.as_posix()}: [[{raw_target}]]"
                    (errors if in_strict else warnings).append(msg)
                elif len(matches) > 1:
                    paths_str = ", ".join(m.as_posix() for m in matches)
                    msg = (
                        f"AMBIGUOUS LINK in {rel.as_posix()}: [[{raw_target}]] "
                        f"matches [{paths_str}]"
                    )
                    (errors if in_strict else warnings).append(msg)
    return errors, warnings


def check_strict_topics(root: Path, strict_topics: set[str]) -> list[str]:
    errors: list[str] = []
    for topic in sorted(strict_topics):
        topic_dir = root / topic
        if not topic_dir.is_dir():
            errors.append(f"MISSING TOPIC DIR: {topic}/")
            continue

        # Check allowed subdirectories
        for child in sorted(topic_dir.iterdir()):
            if child.name.startswith("."):
                continue
            if child.is_dir() and child.name not in ALLOWED_TOPIC_SUBDIRS:
                errors.append(
                    f"NON-STANDARD SUBDIR in {topic}/: {child.name}/ "
                    f"(allowed: {', '.join(sorted(ALLOWED_TOPIC_SUBDIRS))})"
                )

        # Check Hub file and no README.md
        home_file = topic_dir / f"{topic}-Home.md"
        if not home_file.is_file():
            errors.append(f"MISSING HUB FILE: {topic}/{topic}-Home.md")
        if (topic_dir / "README.md").exists():
            errors.append(f"LEGACY README.md present in {topic}/ (use {topic}-Home.md)")

        # Check frontmatter for every .md in topic
        for md in sorted(topic_dir.rglob("*.md")):
            rel = md.relative_to(root).as_posix()
            fm = parse_frontmatter(md.read_text(encoding="utf-8"))
            if fm is None:
                errors.append(f"MISSING FRONTMATTER: {rel}")
                continue
            for field in REQUIRED_FIELDS:
                if field not in fm:
                    errors.append(f"MISSING FIELD '{field}' in {rel}")
            if "type" in fm and fm["type"] not in ALLOWED_TYPES:
                errors.append(f"INVALID type '{fm['type']}' in {rel}")
            if "status" in fm and fm["status"] not in ALLOWED_STATUSES:
                errors.append(f"INVALID status '{fm['status']}' in {rel}")
            if "updated" in fm and not DATE_RE.match(str(fm["updated"])):
                errors.append(f"INVALID updated date '{fm['updated']}' in {rel}")
            aliases = fm.get("aliases")
            if not isinstance(aliases, list) or len(aliases) == 0:
                errors.append(f"EMPTY aliases in {rel}")
            tags = fm.get("tags")
            if not isinstance(tags, list) or len(tags) == 0:
                errors.append(f"EMPTY tags in {rel}")
            elif fm.get("type") == "how-to" and "how-to" not in tags:
                errors.append(f"MISSING 'how-to' tag in {rel}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint Obsidian Knowledge Base vault.")
    parser.add_argument(
        "--strict-topics",
        nargs="*",
        default=[],
        help="Topic folder names to validate strictly (structure + frontmatter + links).",
    )
    args = parser.parse_args()
    strict_topics = set(args.strict_topics)

    md_files = iter_markdown_files(VAULT_ROOT)
    link_errors, link_warnings = check_links(md_files, VAULT_ROOT, strict_topics)
    topic_errors = check_strict_topics(VAULT_ROOT, strict_topics)

    all_errors = topic_errors + link_errors

    print(f"Scanned {len(md_files)} markdown files.")
    if strict_topics:
        print(f"Strict topics: {', '.join(sorted(strict_topics))}")

    if link_warnings:
        print(f"\nLegacy warnings ({len(link_warnings)}):")
        for w in link_warnings:
            print(f"  [WARN] {w}")

    if all_errors:
        print(f"\nErrors ({len(all_errors)}):")
        for e in all_errors:
            print(f"  [ERR]  {e}")
        return 1

    print("\nOK: 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
