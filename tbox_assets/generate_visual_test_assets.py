from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUT_DIR = Path(__file__).resolve().parents[1] / "tmp"
W, H = 1280, 720


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]
    for path in candidates:
        if path and Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


FONT_TITLE = font(82, bold=True)
FONT_BIG = font(64, bold=True)
FONT_MED = font(42)
FONT_SMALL = font(28)


def rounded_rect(draw: ImageDraw.ImageDraw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_hallway(draw: ImageDraw.ImageDraw):
    draw.rectangle((0, 0, W, H), fill=(238, 242, 244))
    draw.polygon([(0, H), (420, 230), (860, 230), (W, H)], fill=(214, 221, 224))
    draw.polygon([(0, 0), (420, 230), (0, H)], fill=(226, 232, 234))
    draw.polygon([(W, 0), (860, 230), (W, H)], fill=(223, 229, 231))
    draw.rectangle((420, 0, 860, 230), fill=(232, 237, 239))
    draw.line((420, 230, 0, H), fill=(175, 183, 186), width=5)
    draw.line((860, 230, W, H), fill=(175, 183, 186), width=5)
    draw.line((0, 610, W, 610), fill=(190, 198, 201), width=4)


def make_ocr_sign():
    img = Image.new("RGB", (W, H), (245, 247, 250))
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, H), fill=(222, 228, 232))
    rounded_rect(draw, (150, 130, 1130, 590), 28, (22, 88, 55), outline=(10, 56, 36), width=8)
    draw.text((250, 205), "出口 EXIT", font=FONT_TITLE, fill=(255, 255, 255))
    draw.text((250, 330), "请向右走", font=FONT_BIG, fill=(255, 245, 150))
    draw.line((715, 420, 1000, 420), fill=(255, 245, 150), width=26)
    draw.polygon([(1000, 420), (915, 365), (915, 475)], fill=(255, 245, 150))
    draw.text((185, 615), "Synthetic OCR sign. No personal data.", font=FONT_SMALL, fill=(92, 101, 105))
    img.save(OUT_DIR / "visionlink_tbox_ocr_sign.png")


def make_obstacle_scene():
    img = Image.new("RGB", (W, H), (240, 243, 245))
    draw = ImageDraw.Draw(img)
    draw_hallway(draw)
    rounded_rect(draw, (150, 120, 395, 260), 12, (25, 92, 62), outline=(8, 58, 38), width=5)
    draw.text((182, 150), "出口", font=FONT_MED, fill=(255, 255, 255))
    draw.text((180, 200), "EXIT ->", font=FONT_SMALL, fill=(255, 255, 255))
    draw.rectangle((565, 370, 750, 555), fill=(124, 84, 55), outline=(80, 52, 34), width=5)
    draw.rectangle((535, 555, 780, 595), fill=(91, 61, 40))
    draw.line((590, 595, 565, 680), fill=(55, 45, 38), width=12)
    draw.line((735, 595, 760, 680), fill=(55, 45, 38), width=12)
    draw.rectangle((825, 500, 960, 610), fill=(192, 137, 56), outline=(130, 88, 34), width=5)
    draw.text((70, 650), "Obstacle scene: chair and box ahead.", font=FONT_SMALL, fill=(82, 90, 94))
    img.save(OUT_DIR / "visionlink_tbox_obstacle_scene.png")
    img.save(OUT_DIR / "visionlink_tbox_test_scene.png")


def make_pointer_scene():
    img = Image.new("RGB", (W, H), (240, 243, 245))
    draw = ImageDraw.Draw(img)
    draw_hallway(draw)
    rounded_rect(draw, (880, 155, 1135, 520), 12, (88, 106, 118), outline=(55, 65, 72), width=5)
    draw.text((920, 270), "电梯", font=FONT_BIG, fill=(255, 255, 255))
    draw.text((925, 350), "ELEVATOR", font=FONT_SMALL, fill=(255, 255, 255))
    draw.line((250, 610, 840, 410), fill=(230, 172, 128), width=56)
    draw.ellipse((190, 555, 315, 680), fill=(226, 166, 124), outline=(177, 116, 82), width=4)
    draw.polygon([(820, 390), (910, 420), (830, 465)], fill=(230, 172, 128), outline=(177, 116, 82))
    draw.line((370, 570, 445, 685), fill=(180, 120, 86), width=10)
    draw.line((410, 555, 505, 660), fill=(180, 120, 86), width=10)
    draw.text((70, 650), "Pointer scene: hand points to elevator on right.", font=FONT_SMALL, fill=(82, 90, 94))
    img.save(OUT_DIR / "visionlink_tbox_pointer_scene.png")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    make_ocr_sign()
    make_obstacle_scene()
    make_pointer_scene()
    print("generated:")
    for path in [
        OUT_DIR / "visionlink_tbox_ocr_sign.png",
        OUT_DIR / "visionlink_tbox_obstacle_scene.png",
        OUT_DIR / "visionlink_tbox_test_scene.png",
        OUT_DIR / "visionlink_tbox_pointer_scene.png",
    ]:
        print(path)


if __name__ == "__main__":
    main()
