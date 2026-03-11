from pathlib import Path
import cv2
import os

image_path = Path("DS_earle/people_dataset/images/000000000810.jpg")
label_path = Path("DS_earle/people_dataset/labels/000000000810.txt")


img = cv2.imread(image_path)
h, w, _ = img.shape


with open(label_path, "r") as f:
    lines = f.readlines()

for line in lines:
    data = line.strip().split()

    cls = int(data[0])
    x_center = float(data[1])
    y_center = float(data[2])
    width = float(data[3])
    height = float(data[4])


    x_center *= w
    y_center *= h
    width *= w
    height *= h

    x1 = int(x_center - width / 2)
    y1 = int(y_center - height / 2)
    x2 = int(x_center + width / 2)
    y2 = int(y_center + height / 2)


    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)


    cv2.putText(img, f"class {cls}", (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)


cv2.imshow("YOLO labels", img)
cv2.waitKey(0)
cv2.destroyAllWindows()