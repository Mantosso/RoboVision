from pathlib import Path
from PIL import Image
from collections import Counter

DATASET_ROOT = Path("DS")

SPLITS = ["train", "val", "test"]

IMG_EXTS = {".jpg", ".jpeg", ".png"}

class_counter = Counter()
total_objects = 0

missing_labels = []
missing_images = []
empty_labels = []
bad_format = []
bad_bbox = []
broken_images = []

for split in SPLITS:

    print(f"\n--- Проверка {split} ---")

    images_dir = DATASET_ROOT / "images" / split
    labels_dir = DATASET_ROOT / "labels" / split

    for img_path in images_dir.glob("*"):

        if img_path.suffix.lower() not in IMG_EXTS:
            continue

        label_path = labels_dir / f"{img_path.stem}.txt"

        if not label_path.exists():
            missing_labels.append(str(img_path))
            continue

        try:
            img = Image.open(img_path)
            img.verify()
        except:
            broken_images.append(str(img_path))
            continue

        with open(label_path, "r") as f:
            lines = f.readlines()

        if len(lines) == 0:
            empty_labels.append(str(label_path))
            continue

        for line in lines:

            parts = line.strip().split()

            if len(parts) != 5:
                bad_format.append(str(label_path))
                continue

            try:
                cls = int(parts[0])
                x, y, w, h = map(float, parts[1:])
            except:
                bad_format.append(str(label_path))
                continue

            if not (0 <= x <= 1 and 0 <= y <= 1 and 0 < w <= 1 and 0 < h <= 1):
                bad_bbox.append(str(label_path))

            class_counter[cls] += 1
            total_objects += 1

    for label_path in labels_dir.glob("*.txt"):

        img_found = False

        for ext in IMG_EXTS:
            if (images_dir / f"{label_path.stem}{ext}").exists():
                img_found = True
                break

        if not img_found:
            missing_images.append(str(label_path))


print("СТАТИСТИКА")

print("Всего объектов:", total_objects)
print("Количество классов:", len(class_counter))
print()

print("Объекты по классам:")

for cls, count in sorted(class_counter.items()):
    print(f"class {cls}: {count}")

print("ПРОБЛЕМЫ")

print("Изображения без label:", len(missing_labels))
print("Label без изображения:", len(missing_images))
print("Пустые label:", len(empty_labels))
print("Ошибки формата:", len(bad_format))
print("Неверные bbox:", len(bad_bbox))
print("Битые изображения:", len(broken_images))

print("ПРИМЕРЫ")

print("missing labels:", missing_labels[:5])
print("missing images:", missing_images[:5])
print("bad format:", bad_format[:5])
print("bad bbox:", bad_bbox[:5])
print("broken images:", broken_images[:5])

print("ПРОВЕРКА ЗАВЕРШЕНА")