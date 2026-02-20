path = r"D:\fruit detector\archive (1)"
import os, shutil
import xml.etree.ElementTree as ET
from PIL import Image

CLASSES = ["apple", "banana", "orange"]

SRC_DIR = os.path.join(path, "test_zip", "test")
DST_ROOT = "fruit_yolo"

img_dst = os.path.join(DST_ROOT, "images", "val")
lbl_dst = os.path.join(DST_ROOT, "labels", "val")

os.makedirs(img_dst, exist_ok=True)
os.makedirs(lbl_dst, exist_ok=True)


def convert(xmin, ymin, xmax, ymax, w, h):
    return (
        ((xmin + xmax) / 2) / w,
        ((ymin + ymax) / 2) / h,
        (xmax - xmin) / w,
        (ymax - ymin) / h,
    )


for f in os.listdir(SRC_DIR):
    if not f.endswith(".xml"):
        continue

    xml_path = os.path.join(SRC_DIR, f)
    img_name = f.replace(".xml", ".jpg")
    img_path = os.path.join(SRC_DIR, img_name)

    if not os.path.exists(img_path):
        continue

    w, h = Image.open(img_path).size
    tree = ET.parse(xml_path)
    root = tree.getroot()

    lines = []
    for obj in root.findall("object"):
        name = obj.find("name").text
        if name not in CLASSES:
            continue

        cls = CLASSES.index(name)
        b = obj.find("bndbox")

        x, y, bw, bh = convert(
            float(b.find("xmin").text),
            float(b.find("ymin").text),
            float(b.find("xmax").text),
            float(b.find("ymax").text),
            w,
            h,
        )

        lines.append(f"{cls} {x} {y} {bw} {bh}")

    if lines:
        with open(os.path.join(lbl_dst, img_name.replace(".jpg", ".txt")), "w") as f:
            f.write("\n".join(lines))
        shutil.copy(img_path, os.path.join(img_dst, img_name))

print("Validation set ready")
