#!/usr/bin/env python3
"""Build the local ZIP accepted by WorkBuddy/CodeBuddy Skill upload flows."""

from __future__ import annotations

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = ROOT / "skills" / "suno-fanqie-music"
OUTPUT = ROOT / "dist" / "suno-fanqie-music-workbuddy.zip"
ARCHIVE_ROOT = Path("suno-fanqie-music")
FIXED_TIMESTAMP = (2026, 7, 19, 0, 0, 0)


def build() -> None:
    required = [SKILL_ROOT / "SKILL.md", SKILL_ROOT / "manifest.yaml"]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        raise SystemExit("Missing required WorkBuddy package files: " + ", ".join(missing))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(SKILL_ROOT.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            relative = ARCHIVE_ROOT / path.relative_to(SKILL_ROOT)
            info = ZipInfo(str(relative).replace("\\", "/"), FIXED_TIMESTAMP)
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())

    with ZipFile(OUTPUT) as archive:
        names = set(archive.namelist())
        for required_name in (
            "suno-fanqie-music/SKILL.md",
            "suno-fanqie-music/manifest.yaml",
            "suno-fanqie-music/references/platform-and-audience.md",
        ):
            if required_name not in names:
                raise SystemExit(f"Built ZIP is missing {required_name}")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
