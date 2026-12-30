#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.1", "numpy>=1.24", "fonttools>=4.47"]
# ///
"""
Công cụ dàn chữ Nôm / Hán-Nôm và chữ phụ tiếng Anh chuẩn phong cách Paper Notes
kèm hiệu ứng thấm mực vi mô theo thớ giấy (micro ink-soak + hòa trộn Multiply).

Chạy qua uv để luôn đủ thư viện:
  uv run scripts/typeset_poster.py \
    --input plate.jpg --output poster.png --mode B \
    --title-line1 雲崖 --title-line2 古寺 \
    --en-line1 CLIFFSIDE --en-line2 TEMPLE \
    --vertical "PAPER  /  MEMORY" --study "01" --dash-color "#B03824"
"""

import argparse
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SKILL_ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = SKILL_ROOT / "fonts"


def parse_hex_color(hex_str: str) -> tuple[int, int, int, int]:
    s = hex_str.strip().lstrip("#")
    if len(s) != 6:
        raise ValueError(f"Mã màu không hợp lệ (cần #RRGGBB): {hex_str}")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


def load_latin_font(size: int) -> ImageFont.FreeTypeFont:
    """Chọn phông có sẵn trên máy. Giữ cỡ chữ khi dùng phông dự phòng."""
    candidates = [
        ("/System/Library/Fonts/Avenir.ttc", 6),          # Avenir Light (macOS)
        ("/System/Library/Fonts/HelveticaNeue.ttc", 7),   # Helvetica Neue Light
        ("C:/Windows/Fonts/segoeuil.ttf", 0),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 0),
        ("/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf", 0),
    ]
    for path, idx in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size, index=idx)
            except OSError:
                continue
    return ImageFont.load_default(size=size)


def draw_tracked_text(draw: ImageDraw.ImageDraw, pos: tuple[int, int], text: str, font, fill, tracking: int = 0):
    x, y = pos
    for ch in text:
        if ch == "·":
            cy = y + font.size * 0.56
            r = max(1, int(font.size * 0.09))
            draw.ellipse([x + 1, cy - r, x + 1 + 2 * r, cy + r], fill=fill)
            x += 2 * r + 2 + tracking
            continue
        draw.text((x, y), ch, font=font, fill=fill)
        bbox = draw.textbbox((0, 0), ch, font=font)
        w = bbox[2] - bbox[0]
        if ch == " ":
            w = max(w, int(font.size * 0.36))
        x += w + tracking


