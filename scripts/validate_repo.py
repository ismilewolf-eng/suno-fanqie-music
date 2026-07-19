#!/usr/bin/env python3
"""Validate the public repository without network access or third-party packages."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = ROOT / "skills" / "suno-fanqie-music"
FAILURES: list[str] = []
WARNINGS: list[str] = []
PASSES: list[str] = []


def passed(message: str) -> None:
    PASSES.append(message)


def failed(message: str) -> None:
    FAILURES.append(message)


def warned(message: str) -> None:
    WARNINGS.append(message)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        failed(f"cannot read UTF-8 text file {path.relative_to(ROOT)}: {exc}")
        return ""


def check_required_files() -> None:
    required = [
        ROOT / "README.md",
        ROOT / "LICENSE",
        ROOT / "NOTICE.md",
        ROOT / "CHANGELOG.md",
        ROOT / "RELEASE_CHECKLIST.md",
        ROOT / "QUALITY_REPORT.md",
        ROOT / ".claude-plugin" / "marketplace.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / ".codebuddy-plugin" / "marketplace.json",
        ROOT / "COMPATIBILITY.md",
        ROOT / "assets" / "demo.gif",
        ROOT / "scripts" / "build-showcase.py",
        ROOT / "scripts" / "build_workbuddy_package.py",
        SKILL_ROOT / "SKILL.md",
        SKILL_ROOT / "manifest.yaml",
        SKILL_ROOT / "test-prompts.json",
        SKILL_ROOT / "agents" / "openai.yaml",
        SKILL_ROOT / "references" / "platform-and-audience.md",
        SKILL_ROOT / "references" / "song-workflow.md",
        SKILL_ROOT / "references" / "lyrics-hook-quality.md",
        SKILL_ROOT / "references" / "style-prompts.md",
        SKILL_ROOT / "references" / "production-topic-playbook.md",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        failed("missing required files: " + ", ".join(missing))
    else:
        passed(f"all {len(required)} required files exist")


def check_public_boundary() -> None:
    forbidden_extensions = {".pdf", ".ppt", ".pptx", ".doc", ".docx"}
    forbidden_names = {"project_context.md", "llm-wiki", "tmp"}
    bad_paths: list[str] = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts:
            continue
        lower_parts = {part.lower() for part in relative.parts}
        if path.suffix.lower() in forbidden_extensions:
            bad_paths.append(str(relative))
        elif lower_parts & forbidden_names:
            bad_paths.append(str(relative))
        elif "screenshot" in path.name.lower():
            bad_paths.append(str(relative))
    if bad_paths:
        failed("private/source artifacts found: " + ", ".join(sorted(set(bad_paths))))
    else:
        passed("public export excludes course files, office documents, screenshots, and private project context")


def check_skill() -> None:
    path = SKILL_ROOT / "SKILL.md"
    text = read_text(path)
    match = re.match(r"\A---\s*\n(?P<frontmatter>.+?)\n---", text, re.DOTALL)
    if not match:
        failed("SKILL.md frontmatter is missing or malformed")
        return

    frontmatter = match.group("frontmatter")
    keys = re.findall(r"(?m)^([A-Za-z0-9_-]+):", frontmatter)
    if keys != ["name", "description"]:
        failed(f"SKILL.md frontmatter keys must be name and description; found {keys}")
    elif not re.search(r"(?m)^name:\s*suno-fanqie-music\s*$", frontmatter):
        failed("SKILL.md name is not suno-fanqie-music")
    elif "Do not" not in frontmatter and "不要用于" not in frontmatter:
        failed("SKILL.md description lacks a negative trigger boundary")
    else:
        passed("SKILL.md frontmatter has the supported name/description schema and a negative boundary")

    line_count = len(text.splitlines())
    if line_count > 300:
        failed(f"SKILL.md has {line_count} lines; keep it at or below 300")
    else:
        passed(f"SKILL.md stays focused at {line_count} lines")

    required_markers = [
        "## 请求路由",
        "## 默认三栏成品",
        "## 人味与可唱性质量门",
        "## 安全、版权与外部动作边界",
        "## 失败分支与检查点",
        "## 反例黑名单",
        "dry_run",
        "CHECKPOINT",
    ]
    missing_markers = [marker for marker in required_markers if marker not in text]
    if missing_markers:
        failed("SKILL.md missing workflow markers: " + ", ".join(missing_markers))
    else:
        passed("SKILL.md contains routing, output contract, quality gate, safety, failure modes, and blacklist")

    broken: list[str] = []
    for relative in re.findall(r"`(references/[^`]+\.md)`", text):
        if not (SKILL_ROOT / Path(relative)).is_file():
            broken.append(relative)
    if broken:
        failed("broken SKILL.md references: " + ", ".join(sorted(set(broken))))
    else:
        passed("all SKILL.md reference links resolve")


def check_test_prompts() -> None:
    path = SKILL_ROOT / "test-prompts.json"
    try:
        data = json.loads(read_text(path))
    except json.JSONDecodeError as exc:
        failed(f"test-prompts.json is invalid JSON: {exc}")
        return
    if not isinstance(data, list) or len(data) < 9:
        failed("test-prompts.json must contain at least 9 cases")
        return
    ids: set[str] = set()
    for index, item in enumerate(data, 1):
        if not isinstance(item, dict) or not all(item.get(key) for key in ("id", "scenario", "prompt", "expected")):
            failed(f"test prompt #{index} lacks id, scenario, prompt, or expected")
        item_id = str(item.get("id", ""))
        if item_id in ids:
            failed(f"duplicate test prompt id: {item_id}")
        ids.add(item_id)
    if not any(item.get("id") == "current-rules" for item in data):
        failed("test prompts lack a current-rule verification case")
    if not any(item.get("id") == "artist-translation" for item in data):
        failed("test prompts lack a real-artist safety case")
    if not any(item.get("id") == "diagnose-local" for item in data):
        failed("test prompts lack a local-diagnosis case")
    if not FAILURES:
        passed(f"{len(data)} unique regression prompts cover creation, diagnosis, Style, safety, and current rules")


def check_examples() -> None:
    files = sorted((ROOT / "examples").glob("*.md"))
    if len(files) < 3:
        failed("examples/ must contain at least 3 saved Markdown runs")
        return
    contents: dict[str, str] = {}
    for path in files:
        text = read_text(path)
        contents[path.name] = text
        for marker in ("运行日期", "## 输入", "保存的运行输出"):
            if marker not in text:
                failed(f"{path.relative_to(ROOT)} missing marker: {marker}")
        if "2026-07-19" not in text:
            warned(f"{path.relative_to(ROOT)} has no expected run date")

    contracts = {
        "01-bitter-love-warm-rice.md": ("风格：成熟女声苦情慢歌", "**歌名**", "**Style**", "**歌词**", "[Final Chorus]"),
        "02-grassland-homecoming-production-pack.md": ("风格：男声草原民谣流行", "### Style", "### Exclude", "### Vocal", "### 投稿前检查"),
        "03-lyrics-diagnosis.md": ("### A. 总评", "### B. 高优先级问题", "### C. 三个语义不同的 Hook", "主歌未提供"),
    }
    for name, markers in contracts.items():
        text = contents.get(name, "")
        if not text:
            failed(f"missing contract example: examples/{name}")
            continue
        missing = [marker for marker in markers if marker not in text]
        if missing:
            failed(f"examples/{name} missing output-contract markers: {', '.join(missing)}")
    if not any("example" in message.lower() for message in FAILURES):
        passed(f"{len(files)} saved examples include prompts, outputs, run metadata, and mode-specific contracts")


def check_readme() -> None:
    text = read_text(ROOT / "README.md")
    markers = [
        "npx skills add ismilewolf-eng/suno-fanqie-music",
        "assets/demo.gif",
        "## 效果示例",
        "## 快速开始",
        "## 触发方式",
        "## 安全与版权边界",
        "没有隶属、授权或背书关系",
        "python scripts/validate_repo.py",
    ]
    missing = [marker for marker in markers if marker not in text]
    if missing:
        failed("README missing publication markers: " + ", ".join(missing))
    else:
        passed("README contains value proposition, visible output, one-line install, first prompt, safety, and validation")


def check_json_metadata() -> None:
    for relative in (
        Path(".claude-plugin/marketplace.json"),
        Path(".claude-plugin/plugin.json"),
        Path(".codebuddy-plugin/marketplace.json"),
    ):
        path = ROOT / relative
        try:
            data = json.loads(read_text(path))
        except json.JSONDecodeError as exc:
            failed(f"{relative} is invalid JSON: {exc}")
            continue
        if data.get("name") != "suno-fanqie-music":
            failed(f"{relative} has an unexpected name")
        elif relative.name == "marketplace.json" and not data.get("plugins"):
            failed("marketplace.json has no plugins entry")
        else:
            passed(f"{relative} is valid JSON with the expected name")

        if relative == Path(".codebuddy-plugin/marketplace.json") and data.get("plugins"):
            plugin = data["plugins"][0]
            skill_paths = plugin.get("skills", [])
            missing_paths = [value for value in skill_paths if not (ROOT / value).exists()]
            if plugin.get("strict") is not False:
                failed("CodeBuddy marketplace should use strict=false because its entry is the complete manifest")
            elif not skill_paths or missing_paths:
                failed("CodeBuddy marketplace has missing skill paths: " + ", ".join(missing_paths or ["<none declared>"]))
            else:
                passed("CodeBuddy marketplace points to the existing Skill directory and is self-contained")


def check_markdown_and_links() -> None:
    broken_links: list[str] = []
    unbalanced: list[str] = []
    invisible: list[str] = []
    markdown_files = sorted(
        path for path in ROOT.rglob("*.md") if ".git" not in path.relative_to(ROOT).parts
    )
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for path in markdown_files:
        text = read_text(path)
        fence_count = len(re.findall(r"(?m)^\s*`{3,}", text))
        if fence_count % 2:
            unbalanced.append(str(path.relative_to(ROOT)))
        if re.search(r"[\u200b-\u200f\u202a-\u202e\u2060\ufeff]", text):
            invisible.append(str(path.relative_to(ROOT)))
        for raw_target in link_pattern.findall(text):
            target = raw_target.strip().strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part = target.split("#", 1)[0]
            if file_part and not (path.parent / file_part).resolve().exists():
                broken_links.append(f"{path.relative_to(ROOT)} -> {target}")
    if unbalanced:
        failed("unbalanced Markdown fences: " + ", ".join(unbalanced))
    else:
        passed(f"all {len(markdown_files)} Markdown files have balanced fences")
    if invisible:
        failed("invisible Unicode controls found: " + ", ".join(invisible))
    else:
        passed("no invisible Unicode control characters found")
    if broken_links:
        failed("broken relative Markdown links: " + ", ".join(broken_links))
    else:
        passed("all relative Markdown links resolve")


def check_secrets_and_placeholders() -> None:
    text_extensions = {".md", ".json", ".yaml", ".yml", ".py", ".ps1", ".txt", ""}
    combined: list[tuple[Path, str]] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if path.is_file() and path.suffix.lower() in text_extensions and path.name != "demo.gif":
            combined.append((path, read_text(path)))
    patterns = {
        "OpenAI-style API key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
        "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"),
        "private key": re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC|DSA) PRIVATE KEY-----"),
        "private absolute home path": re.compile(r"(?:[A-Za-z]:\\Users\\[^\\\s]+|/Users/[^/\s]+|/home/[^/\s]+)"),
        "unfinished placeholder": re.compile(r"\b(?:TODO|TBD|YOUR_GITHUB_USERNAME)\b"),
    }
    hits: list[str] = []
    for path, text in combined:
        for label, pattern in patterns.items():
            if pattern.search(text):
                hits.append(f"{path.relative_to(ROOT)} ({label})")
    if hits:
        failed("secret/private-path/placeholder scan found: " + ", ".join(hits))
    else:
        passed("no obvious secrets, private home paths, or unfinished placeholders found")


def main() -> int:
    checks = [
        check_required_files,
        check_public_boundary,
        check_skill,
        check_test_prompts,
        check_examples,
        check_readme,
        check_json_metadata,
        check_markdown_and_links,
        check_secrets_and_placeholders,
    ]
    for check in checks:
        check()

    for message in PASSES:
        print(f"[PASS] {message}")
    for message in WARNINGS:
        print(f"[WARN] {message}")
    for message in FAILURES:
        print(f"[FAIL] {message}")
    print(f"\nSummary: {len(PASSES)} pass, {len(WARNINGS)} warn, {len(FAILURES)} fail")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
