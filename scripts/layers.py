"""Cut the README banner into the layers that the docs site scrolls at different speeds.

Run it after docs/sunrise.webp changes: python -m pip install pillow numpy, then python scripts/layers.py.
It writes docs/layers/: sky, range, shore and clock, back to front. Stacked, they show the banner without
its title, which is text on the page.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

DOCS = Path(__file__).resolve().parents[1] / "docs"
WIDTH, HEIGHT = 1942, 809

# Outlines, left to right along the top edge. Everything below one belongs to its layer.
RANGE = [(0, 545), (25, 539), (43, 537), (65, 548), (88, 555), (110, 550), (150, 535), (185, 545), (205, 537),
         (235, 526), (265, 518), (292, 511), (320, 520), (355, 530), (385, 522), (428, 508), (455, 515), (490, 507),
         (520, 492), (545, 482), (570, 469), (595, 478), (622, 486), (655, 477), (685, 457), (720, 432), (757, 406),
         (795, 415), (820, 405), (845, 387), (876, 364), (895, 371), (920, 379), (950, 364), (980, 347), (1010, 327),
         (1035, 314), (1050, 309), (1078, 307), (1095, 300), (1108, 290), (1125, 287), (1142, 278), (1165, 289),
         (1195, 304), (1220, 316), (1240, 316), (1265, 315), (1285, 322), (1305, 330), (1325, 336), (1551, 320),
         (1580, 313), (1605, 302), (1630, 290), (1650, 279), (1670, 283), (1690, 270), (1720, 252), (1745, 237),
         (1760, 228), (1790, 236), (1810, 234), (1830, 222), (1852, 211), (1875, 224), (1900, 230), (1915, 227),
         (1942, 237)]
SHORE = [(0, 572), (25, 579), (60, 586), (95, 597), (120, 602), (150, 599), (180, 590), (215, 582), (245, 577),
         (280, 578), (320, 590), (350, 600), (390, 608), (415, 602), (430, 594), (440, 587), (480, 585), (505, 577),
         (540, 575), (560, 572), (590, 562), (620, 550), (650, 534), (675, 524), (700, 520), (725, 517), (750, 510),
         (780, 502), (800, 501), (845, 492), (860, 490), (890, 482), (915, 476), (925, 461), (940, 454), (965, 454),
         (975, 442), (985, 436), (1000, 438), (1018, 426), (1035, 420), (1060, 419), (1080, 407), (1100, 395),
         (1115, 392), (1135, 395), (1160, 400), (1180, 394), (1205, 388), (1225, 392), (1744, 377), (1752, 372),
         (1758, 360), (1765, 372), (1778, 357), (1788, 358), (1798, 339), (1808, 350), (1822, 338), (1840, 347),
         (1850, 335), (1858, 315), (1868, 326), (1874, 320), (1884, 301), (1894, 322), (1901, 327), (1911, 339),
         (1922, 336), (1934, 323), (1942, 329)]
CLOCK = [(876, 809), (900, 795), (925, 786), (931, 775), (936, 758), (943, 741), (950, 757), (956, 768), (962, 752),
         (968, 733), (977, 710), (985, 731), (992, 747), (999, 755), (1030, 749), (1067, 742), (1076, 728),
         (1086, 706), (1101, 695), (1114, 687), (1126, 667), (1147, 651), (1161, 645), (1192, 638), (1227, 635),
         (1254, 635), (1259, 623), (1249, 621), (1230, 610), (1216, 591), (1208, 569), (1206, 550), (1208, 522),
         (1216, 475), (1225, 428), (1233, 397), (1242, 375), (1258, 361), (1280, 348), (1308, 339), (1332, 335),
         (1393, 332), (1391, 325), (1393, 316), (1403, 307), (1434, 301), (1485, 297), (1518, 295), (1533, 299),
         (1542, 310), (1543, 318), (1627, 316), (1657, 320), (1688, 331), (1713, 349), (1734, 372), (1746, 392),
         (1751, 424), (1754, 485), (1754, 546), (1751, 571), (1742, 594), (1727, 612), (1709, 626), (1739, 624),
         (1779, 630), (1830, 638), (1891, 651), (1942, 664)]
TITLE = [(55, 105, 882, 246), (55, 246, 478, 384), (55, 384, 690, 448)]


def mask(top, grow=0):
    """An outline as a soft mask, drawn large so that slopes stay smooth."""
    image = Image.new("L", (WIDTH * 3, HEIGHT * 3))
    corners = [*top, (WIDTH, HEIGHT), (top[0][0], HEIGHT)]
    ImageDraw.Draw(image).polygon([(x * 3, y * 3) for x, y in corners], fill=255)
    image = image.resize((WIDTH, HEIGHT), Image.LANCZOS)
    if grow:
        image = image.filter(ImageFilter.MaxFilter(grow * 2 + 1))
    return np.asarray(image, np.float32) / 255


def blur(values, radius):
    """Three box blurs, which come close to a Gaussian one and take any number of channels."""
    size = max(1, round(radius))
    for axis in (0, 1) * 3:
        pad = [(size + 1, size) if i == axis else (0, 0) for i in range(values.ndim)]
        total = np.cumsum(np.pad(values, pad, "edge"), axis, np.float64)
        ends = np.arange(2 * size + 1, total.shape[axis])
        values = (total.take(ends, axis) - total.take(ends - 2 * size - 1, axis)) / (2 * size + 1)
    return values


def without_title(art):
    """The sky with the painted title filled in from the night around it, grain included."""
    hole = np.zeros((HEIGHT, WIDTH), np.float32)
    for left, top, right, bottom in TITLE:
        hole[top:bottom, left:right] = 1
    known = (1 - hole) * (mask(RANGE, 6) == 0) * (art.max(-1) < 105)  # no mountains, clouds or stars
    # Spread the colors at the edge inward on a small copy, until the middle is as smooth as the rest.
    step = 8
    rows, columns = HEIGHT // step + 1, WIDTH // step + 1
    padded = np.pad(np.dstack([art * known[..., None], known]), ((0, rows * step - HEIGHT), (0, columns * step - WIDTH), (0, 0)))
    cells = padded.reshape(rows, step, columns, step, 4).sum((1, 3))
    solid = cells[..., 3] > step * step / 2
    start = cells[..., :3] / np.maximum(cells[..., 3:], 1)
    small = np.where(solid[..., None], start, start[solid].mean(0))
    for _ in range(6000):
        near = np.pad(small, ((1, 1), (1, 1), (0, 0)), "edge")
        small = np.where(solid[..., None], small, (near[:-2, 1:-1] + near[2:, 1:-1] + near[1:-1, :-2] + near[1:-1, 2:]) / 4)
    fill = np.dstack([np.asarray(Image.fromarray(small[..., i].astype(np.float32)).resize((columns * step, rows * step), Image.BICUBIC)) for i in range(3)])
    fill = blur(fill[:HEIGHT, :WIDTH], 6)
    grain = art[15:105, 80:640] - blur(art, 4)[15:105, 80:640]
    grain = np.concatenate([grain, grain[::-1]])
    grain = np.concatenate([grain, grain[:, ::-1]], 1)
    grain = np.tile(grain, (HEIGHT // grain.shape[0] + 1, WIDTH // grain.shape[1] + 1, 1))[:HEIGHT, :WIDTH]
    soft = np.clip(blur(hole, 6) * 2, 0, 1)[..., None]  # whole up to the edge, then fades outside it
    return art * (1 - soft) + (fill + grain) * soft


def without_clock(art, hole):
    """The shore with the clock and its rock painted over, row by row, from the colors on both sides."""
    out = art.copy()
    for y in range(HEIGHT):
        inside = np.flatnonzero(hole[y] > 0.004)
        if not len(inside):
            continue
        for run in np.split(inside, np.flatnonzero(np.diff(inside) > 1) + 1):
            left, right = run[0], run[-1]
            a = art[y, max(0, left - 14):left - 2].mean(0) if left > 14 else None
            b = art[y, right + 3:right + 15].mean(0) if right < WIDTH - 15 else None
            a = b if a is None else a
            b = a if b is None else b
            across = np.linspace(0, 1, len(run))[:, None]
            out[y, run] = a * (1 - across) + b * across
    soft = np.clip(blur((hole > 0.004).astype(np.float32), 1), 0, 1)[..., None] * (hole > 0.004)[..., None]
    return out * (1 - soft) + blur(out, 3) * soft


def main():
    art = np.asarray(Image.open(DOCS / "sunrise.webp").convert("RGB"), np.float32)
    clock = mask(CLOCK, 1)
    layers = {
        "sky": (without_title(art), None),
        "range": (art, mask(RANGE)),
        "shore": (without_clock(art, clock), mask(SHORE)),
        "clock": (art, clock),
    }
    (DOCS / "layers").mkdir(exist_ok=True)
    for name, (color, alpha) in layers.items():
        color = np.clip(color, 0, 255)
        if alpha is not None:
            color = np.dstack([color, alpha * 255])
        Image.fromarray(color.round().astype(np.uint8)).save(DOCS / "layers" / f"{name}.webp", quality=88, method=6)


if __name__ == "__main__":
    main()
