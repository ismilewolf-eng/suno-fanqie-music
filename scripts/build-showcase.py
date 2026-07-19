#!/usr/bin/env python3
"""Render assets/demo.gif from the saved bitter-love and grassland examples.

This is a presentation renderer, not an Agent runtime. All user prompts,
titles, Style text, and chorus previews are parsed from the saved examples so
the GitHub showcase cannot silently drift away from the regression artifacts.
"""

from __future__ import annotations

import re
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:  # pragma: no cover - dependency guidance
    raise SystemExit("Pillow is required only to rebuild the showcase: python -m pip install Pillow") from exc


ROOT = Path(__file__).resolve().parent.parent
BITTER_SOURCE = ROOT / "examples" / "01-bitter-love-warm-rice.md"
GRASSLAND_SOURCE = ROOT / "examples" / "02-grassland-homecoming-production-pack.md"
OUTPUT = ROOT / "assets" / "demo.gif"
WIDTH, HEIGHT = 1200, 675


def capture(pattern: str, text: str, label: str, source: Path) -> str:
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        raise SystemExit(f"Could not extract {label} from {source.relative_to(ROOT)}")
    return match.group(1).strip()


def load_example(source: Path) -> dict[str, str]:
    text = source.read_text(encoding="utf-8")
    prompt = capture(r"## 输入\s*```text\s*(.*?)\s*```", text, "prompt", source)
    title = capture(r"(?:\*\*歌名\*\*|### 歌名)\s*```text\s*(.*?)\s*```", text, "title", source)
    style = capture(r"(?:\*\*Style\*\*|### Style)\s*```text\s*(.*?)\s*```", text, "Style", source)
    lyrics = capture(r"(?:\*\*歌词\*\*|### 歌词)\s*```text\s*(.*?)\s*```", text, "lyrics", source)
    chorus = capture(
        r"\[Chorus\]\s*(.*?)(?=\n\s*\[Verse|\n\s*\[Bridge|\n\s*\[Final Chorus|\Z)",
        lyrics,
        "first chorus",
        source,
    )
    chorus_preview = "\n".join(line for line in chorus.splitlines() if line.strip())
    return {
        "prompt": prompt,
        "title": title,
        "style": style,
        "chorus": "\n".join(chorus_preview.splitlines()[:4]),
    }


def find_font(bold: bool = False) -> Path:
    candidates = [
        Path("C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"),
        Path("C:/Windows/Fonts/simhei.ttf" if bold else "C:/Windows/Fonts/simsun.ttc"),
        Path(
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
            if bold
            else "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
        ),
        Path("/System/Library/Fonts/PingFang.ttc"),
        Path(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
            if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        ),
    ]
    for path in candidates:
        if path.is_file():
            return path
    raise SystemExit("No usable CJK font was found. Update find_font() for this system.")


REGULAR = find_font(False)
BOLD = find_font(True)


def font(size: int, bold: bool = False):
    return ImageFont.truetype(str(BOLD if bold else REGULAR), size=size)


def wrap_pixels(draw: ImageDraw.ImageDraw, text: str, used_font, max_width: int) -> list[str]:
    lines: list[str] = []
    for paragraph in text.splitlines() or [""]:
        if not paragraph:
            lines.append("")
            continue
        current = ""
        tokens = re.findall(r"[A-Za-z0-9_$./:-]+|\s+|.", paragraph)
        for token in tokens:
            candidate = current + token
            if draw.textbbox((0, 0), candidate, font=used_font)[2] <= max_width:
                current = candidate
            else:
                if current:
                    lines.append(current.rstrip())
                current = token.lstrip()
        if current:
            lines.append(current)
    return lines


def base_frame(step: int, eyebrow: str, heading: str):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#101827")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((42, 40, WIDTH - 42, HEIGHT - 40), radius=28, fill="#172238", outline="#2d405f", width=2)
    eyebrow_font = font(22, True)
    eyebrow_width = draw.textbbox((0, 0), eyebrow, font=eyebrow_font)[2]
    pill_right = 94 + eyebrow_width + 24
    draw.rounded_rectangle((72, 72, pill_right, 112), radius=20, fill="#ff7a67")
    draw.text((94, 78), eyebrow, font=eyebrow_font, fill="#101827")
    draw.text((74, 139), heading, font=font(46, True), fill="#fff7e8")
    for index in range(4):
        fill = "#ff7a67" if index == step else "#415474"
        draw.ellipse((WIDTH - 190 + index * 30, 82, WIDTH - 174 + index * 30, 98), fill=fill)
    draw.text((74, HEIGHT - 76), "suno-fanqie-music · ismilewolf-eng · saved regression examples", font=font(18), fill="#90a3c2")
    return image, draw


def text_block(draw, xy, text, size, color, max_width, max_lines=None, line_gap=12, bold=False):
    used_font = font(size, bold)
    lines = wrap_pixels(draw, text, used_font, max_width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip("。,. ") + "…"
    x, y = xy
    line_height = size + line_gap
    for line in lines:
        draw.text((x, y), line, font=used_font, fill=color)
        y += line_height
    return y


def result_frame(step: int, eyebrow: str, heading: str, example: dict[str, str]):
    image, draw = base_frame(step, eyebrow, heading)
    draw.rounded_rectangle((74, 216, 450, 522), radius=22, fill="#ff7a67")
    draw.text((105, 250), "歌名", font=font(24, True), fill="#101827")
    title_size = 32 if len(example["title"]) <= 8 else 30
    text_block(draw, (105, 305), example["title"], title_size, "#101827", 315, max_lines=3, line_gap=15, bold=True)
    draw.rounded_rectangle((480, 216, WIDTH - 74, 522), radius=22, fill="#fff7e8")
    draw.text((512, 250), "Chorus", font=font(24, True), fill="#ff6651")
    text_block(draw, (512, 298), example["chorus"], 28, "#27364d", WIDTH - 660, max_lines=4, line_gap=14)
    return image


def build() -> None:
    bitter = load_example(BITTER_SOURCE)
    grassland = load_example(GRASSLAND_SOURCE)
    frames = []

    image, draw = base_frame(0, "01 · 苦情案例", "先让苦情发生在生活里")
    draw.rounded_rectangle((74, 220, WIDTH - 74, 530), radius=22, fill="#fff7e8")
    draw.text((104, 250), "用户输入", font=font(24, True), fill="#ff6651")
    text_block(draw, (104, 300), bitter["prompt"], 30, "#27364d", WIDTH - 208, max_lines=5, line_gap=16)
    frames.append(image)

    frames.append(result_frame(1, "02 · 苦情成品", "同一句 Hook，要有时间变化", bitter))

    image, draw = base_frame(2, "03 · 草原案例", "先写人，再写辽阔")
    draw.rounded_rectangle((74, 216, WIDTH - 74, 350), radius=20, fill="#fff7e8")
    draw.text((104, 238), "人物与场景", font=font(22, True), fill="#ff6651")
    text_block(draw, (104, 278), grassland["prompt"], 23, "#27364d", WIDTH - 208, max_lines=2, line_gap=10)
    draw.rounded_rectangle((74, 374, WIDTH - 74, 536), radius=20, fill="#20304b")
    draw.text((104, 397), "Suno Style", font=font(22, True), fill="#ff8f7e")
    text_block(draw, (104, 437), grassland["style"], 22, "#d7e2f4", WIDTH - 208, max_lines=3, line_gap=9)
    frames.append(image)

    frames.append(result_frame(3, "04 · 草原成品", "草原不是风景词清单", grassland))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=[2200, 3000, 2700, 3200],
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
