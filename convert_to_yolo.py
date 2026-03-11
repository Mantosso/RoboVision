import json
import os
import shutil
from collections import defaultdict

BASE = r"C:\Users\Samurai\Project\RoboVision\DS_earle"

ANN_FILES = [
    BASE + r"\annotations\instances_train2017.json",
    BASE + r"\annotations\instances_val2017.json"
]

IMG_FOLDERS = [
    BASE + r"\train2017",
    BASE + r"\val2017"
]

OUT_IMAGES = BASE + r"\people_dataset\images"
OUT_LABELS = BASE + r"\people_dataset\labels"

os.makedirs(OUT_IMAGES, exist_ok=True)
os.makedirs(OUT_LABELS, exist_ok=True)


for ann_file, img_folder in zip(ANN_FILES, IMG_FOLDERS):

    print("Читаем:", ann_file)

    with open(ann_file) as f:
        data = json.load(f)

    images = {img["id"]: img for img in data["images"]}

    labels = defaultdict(list)

    for ann in data["annotations"]:

        if ann["category_id"] != 1:
            continue

        img = images[ann["image_id"]]

        w = img["width"]
        h = img["height"]

        x, y, bw, bh = ann["bbox"]

        xc = (x + bw/2) / w
        yc = (y + bh/2) / h
        bw /= w
        bh /= h

        labels[img["file_name"]].append(
            f"0 {xc} {yc} {bw} {bh}"
        )

    print("Изображений с людьми:", len(labels))

    for file_name, lines in labels.items():

        src_img = os.path.join(img_folder, file_name)
        dst_img = os.path.join(OUT_IMAGES, file_name)

        shutil.copy(src_img, dst_img)

        label_file = os.path.join(
            OUT_LABELS,
            file_name.replace(".jpg", ".txt")
        )

        with open(label_file, "w") as f:
            f.write("\n".join(lines))


print("Газ дальше")