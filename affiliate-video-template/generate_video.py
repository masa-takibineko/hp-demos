#!/usr/bin/env python3
"""
縦型ショート動画テンプレート生成スクリプト
用途: 楽天アフィリエイト (@make_your_lifeeasy) 用
フォーマット: 1080x1920 縦型 (Reels/Shorts/Threads対応)

使い方:
  python3 generate_video.py <script.json> [output.mp4]

例:
  python3 generate_video.py sample_script.json output/sample.mp4
"""

import json
import sys
import os
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1080
HEIGHT = 1920
FPS = 30

FONT_PATHS = [
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
    "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/Supplemental/NotoSansGothic-Regular.ttf",
]


def get_font(size):
    for path in FONT_PATHS:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    """日本語テキストを max_width で折り返す"""
    lines = []
    current = ""
    for ch in text:
        test = current + ch
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] > max_width and current:
            lines.append(current)
            current = ch
        else:
            current = test
    if current:
        lines.append(current)
    return lines


def draw_element(draw, elem):
    etype = elem.get("type")

    if etype == "rect":
        x1, y1 = elem.get("x1", 0), elem.get("y1", 0)
        x2, y2 = elem.get("x2", WIDTH), elem.get("y2", 100)
        color = tuple(elem.get("color", [255, 200, 0]))
        radius = elem.get("radius", 0)
        draw.rounded_rectangle([x1, y1, x2, y2], radius=radius, fill=color)

    elif etype == "line":
        x1, y1 = elem.get("x1", 0), elem.get("y1", HEIGHT // 2)
        x2, y2 = elem.get("x2", WIDTH), elem.get("y2", HEIGHT // 2)
        color = tuple(elem.get("color", [255, 200, 0]))
        lw = elem.get("width", 3)
        draw.line([x1, y1, x2, y2], fill=color, width=lw)

    elif etype == "circle":
        cx, cy = elem.get("cx", WIDTH // 2), elem.get("cy", HEIGHT // 2)
        r = elem.get("r", 50)
        color = tuple(elem.get("color", [255, 200, 0]))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

    elif etype == "text":
        text = elem.get("text", "")
        size = elem.get("size", 48)
        color = tuple(elem.get("color", [255, 255, 255]))
        x = elem.get("x", WIDTH // 2)
        y = elem.get("y", HEIGHT // 2)
        align = elem.get("align", "center")
        max_width = elem.get("max_width", WIDTH - 100)
        line_spacing = elem.get("line_spacing", 12)
        shadow = elem.get("shadow", True)

        font = get_font(size)
        lines = wrap_text(draw, text, font, max_width)

        # 全体の高さを計算してy中央揃えオプション
        if elem.get("center_y", False):
            total_h = sum(
                draw.textbbox((0, 0), ln, font=font)[3] + line_spacing
                for ln in lines
            )
            y = y - total_h // 2

        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            lw = bbox[2] - bbox[0]
            lh = bbox[3] - bbox[1]

            if align == "center":
                lx = x - lw // 2
            elif align == "right":
                lx = x - lw
            else:
                lx = x
            ly = y

            if shadow:
                so = max(2, size // 25)
                draw.text((lx + so, ly + so), line, font=font, fill=(0, 0, 0))

            draw.text((lx, ly), line, font=font, fill=color)
            y += lh + line_spacing


def create_frame(scene):
    bg = tuple(scene.get("bg_color", [15, 15, 28]))
    img = Image.new("RGB", (WIDTH, HEIGHT), color=bg)
    draw = ImageDraw.Draw(img)

    for elem in scene.get("elements", []):
        draw_element(draw, elem)

    return img


def generate_video(script_path, output_path):
    with open(script_path, "r", encoding="utf-8") as f:
        script = json.load(f)

    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        concat_lines = []

        for si, scene in enumerate(script["scenes"]):
            duration = scene.get("duration", 3)
            img = create_frame(scene)
            frame_path = os.path.join(tmpdir, f"frame_{si:03d}.png")
            img.save(frame_path)
            concat_lines.append(f"file '{frame_path}'")
            concat_lines.append(f"duration {duration}")

        # ffmpeg requires the last file to be listed twice
        last = os.path.join(tmpdir, f"frame_{len(script['scenes'])-1:03d}.png")
        concat_lines.append(f"file '{last}'")

        concat_path = os.path.join(tmpdir, "concat.txt")
        with open(concat_path, "w") as f:
            f.write("\n".join(concat_lines))

        cmd = [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0",
            "-i", concat_path,
            "-vf", f"scale={WIDTH}:{HEIGHT},fps={FPS}",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            output_path,
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"[ERROR] ffmpeg failed:\n{result.stderr}", file=sys.stderr)
            sys.exit(1)

    print(f"[OK] Generated: {output_path}")


if __name__ == "__main__":
    script_file = sys.argv[1] if len(sys.argv) > 1 else "sample_script.json"
    out_file = sys.argv[2] if len(sys.argv) > 2 else "output/sample.mp4"
    generate_video(script_file, out_file)
