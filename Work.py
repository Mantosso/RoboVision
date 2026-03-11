from pathlib import Path

LABEL_DIR = Path("DS/labels")

fixed = 0

for txt in LABEL_DIR.rglob("*.txt"):

    lines_fixed = []

    with open(txt, "r") as f:
        lines = f.readlines()

    for line in lines:

        parts = line.strip().split()

        if len(parts) != 5:
            continue

        cls = parts[0]
        x, y, w, h = map(float, parts[1:])

        x = max(0, min(1, x))
        y = max(0, min(1, y))
        w = max(0.0001, min(1, w))
        h = max(0.0001, min(1, h))

        lines_fixed.append(f"{cls} {x} {y} {w} {h}\n")

    with open(txt, "w") as f:
        f.writelines(lines_fixed)

    fixed += 1

print("Исправлено файлов:", fixed)