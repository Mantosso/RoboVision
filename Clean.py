import os
import shutil

IMAGES_DIR = r"C:\Users\Samurai\Project\RoboVision\DS\Images"
LABELS_DIR = r"C:\Users\Samurai\Project\RoboVision\DS\Annotations"

OUT_IMAGES = r"C:\Users\Samurai\Project\RoboVision\DS_clean\images"
OUT_LABELS = r"C:\Users\Samurai\Project\RoboVision\DS_clean\labels"

os.makedirs(OUT_IMAGES, exist_ok=True)
os.makedirs(OUT_LABELS, exist_ok=True)

counter = 0

for img_name in os.listdir(IMAGES_DIR):

    if not img_name.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    name = os.path.splitext(img_name)[0]

    label_path = os.path.join(LABELS_DIR, name + ".txt")

    if os.path.exists(label_path):

        counter += 1
        new_name = f"{counter:06d}"

        # копируем изображение
        shutil.copy(
            os.path.join(IMAGES_DIR, img_name),
            os.path.join(OUT_IMAGES, new_name + ".jpg")
        )

        # копируем label
        shutil.copy(
            label_path,
            os.path.join(OUT_LABELS, new_name + ".txt")
        )

print("Перенесено размеченных изображений:", counter)