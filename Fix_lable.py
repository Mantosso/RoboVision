from pathlib import Path
from PIL import Image

LABELS_DIR = Path("DS_clean/labels")
IMAGES_DIR = Path("DS_clean/images")

for label_file in LABELS_DIR.glob("*.txt"):

    img_file = IMAGES_DIR / (label_file.stem + ".jpg")

    if not img_file.exists():
        continue

    img = Image.open(img_file)
    W, H = img.size

    lines = label_file.read_text().strip().split("\n")

    # первая строка = количество объектов
    lines = lines[1:]

    new_lines = []

    for line in lines:
        cls, x1, y1, x2, y2 = map(float, line.split())

        w = x2 - x1
        h = y2 - y1

        xc = x1 + w/2
        yc = y1 + h/2

        xc /= W
        yc /= H
        w /= W
        h /= H

        new_lines.append(f"{int(cls)} {xc:.6f} {yc:.6f} {w:.6f} {h:.6f}")

    label_file.write_text("\n".join(new_lines))