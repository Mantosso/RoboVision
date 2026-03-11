from pathlib import Path

LABELS_DIR = Path("DS/Annotations")

for file in LABELS_DIR.iterdir():

    if file.name.endswith(".jpg.txt"):
        new_name = file.name.replace(".jpg.txt", ".txt")
        new_file = file.with_name(new_name)

        file.rename(new_file)

print("Готово")