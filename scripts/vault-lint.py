#!/usr/bin/env python3
"""Obsidian Vault Linter v2:
- Auto-discovers all topic folders + Playbooks/
- Validates WikiLinks (0 broken, 0 ambiguous) & 0 orphan notes
- Validates frontmatter schema (topic, type, status, updated, aliases, tags)
- Validates 5-part How-To completeness & bilingual (Thai) aliases
- Detects drift in START-HERE.md and .agents/memory/project.md
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
SYSTEM_DIRS = {".git", ".obsidian", ".agents", "scripts", "_Bases", "_Inbox", "_Templates", "Playbooks"}
ALLOWED_TOPIC_SUBDIRS = {"How-To", "Concepts", "Practice", "Assets"}
ALLOWED_TYPES = {"hub", "how-to", "concept", "reference", "practice", "playbook", "inbox"}
ALLOWED_STATUSES = {"draft", "published", "needs-review", "outdated"}
REQUIRED_FIELDS = ("title", "topic", "type", "status", "updated", "aliases", "tags")

WIKILINK_RE = re.compile(r"!?\[\[([^\]]+)\]\]")
FENCE_RE = re.compile(r"^\s*```")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
THAI_RE = re.compile(r"[\u0E00-\u0E7F]")


def discover_topics(root: Path) -> list[str]:
    topics: list[str] = []
    for child in sorted(root.iterdir()):
        if not child.is_dir():
            continue
        if child.name.startswith(".") or child.name in SYSTEM_DIRS:
            continue
        topics.append(child.name)
    return topics


def iter_markdown_files(root: Path, include_inbox: bool = False) -> list[Path]:
    skip = {".git", ".obsidian", ".agents", "scripts", "_Bases", "_Templates"}
    if not include_inbox:
        skip.add("_Inbox")
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part in skip for part in rel.parts):
            continue
        files.append(path)
    return files


def iter_all_vault_files(root: Path) -> list[Path]:
    skip = {".git", ".obsidian", ".agents", "scripts", "_Templates"}
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in skip for part in rel.parts):
            continue
        files.append(path)
    return files


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    raw = text[4:end]
    body = text[end + 4 :]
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
            data[key] = (
                [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()]
                if inner
                else []
            )
        else:
            data[key] = val.strip('"').strip("'")
    return data, body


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


def check_links_and_orphans(
    md_files: list[Path], root: Path
) -> tuple[list[str], list[str]]:
    rel_no_ext, by_stem, rel_exact = build_link_index(root)
    errors: list[str] = []
    inlinks: dict[str, set[str]] = defaultdict(set)

    for path in md_files:
        rel = path.relative_to(root)
        cleaned = strip_code(path.read_text(encoding="utf-8"))

        for match in WIKILINK_RE.finditer(cleaned):
            raw_target = match.group(1)
            target = raw_target.split("\\|")[0].split("|")[0].split("#")[0].strip()
            if not target:
                continue
            target_norm = target[:-3] if target.endswith(".md") else target

            if "/" in target_norm:
                exists = (target_norm in rel_no_ext) or (target in rel_exact)
                if not exists:
                    errors.append(f"BROKEN LINK in {rel.as_posix()}: [[{raw_target}]]")
                else:
                    stem = Path(target_norm).name
                    inlinks[stem].add(rel.as_posix())
            else:
                matches = by_stem.get(target_norm) or by_stem.get(target) or []
                if not matches:
                    errors.append(f"BROKEN LINK in {rel.as_posix()}: [[{raw_target}]]")
                elif len(matches) > 1:
                    paths_str = ", ".join(m.as_posix() for m in matches)
                    errors.append(
                        f"AMBIGUOUS LINK in {rel.as_posix()}: [[{raw_target}]] matches [{paths_str}]"
                    )
                else:
                    inlinks[matches[0].stem].add(rel.as_posix())

    orphans: list[str] = []
    for path in md_files:
        rel = path.relative_to(root)
        if rel.as_posix() == "START-HERE.md":
            continue
        if len(inlinks[path.stem]) == 0:
            orphans.append(f"ORPHAN NOTE (0 incoming links): {rel.as_posix()}")

    return errors, orphans


def check_howto_quality(rel_str: str, fm: dict[str, object], body: str) -> list[str]:
    issues: list[str] = []
    # 1. Summary / When to use
    if not any(k in body for k in ("[!summary]", "ใช้เมื่อ", "คืออะไร")):
        issues.append(f"HOW-TO missing 'ใช้เมื่อไร / คืออะไร': {rel_str}")
    # 2. Verification
    if "ตรวจ" not in body:
        issues.append(f"HOW-TO missing 'ตรวจว่าสำเร็จ': {rel_str}")
    # 3. Caution / Troubleshooting
    if not any(k in body for k in ("ระวัง", "ถ้าไม่ได้", "[!warning]", "ปัญหา", "แก้")):
        issues.append(f"HOW-TO missing 'ข้อควรระวัง / ถ้าไม่ได้': {rel_str}")
    # 4. Deeper links
    if not any(k in body for k in ("ลึกกว่านี้", "เกี่ยวข้อง", "[[")):
        issues.append(f"HOW-TO missing 'ลึกกว่านี้' links: {rel_str}")
    # 5. Bilingual (Thai) aliases or title
    aliases = fm.get("aliases") if isinstance(fm.get("aliases"), list) else []
    aliases_text = " ".join(str(a) for a in aliases)
    if not THAI_RE.search(aliases_text):
        issues.append(f"HOW-TO missing Thai alias for Omnisearch: {rel_str}")
    return issues


def check_topics_and_playbooks(
    root: Path, topics: list[str], strict_howto_topics: set[str]
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    def validate_frontmatter(md: Path) -> tuple[dict[str, object] | None, str]:
        rel = md.relative_to(root).as_posix()
        fm, body = parse_frontmatter(md.read_text(encoding="utf-8"))
        if fm is None:
            errors.append(f"MISSING FRONTMATTER: {rel}")
            return None, body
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
        return fm, body

    for topic in topics:
        topic_dir = root / topic
        for child in sorted(topic_dir.iterdir()):
            if child.name.startswith("."):
                continue
            if child.is_dir() and child.name not in ALLOWED_TOPIC_SUBDIRS:
                errors.append(
                    f"NON-STANDARD SUBDIR in {topic}/: {child.name}/ "
                    f"(allowed: {', '.join(sorted(ALLOWED_TOPIC_SUBDIRS))})"
                )
        if not (topic_dir / f"{topic}-Home.md").is_file():
            errors.append(f"MISSING HUB FILE: {topic}/{topic}-Home.md")
        if (topic_dir / "README.md").exists():
            errors.append(f"LEGACY README.md in {topic}/ (use {topic}-Home.md)")

        for md in sorted(topic_dir.rglob("*.md")):
            fm, body = validate_frontmatter(md)
            if fm and fm.get("type") == "how-to":
                rel = md.relative_to(root).as_posix()
                ht_issues = check_howto_quality(rel, fm, body)
                if topic in strict_howto_topics:
                    errors.extend(ht_issues)
                else:
                    warnings.extend(ht_issues)

    pb_dir = root / "Playbooks"
    if pb_dir.is_dir():
        for md in sorted(pb_dir.rglob("*.md")):
            fm, _ = validate_frontmatter(md)
            if fm and fm.get("type") != "playbook":
                errors.append(f"Playbook must have type: playbook in {md.relative_to(root).as_posix()}")

    return errors, warnings


def check_drift(root: Path, topics: list[str]) -> list[str]:
    errors: list[str] = []
    start_here = (root / "START-HERE.md").read_text(encoding="utf-8") if (root / "START-HERE.md").exists() else ""
    project_md_path = root / ".agents" / "memory" / "project.md"
    project_md = project_md_path.read_text(encoding="utf-8") if project_md_path.exists() else ""

    for topic in topics:
        hub = f"{topic}-Home"
        if f"[[{hub}]]" not in start_here and f"[[{hub}|" not in start_here:
            errors.append(f"DRIFT in START-HERE.md: missing link to [[{hub}]]")
        if project_md and f"{topic}/{topic}-Home.md" not in project_md:
            errors.append(f"DRIFT in .agents/memory/project.md: missing {topic}/{topic}-Home.md")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint Obsidian Knowledge Base vault (v2).")
    parser.add_argument(
        "--strict-howto-topics",
        nargs="*",
        default=["Git", "SSH", "Linux", "Excel", "PowerBI"],
        help="Topics where 5-part How-To completeness & Thai aliases are enforced as errors.",
    )
    args = parser.parse_args()
    strict_howto = set(args.strict_howto_topics)

    topics = discover_topics(VAULT_ROOT)
    md_files = iter_markdown_files(VAULT_ROOT)

    link_errors, orphan_errors = check_links_and_orphans(md_files, VAULT_ROOT)
    topic_errors, howto_warnings = check_topics_and_playbooks(VAULT_ROOT, topics, strict_howto)
    drift_errors = check_drift(VAULT_ROOT, topics)

    all_errors = topic_errors + link_errors + orphan_errors + drift_errors

    print(f"Scanned {len(md_files)} markdown files across {len(topics)} topics (+ Playbooks).")
    print(f"Strict How-To quality topics: {', '.join(sorted(strict_howto))}")

    if howto_warnings:
        print(f"\nHow-To quality warnings on remaining topics ({len(howto_warnings)}):")
        for w in howto_warnings:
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
