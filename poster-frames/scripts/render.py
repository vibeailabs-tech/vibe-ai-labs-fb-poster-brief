#!/usr/bin/env python3
"""Đổ tiêu đề và ảnh vào khung tin, xuất PNG 2160×2160.

Tiêu đề nhiều dòng: xuống dòng thật, hoặc ngăn bằng |.
Khung số: thêm --so 01.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
LOGO = REPO / "brandkit" / "01_Logos" / "SVG" / "vibe-ai-labs_horizontal_color.svg"
CHROME_CANDIDATES = [
    Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
    Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    Path("/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary"),
]


def split_title(raw: str) -> list[str]:
    lines = [part.strip() for part in raw.replace("|", "\n").splitlines() if part.strip()]
    if not lines:
        raise SystemExit("Tiêu đề trống.")
    return lines


def title_html(lines: list[str], highlight: str | None) -> str:
    escaped = [html.escape(line) for line in lines]
    if highlight:
        needle = html.escape(highlight.strip())
        if not needle:
            raise SystemExit("Cụm nhấn trống.")
        placed = False
        for index, line in enumerate(escaped):
            if needle in line:
                escaped[index] = line.replace(
                    needle, f'<span class="hl">{needle}</span>', 1
                )
                placed = True
                break
        if not placed:
            raise SystemExit(f"Không thấy cụm nhấn trong tiêu đề: {highlight}")
    return "<br>\n".join(escaped)


def format_number(value: str) -> str:
    text = value.strip()
    if text.isdigit():
        text = text.zfill(2)
    return html.escape(text)


def find_chrome() -> Path:
    for candidate in CHROME_CANDIDATES:
        if candidate.is_file() and os_access(candidate):
            return candidate
    raise SystemExit("Không thấy Chrome. Cần Google Chrome để xuất PNG.")


def os_access(path: Path) -> bool:
    return path.stat().st_mode & 0o111 != 0


def fill_template(template: Path, image_name: str, nhan: str, crop: str, title: str, number: str | None) -> str:
    text = template.read_text(encoding="utf-8")
    text = re.sub(r'data-anh="[^"]*"', f'data-anh="{image_name}"', text, count=1)
    text = re.sub(
        r'data-nhan="[^"]*"',
        f'data-nhan="{html.escape(nhan, quote=True)}"',
        text,
        count=1,
    )
    safe_crop = html.escape(crop, quote=True)
    text = re.sub(
        r'(<body\b[^>]*\bdata-crop=")[^"]*"',
        lambda match: match.group(1) + safe_crop + '"',
        text,
        count=1,
    )
    text = text.replace('href="frame.css"', f'href="{ROOT.joinpath("frame.css").resolve().as_uri()}"', 1)
    text = text.replace('src="frame.js"', f'src="{ROOT.joinpath("frame.js").resolve().as_uri()}"', 1)
    text = re.sub(
        r'src="\.\./brandkit/01_Logos/SVG/vibe-ai-labs_horizontal_color\.svg"',
        f'src="{LOGO.resolve().as_uri()}"',
        text,
        count=1,
    )
    text = re.sub(
        r"<h1>.*?</h1>",
        "<h1>\n" + title + "\n</h1>",
        text,
        count=1,
        flags=re.S,
    )
    if number is not None:
        text = re.sub(
            r'(<p class="num">).*?(</p>)',
            rf"\g<1>{number}\g<2>",
            text,
            count=1,
            flags=re.S,
        )
    return text


def render(html_path: Path, png_path: Path) -> None:
    chrome = find_chrome()
    png_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            str(chrome),
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1080,1080",
            "--virtual-time-budget=4000",
            f"--screenshot={png_path}",
            html_path.resolve().as_uri(),
        ],
        check=True,
    )
    if not png_path.is_file() or png_path.stat().st_size == 0:
        raise SystemExit("Chrome không ghi được PNG.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Xuất khung tin Facebook từ tiêu đề và ảnh.")
    parser.add_argument("--title", required=True, help="Tiêu đề. Nhiều dòng bằng xuống dòng hoặc |")
    parser.add_argument("--image", required=True, type=Path, help="Ảnh đưa vào khung")
    parser.add_argument("--dir", required=True, type=Path, help="Thư mục kết quả, ví dụ outputs/2026-11-26-ten")
    parser.add_argument("--so", help="Số thứ tự. Có số thì dùng khung tin-so")
    parser.add_argument("--nhan", default="kiến thức AI", help="Chữ trên nhãn đen")
    parser.add_argument("--hl", help="Cụm trong tiêu đề cần tô xanh")
    parser.add_argument("--crop", default="center center", help="object-position của ảnh")
    parser.add_argument("--name", help="Tên file PNG, không gồm .png")
    args = parser.parse_args()

    image = args.image.expanduser().resolve()
    if not image.is_file():
        raise SystemExit(f"Không thấy ảnh: {image}")

    lines = split_title(args.title)
    number = format_number(args.so) if args.so else None
    template = ROOT / ("tin-so.html" if number else "tin.html")
    out_dir = args.dir.expanduser()
    if not out_dir.is_absolute():
        out_dir = (REPO / out_dir).resolve()
    source = out_dir / "source"
    export = out_dir / "export"
    source.mkdir(parents=True, exist_ok=True)
    export.mkdir(parents=True, exist_ok=True)

    image_name = "anh" + image.suffix.lower()
    shutil.copy2(image, source / image_name)

    slug = args.name or out_dir.name
    png_path = export / f"vibe-ai-labs_facebook_{slug}_1x1_v01.png"
    poster = fill_template(
        template,
        image_name,
        args.nhan.strip() or "kiến thức AI",
        args.crop.strip() or "center center",
        title_html(lines, args.hl),
        number,
    )
    html_path = source / "poster.html"
    html_path.write_text(poster, encoding="utf-8")
    render(html_path, png_path)
    print(png_path)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
