import os
import shutil
import random
from pathlib import Path

# где лежат исходные датасеты
DATASETS = [
    Path("DS_earle\people_dataset"),
    Path("DS_old")
]

OUT = Path("DS")

TRAIN_RATIO = 0.7
VAL_RATIO = 0.2
TEST_RATIO = 0.1


def collect_pairs():

    pairs = []

    for ds in DATASETS:

        img_dir = os.path.join(ds, "images")
        lbl_dir = os.path.join(ds, "labels")

        for file in os.listdir(img_dir):

            if not file.endswith((".jpg", ".png")):
                continue

            img = os.path.join(img_dir, file)
            lbl = os.path.join(lbl_dir, file.replace(".jpg", ".txt").replace(".png", ".txt"))

            if os.path.exists(lbl):
                pairs.append((img, lbl))

    return pairs


def create_structure():

    for part in ["train", "val", "test"]:

        os.makedirs(os.path.join(OUT, "images", part), exist_ok=True)
        os.makedirs(os.path.join(OUT, "labels", part), exist_ok=True)


def split_dataset(pairs):

    random.shuffle(pairs)

    total = len(pairs)

    train_end = int(total * TRAIN_RATIO)
    val_end = train_end + int(total * VAL_RATIO)

    train = pairs[:train_end]
    val = pairs[train_end:val_end]
    test = pairs[val_end:]

    return train, val, test


def save_split(split, name):

    for i, (img, lbl) in enumerate(split):

        new_name = f"{name}_{i:06d}"

        img_out = os.path.join(OUT, "images", name, new_name + ".jpg")
        lbl_out = os.path.join(OUT, "labels", name, new_name + ".txt")

        shutil.copy(img, img_out)
        shutil.copy(lbl, lbl_out)


def main():

    print("Собираю датасет...")

    pairs = collect_pairs()

    print("Всего изображений:", len(pairs))

    create_structure()

    train, val, test = split_dataset(pairs)

    print("train:", len(train))
    print("val:", len(val))
    print("test:", len(test))

    save_split(train, "train")
    save_split(val, "val")
    save_split(test, "test")

    print("ГОТОВО")

if __name__ == "__main__":
    main()