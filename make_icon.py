"""Render the app icon (assets/airhomecaster.ico) used by the desktop shortcut.

Simple, crisp design: rounded-square blue gradient, white play triangle.
Run with the venv python (needs Pillow).
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "assets")
S = 256
TOP = (36, 132, 255)
BOTTOM = (10, 58, 150)


def rounded_mask(size, radius):
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, size - 1, size - 1), radius=radius, fill=255)
    return mask


def make(size):
    # vertical gradient
    grad = Image.new("RGB", (1, size))
    for y in range(size):
        t = y / max(1, size - 1)
        grad.putpixel((0, y), tuple(
            int(TOP[i] + (BOTTOM[i] - TOP[i]) * t) for i in range(3)))
    img = grad.resize((size, size), Image.BILINEAR).convert("RGBA")

    d = ImageDraw.Draw(img)
    # play triangle, optically centred
    cx, cy = size * 0.53, size * 0.5
    h = size * 0.30
    w = size * 0.26
    d.polygon([(cx - w * 0.55, cy - h), (cx - w * 0.55, cy + h),
               (cx + w * 1.05, cy)], fill=(255, 255, 255, 255))
    # subtle outer ring
    d.rounded_rectangle((size * 0.055, size * 0.055,
                         size * 0.945, size * 0.945),
                        radius=size * 0.22,
                        outline=(255, 255, 255, 42), width=max(1, size // 42))
    img.putalpha(rounded_mask(size, int(size * 0.225)))
    return img


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    base = make(S)
    path = os.path.join(OUT_DIR, "airhomecaster.ico")
    base.save(path, format="ICO",
              sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64),
                     (128, 128), (256, 256)])
    png = os.path.join(OUT_DIR, "airhomecaster-256.png")
    base.save(png)
    print(f"wrote {path} ({os.path.getsize(path)} bytes)")
    print(f"wrote {png}")


if __name__ == "__main__":
    main()
