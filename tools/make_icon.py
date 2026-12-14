#!/usr/bin/env python3
"""Генерирует иконку «Арсений Лаунчер»: пиксельная буква «А» на градиентном фоне.

Создаёт SVG, PNG 256, ICO и ICNS в program_info/ и тему launcher.svg.
Запуск из корня репозитория:  python tools/make_icon.py   (нужен Pillow)
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
APPID = "io.github.arseniylauncher.ArseniyLauncher"
BIN = "arseniylauncher"

SIZE = 256
TOP, BOTTOM = (0x6A, 0x3D, 0xE8), (0xF0, 0x5A, 0x5A)  # фиолетовый -> коралловый
GRASS, DIRT, SHADOW = (0x6C, 0xD1, 0x4F), (0xFF, 0xFF, 0xFF), (0x2A, 0x10, 0x50, 90)

LETTER = [
    "..XXXX..",
    ".XX..XX.",
    "XX....XX",
    "XX....XX",
    "XXXXXXXX",
    "XX....XX",
    "XX....XX",
    "XX....XX",
]
PX, OX, OY, SH = 20, 48, 46, 7  # размер пикселя, отступы, смещение тени


def pixels():
    for y, row in enumerate(LETTER):
        for x, c in enumerate(row):
            if c == "X":
                # «трава» сверху у пикселей, над которыми пусто
                top = y == 0 or LETTER[y - 1][x] != "X"
                yield OX + x * PX, OY + y * PX, top


def hexc(c):
    return "#%02x%02x%02x" % c[:3]


def make_svg():
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">',
        "<title>Арсений Лаунчер</title>",
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{hexc(TOP)}"/><stop offset="1" stop-color="{hexc(BOTTOM)}"/>'
        "</linearGradient></defs>",
        '<rect x="12" y="12" width="232" height="232" rx="52" fill="url(#bg)"/>',
    ]
    for x, y, _ in pixels():
        parts.append(f'<rect x="{x + SH}" y="{y + SH}" width="{PX}" height="{PX}" fill="#2a1050" fill-opacity=".35"/>')
    for x, y, top in pixels():
        parts.append(f'<rect x="{x}" y="{y}" width="{PX}" height="{PX}" fill="{hexc(DIRT)}"/>')
        if top:
            parts.append(f'<rect x="{x}" y="{y}" width="{PX}" height="{PX // 3}" fill="{hexc(GRASS)}"/>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def make_png(size):
    s = 4  # суперсэмплинг для сглаживания краёв
    big = SIZE * s
    grad = Image.new("RGBA", (big, big))
    gd = ImageDraw.Draw(grad)
    for y in range(big):
        t = y / (big - 1)
        gd.line([(0, y), (big, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(TOP, BOTTOM)) + (255,))
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle([12 * s, 12 * s, 244 * s, 244 * s], radius=52 * s, fill=255)
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)

    shadow = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    for x, y, _ in pixels():
        sd.rectangle([(x + SH) * s, (y + SH) * s, (x + SH + PX) * s - 1, (y + SH + PX) * s - 1], fill=SHADOW)
    img = Image.alpha_composite(img, shadow)

    d = ImageDraw.Draw(img)
    for x, y, top in pixels():
        d.rectangle([x * s, y * s, (x + PX) * s - 1, (y + PX) * s - 1], fill=DIRT + (255,))
        if top:
            d.rectangle([x * s, y * s, (x + PX) * s - 1, (y + PX // 3) * s - 1], fill=GRASS + (255,))
    return img.resize((size, size), Image.LANCZOS)


def main():
    pi = ROOT / "program_info"
    svg = make_svg()
    for p in (pi / f"{APPID}.svg", pi / f"{APPID}.bigsur.svg",
              ROOT / "launcher/resources/multimc/scalable/launcher.svg",
              pi / "ArseniyLauncher.icon/Assets/block.svg"):
        p.write_text(svg, encoding="utf-8")
    (pi / "ArseniyLauncher.icon/Assets/shards.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}"/>\n', encoding="utf-8")

    big = make_png(1024)
    big.resize((256, 256), Image.LANCZOS).save(pi / f"{APPID}_256.png", optimize=True)
    big.save(pi / f"{BIN}.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    big.save(pi / f"{BIN}.icns")
    print("Иконки созданы в", pi)


if __name__ == "__main__":
    main()
