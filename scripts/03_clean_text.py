"""Step 3: tidy raw OCR text.

OCR keeps the line breaks of the printed page, which cuts sentences in the
middle. This script joins those broken lines back into paragraphs while
keeping dialogue lines (starting with a dash or a quotation mark, including « ») and
paragraph ends (a line that finishes a sentence) on their own lines.

Usage:
    python scripts/03_clean_text.py book_text.txt cleaned_text.txt
"""
import argparse


def clean_ocr_text(text):
    lines = text.split("\n")
    cleaned_text = []

    for line in lines:
        if not line.strip():
            continue  # blank lines: paragraph breaks are rebuilt from sentence ends
        if line.startswith(("–", "—", "«", '"', "“")):
            cleaned_text.append("\n" + line)  # dialogue starts a new line
        elif cleaned_text and cleaned_text[-1].endswith((".", "!", "?", '"', "”")):
            cleaned_text.append("\n" + line)  # previous sentence ended: new paragraph
        else:
            cleaned_text.append(" " + line)  # merge into the previous line

    return "".join(cleaned_text).strip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("input_file", help="raw OCR text file")
    parser.add_argument("output_file", help="where the cleaned text is written")
    args = parser.parse_args()

    with open(args.input_file, "r", encoding="utf-8") as f:
        text = f.read()
    with open(args.output_file, "w", encoding="utf-8") as f:
        f.write(clean_ocr_text(text))
    print(f"Text cleaned and saved to {args.output_file}")