def render_vertical_text(text: str, font, fill, tracking: int, direction: str = "down") -> Image.Image:
    tmp = Image.new("RGBA", (1800, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    draw_tracked_text(d, (12, 12), text, font, fill, tracking=tracking)
    bbox = tmp.getbbox()
    cropped = tmp.crop(bbox)
    return cropped.rotate(-90 if direction == "down" else 90, expand=True)


def blend_micro_ink_soak(
    base_img: Image.Image,
    overlay_big: Image.Image,
    overlay_small: Image.Image,
    opacity: float = 0.90,
    feather_big: float = 0.32,
    tooth_strength: float = 0.15,
) -> Image.Image:
    """Làm mềm vi mô mép mực chữ lớn + điều biến theo thớ giấy gốc + hòa trộn Multiply."""
    r, g, b, a = overlay_big.split()
    ov_big_soft = Image.merge("RGBA", (r, g, b, a.filter(ImageFilter.GaussianBlur(radius=feather_big))))
    combined = Image.alpha_composite(ov_big_soft, overlay_small)

    base_rgb = np.asarray(base_img.convert("RGB"), dtype=np.float32) / 255.0
    lum = base_rgb.mean(axis=2)
    lum_blur = np.asarray(
        base_img.convert("L").filter(ImageFilter.GaussianBlur(radius=3.0)),
        dtype=np.float32,
    ) / 255.0
    grain = np.clip(1.0 + (lum - lum_blur) * 4.2, 1.0 - tooth_strength, 1.0 + tooth_strength)

    ov = np.asarray(combined, dtype=np.float32) / 255.0
    rgb = ov[:, :, :3]
    alpha = np.clip(ov[:, :, 3] * opacity * grain, 0.0, 1.0)[:, :, None]

    out = base_rgb * (1.0 - alpha) + (base_rgb * rgb) * alpha
    return Image.fromarray(np.clip(out * 255.0, 0, 255).astype(np.uint8), "RGB")


def typeset_poster(args: argparse.Namespace) -> None:
    if Path(args.input).resolve() == Path(args.output).resolve():
        raise ValueError("Chọn tệp PNG đầu ra khác với tranh gốc.")
    with Image.open(args.input) as plate:
        im = plate.convert("RGB")
    W, H = im.size
    if abs(W * 4 - H * 3) > 4:
        raise ValueError(f"Tranh cần khổ dọc 3:4. Kích thước hiện tại là {W} × {H}.")
    ov_big = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ov_sm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d_big, d_sm = ImageDraw.Draw(ov_big), ImageDraw.Draw(ov_sm)

    mode = args.mode.upper()
    if mode not in ("A", "B"):
        raise ValueError("Chế độ --mode phải là A hoặc B.")

    nom_font_path = FONTS_DIR / ("MinhNguyen-Regular.ttf" if mode == "A" else "MinhNguyen-ExtraLight.ttf")
    if not nom_font_path.exists():
        raise FileNotFoundError(f"Không tìm thấy phông chữ Nôm: {nom_font_path}")

    line1 = list(args.title_line1.strip())
    line2 = list(args.title_line2.strip())
    if len(line1) != 2 or len(line2) != 2:
        raise ValueError("Tiêu đề Nôm/Hán-Nôm cần đúng 2 chữ mỗi dòng (tổng khối vuông 2x2).")
    with TTFont(nom_font_path, lazy=True) as face:
        cmap = face.getBestCmap()
        missing = [f"{ch} U+{ord(ch):04X}" for ch in line1 + line2 if ord(ch) not in cmap or ch.isspace()]
    if missing:
        raise ValueError("Phông thiếu ký tự hoặc có khoảng trắng trong tựa đề: " + ", ".join(missing))

    if mode == "A":
        x0 = int(W * 0.088)
        ink_main = (34, 30, 26, 255)
        ink_sub = (84, 77, 68, 255)
        ink_dash = parse_hex_color(args.dash_color) if args.dash_color else (68, 62, 55, 255)

        f_top = load_latin_font(int(H * 0.0102))
        f_en = load_latin_font(int(H * 0.0108))
        f_vert = load_latin_font(int(H * 0.0094))
        f_nom = ImageFont.truetype(str(nom_font_path), int(H * 0.071))

        top_text = f"{args.study}  —  PAPER NOTES" if (args.study and not args.no_study) else "PAPER NOTES"
        draw_tracked_text(d_sm, (x0, int(H * 0.038)), top_text, f_top, ink_sub, tracking=int(W * 0.0040))

        y_t1, col_gap, row_gap = int(H * 0.114), int(W * 0.094), int(H * 0.090)
        d_big.text((x0, y_t1), line1[0], font=f_nom, fill=ink_main)
        d_big.text((x0 + col_gap, y_t1), line1[1], font=f_nom, fill=ink_main)
        d_big.text((x0, y_t1 + row_gap), line2[0], font=f_nom, fill=ink_main)
        d_big.text((x0 + col_gap, y_t1 + row_gap), line2[1], font=f_nom, fill=ink_main)

        y_dash = int(H * 0.308)
        d_sm.line([(x0 + 2, y_dash), (x0 + int(W * 0.048), y_dash)], fill=ink_dash, width=2)

        draw_tracked_text(d_sm, (x0, int(H * 0.332)), args.en_line1.upper(), f_en, ink_sub, tracking=int(W * 0.0038))
        draw_tracked_text(d_sm, (x0, int(H * 0.352)), args.en_line2.upper(), f_en, ink_sub, tracking=int(W * 0.0038))

        vert_label = args.vertical or "PAPER  ·  NOTES"
        v_img = render_vertical_text(vert_label.upper(), f_vert, (94, 86, 76, 255), tracking=int(W * 0.0040), direction="down")
        y_v = int(H * 0.448)
        ov_sm.paste(v_img, (x0 + 14, y_v), v_img)
        d_sm.line([(x0 + 2, y_v - 6), (x0 + 2, y_v + v_img.height + 16)], fill=(122, 112, 100, 170), width=1)

        if args.study and not args.no_study:
            draw_tracked_text(d_sm, (x0, int(H * 0.922)), f"STUDY {args.study}", f_top, ink_sub, tracking=int(W * 0.0036))

        res = blend_micro_ink_soak(im, ov_big, ov_sm, opacity=0.91, feather_big=0.35, tooth_strength=0.16)
    else:
        x0 = int(W * 0.098)
        ink_main = (40, 37, 34, 255)
        ink_sub = (102, 97, 90, 255)
        ink_dash = parse_hex_color(args.dash_color) if args.dash_color else (176, 56, 36, 255)

        f_top = load_latin_font(int(H * 0.0096))
        f_en = load_latin_font(int(H * 0.0102))
        f_vert = load_latin_font(int(H * 0.0094))
        f_nom = ImageFont.truetype(str(nom_font_path), int(H * 0.050))

        study_code = args.study or "01"
        top_text = f"{study_code}  —  PAPER NOTES" if not args.no_study else "PAPER NOTES"
        draw_tracked_text(d_sm, (x0, int(H * 0.068)), top_text, f_top, ink_sub, tracking=int(W * 0.0036))

        y_t1, col_gap, row_gap = int(H * 0.114), int(W * 0.068), int(H * 0.061)
        d_big.text((x0, y_t1), line1[0], font=f_nom, fill=ink_main)
        d_big.text((x0 + col_gap, y_t1), line1[1], font=f_nom, fill=ink_main)
        d_big.text((x0, y_t1 + row_gap), line2[0], font=f_nom, fill=ink_main)
        d_big.text((x0 + col_gap, y_t1 + row_gap), line2[1], font=f_nom, fill=ink_main)

        y_dash = int(H * 0.246)
        d_sm.line([(x0 + 1, y_dash), (x0 + int(W * 0.026), y_dash)], fill=ink_dash, width=2)

        draw_tracked_text(d_sm, (x0, int(H * 0.272)), args.en_line1.upper(), f_en, ink_sub, tracking=int(W * 0.0034))
        draw_tracked_text(d_sm, (x0, int(H * 0.290)), args.en_line2.upper(), f_en, ink_sub, tracking=int(W * 0.0034))

        vert_label = args.vertical or "PAPER  /  MEMORY"
        v_img = render_vertical_text(vert_label.upper(), f_vert, (112, 107, 100, 255), tracking=int(W * 0.0040), direction="up")
        ov_sm.paste(v_img, (x0 - 18, int(H * 0.478)), v_img)

        if not args.no_study:
            draw_tracked_text(d_sm, (x0, int(H * 0.916)), f"STUDY {study_code}", f_top, ink_sub, tracking=int(W * 0.0034))

        res = blend_micro_ink_soak(im, ov_big, ov_sm, opacity=0.90, feather_big=0.28, tooth_strength=0.14)

    # Tự kiểm tỷ lệ khối chữ Nôm 2x2
    bbox = ov_big.getbbox()
    assert bbox is not None, "Lỗi: Không dựng được khối chữ Nôm!"
    bw_pct = (bbox[2] - bbox[0]) / W * 100
    bh_pct = (bbox[3] - bbox[1]) / H * 100

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    res.save(out_path, "PNG")
    print(f"ĐÃ XUẤT: {out_path} ({W}x{H}) | Khối chữ Nôm: rộng {bw_pct:.1f}% · cao {bh_pct:.1f}% | Chế độ: {mode}")


def main() -> None:
    p = argparse.ArgumentParser(description="Dàn chữ Nôm / Hán-Nôm chuẩn Paper Notes kèm thấm mực vi mô.")
    p.add_argument("--input", required=True, help="Đường dẫn ảnh tranh sạch không chữ (3:4)")
    p.add_argument("--output", required=True, help="Đường dẫn tệp PNG đầu ra")
    p.add_argument("--mode", required=True, choices=["A", "B", "a", "b"], help="A = Giấy Tuyên kem, B = Thạch cao trắng")
    p.add_argument("--title-line1", required=True, help="2 chữ Nôm / Hán-Nôm dòng 1 (VD: 雲崖)")
    p.add_argument("--title-line2", required=True, help="2 chữ Nôm / Hán-Nôm dòng 2 (VD: 古寺)")
    p.add_argument("--en-line1", required=True, help="Phụ đề tiếng Anh dòng 1 (VD: CLIFFSIDE)")
    p.add_argument("--en-line2", required=True, help="Phụ đề tiếng Anh dòng 2 (VD: TEMPLE)")
    p.add_argument("--vertical", default="", help="Dòng chữ dọc bên trái (Nhóm B mặc định: PAPER  /  MEMORY)")
    p.add_argument("--study", default="", help="Mã số STUDY (VD: 01; để trống nếu muốn bỏ ở Nhóm A)")
    p.add_argument("--no-study", action="store_true", help="Ẩn hoàn toàn số STUDY ở góc trên và góc dưới")
    p.add_argument("--dash-color", default="", help="Mã màu #RRGGBB cho gạch ngang ngắn (bắt buộc khớp màu nhấn ở Nhóm B)")
    typeset_poster(p.parse_args())


if __name__ == "__main__":
    main()
