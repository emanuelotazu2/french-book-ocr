"""Step 1: split scans of double pages (a book opened flat) into single pages.

Each image is cut down the middle: <name>_left.png and <name>_right.png.

Usage:
    python scripts/01_split_pages.py INPUT_DIR OUTPUT_DIR
"""
import argparse
import os

from PIL import Image


def split_pages(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    count = 0
    for file_name in sorted(os.listdir(input_dir)):
        if not file_name.lower().endswith(".png"):
            continue
        img = Image.open(os.path.join(input_dir, file_name))
        width, height = img.size

        left_page = img.crop((0, 0, width // 2, height))
        right_page = img.crop((width // 2, 0, width, height))

        base_name = os.path.splitext(file_name)[0]
        left_page.save(os.path.join(output_dir, f"{base_name}_left.png"))
        right_page.save(os.path.join(output_dir, f"{base_name}_right.png"))
        count += 1
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("input_dir", help="folder with double-page PNG scans")
    parser.add_argument("output_dir", help="folder where single pages are written")
    args = parser.parse_args()
    n = split_pages(args.input_dir, args.output_dir)
    print(f"Split {n} double-page images into {n * 2} pages.")
