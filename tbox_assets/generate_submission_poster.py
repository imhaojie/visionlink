#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tbox_assets" / "visionlink_submission_poster.png"
SCENE = ROOT / "tmp" / "visionlink_tbox_obstacle_scene.png"

W, H = 1240, 1754
GREEN = (15, 91, 65)
INK = (19, 32, 29)
MUTED = (86, 103, 98)
PAPER = (246, 243, 234)
BLUE = (36, 95, 122)
AMBER = (182, 120, 24)

FONT_BOLD = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_REG = "/System/Library/Fonts/STHeiti Light.ttc"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_REG
    return ImageFont.truetype(path, size)


def rounded(draw: ImageDraw.ImageDraw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int) -> list[str]:
    lines: list[str] = []
    current = ""
    for ch in text:
        candidate = current + ch
        if draw.textlength(candidate, font=fnt) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = ch
    if current:
        lines.append(current)
    return lines


def draw_text_block(draw, xy, text, fnt, fill, max_width, line_gap=10):
    x, y = xy
    for line in wrap_text(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + line_gap
    return y


def main() -> None:
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Subtle grid background.
    for x in range(0, W, 40):
        draw.line((x, 0, x, H), fill=(230, 230, 218), width=1)
    for y in range(0, H, 40):
        draw.line((0, y, W, y), fill=(232, 229, 218), width=1)

    # Header mark.
    rounded(draw, (74, 82, 158, 166), 8, GREEN, INK, 3)
    draw.text((98, 100), "助", font=font(40, True), fill=(255, 255, 255))
    draw.text((184, 76), "助盲向导", font=font(72, True), fill=INK)
    draw.text((184, 166), "眼镜视觉辅助智能体", font=font(30, True), fill=MUTED)

    draw.text((74, 260), "让眼镜看见，让语音带路", font=font(54, True), fill=GREEN)
    draw_text_block(
        draw,
        (76, 340),
        "面向无显示 GPASS 智能眼镜的视觉辅助智能体，把障碍、文字、场景和方向压缩成一句可靠口播。",
        font(30),
        MUTED,
        1000,
        12,
    )

    # Scene card.
    card = Image.new("RGBA", (1060, 680), (255, 255, 255, 235))
    card_draw = ImageDraw.Draw(card)
    rounded(card_draw, (0, 0, 1059, 679), 24, (255, 255, 255, 238), (216, 222, 215), 2)

    scene = Image.open(SCENE).convert("RGB")
    scene = scene.resize((940, 529))
    scene = scene.filter(ImageFilter.UnsharpMask(radius=1.2, percent=110, threshold=3))
    card.paste(scene, (60, 52))

    overlay = Image.new("RGBA", (790, 164), (255, 255, 255, 232))
    overlay_draw = ImageDraw.Draw(overlay)
    overlay_draw.rectangle((0, 0, 8, 164), fill=GREEN)
    overlay_draw.text((30, 24), "LOCAL EXPECTED SPEECH", font=font(24, True), fill=MUTED)
    overlay_draw.text((30, 68), "前方有椅子或箱子，稍向左绕行。", font=font(40, True), fill=INK)
    card.alpha_composite(overlay, (86, 454))

    shadow = Image.new("RGBA", (1060, 680), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)
    rounded(shadow_draw, (0, 0, 1059, 679), 24, (0, 0, 0, 50))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img.paste(shadow.convert("RGB"), (90, 496), shadow)
    img.paste(card.convert("RGB"), (90, 476), card)

    # Feature pills.
    features = [
        ("避障", "识别最近风险，给出绕行动作"),
        ("读文字", "读取标牌、菜单、门牌等关键文字"),
        ("场景描述", "50 字内说清环境和风险"),
        ("指向引导", "判断手指方向和目标位置"),
    ]
    x0, y0 = 96, 1210
    pill_w, pill_h = 500, 126
    for idx, (title, desc) in enumerate(features):
        x = x0 + (idx % 2) * 548
        y = y0 + (idx // 2) * 158
        rounded(draw, (x, y, x + pill_w, y + pill_h), 18, (255, 255, 255), (210, 218, 211), 2)
        color = [GREEN, BLUE, AMBER, INK][idx]
        rounded(draw, (x + 26, y + 26, x + 82, y + 82), 10, color)
        draw.text((x + 106, y + 24), title, font=font(34, True), fill=INK)
        draw.text((x + 106, y + 70), desc, font=font(23), fill=MUTED)

    # Workflow strip.
    y = 1532
    draw.text((76, y), "百宝箱工作流", font=font(28, True), fill=INK)
    steps = ["开始", "图片分支", "VL模型", "短口播"]
    x = 76
    for i, step in enumerate(steps):
        box = (x, y + 52, x + 214, y + 110)
        rounded(draw, box, 8, (232, 240, 234) if i < 3 else (255, 246, 223), GREEN if i < 3 else AMBER, 2)
        tw = draw.textlength(step, font=font(24, True))
        draw.text((x + (214 - tw) / 2, y + 67), step, font=font(24, True), fill=GREEN if i < 3 else (102, 68, 14))
        x += 244
        if i < len(steps) - 1:
            draw.text((x - 26, y + 66), ">", font=font(26, True), fill=MUTED)

    draw.text((76, 1684), "GPASS 智能体大赛 · 助盲向导", font=font(24), fill=MUTED)
    draw.text((842, 1684), "不编造画面 · 短口播 · 可接真机", font=font(24, True), fill=GREEN)

    img.save(OUT, "PNG", optimize=True)
    print(OUT)


if __name__ == "__main__":
    main()
