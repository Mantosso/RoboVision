from pathlib import Path

LABELS_DIR = Path("DS_clean/labels")

edited = 0

for file in LABELS_DIR.glob("*.txt"):

    lines = file.read_text().strip().split("\n")

    new_lines = []

    for line in lines:

        parts = line.split()

        if len(parts) != 5:
            continue

        # заменяем класс на 0
        parts[0] = "0"

        new_lines.append(" ".join(parts))

    file.write_text("\n".join(new_lines))

    edited += 1

print("Обработано файлов:", edited)