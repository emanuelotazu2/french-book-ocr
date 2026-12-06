# French Book OCR: from a physical book to clean digital text

A small, reusable pipeline that turns scans of a printed French-language book into
plain text: split double-page scans into single pages, run OCR with Tesseract, and tidy
the result so sentences and dialogue read as they do in the book.

I built it during the 2024-25 academic year as a **DLA Assistant at the Digital Liberal
Arts Lab (DLA), Macalester College**. The book itself is copyrighted, so **no scans and no
extracted text are included**; this repository contains only the code and a synthetic
example.

## What I did

- **Scanned the physical book by hand**, page by page.
- **Wrote the code** for the three steps below (Python and R).
- **Proofread the OCR output by hand** against the physical book to check that the text was correct.

The work was done on my own.

## Pipeline

| Step | Script | What it does |
|------|--------|--------------|
| 1 | `scripts/01_split_pages.py` | Cuts each double-page scan down the middle into a left and a right page |
| 2 | `scripts/02_ocr.R` | Runs Tesseract OCR (French by default) on a folder of page images, in page order, and writes one text file |
| 3 | `scripts/03_clean_text.py` | Joins the lines OCR cuts at the end of each printed line into paragraphs, keeping dialogue lines separate |

Page order matters: file names such as `0081_001_10.png` and `0081_001_2.png` are sorted
numerically, so page 2 comes before page 10.

## Try it with the synthetic example

`example/double_page.png` is a made-up two-page spread (invented text, not from the book).

```bash
pip install pillow
python scripts/01_split_pages.py example pages
Rscript scripts/02_ocr.R pages ocr fra
python scripts/03_clean_text.py ocr/book_text.txt cleaned_text.txt
```

`example/ocr_raw.txt` is what step 2 produces and `example/ocr_clean.txt` is the result of
step 3: the raw version keeps the printed line breaks, the clean one has paragraphs and
dialogue lines.

## Requirements

- [Tesseract](https://tesseract-ocr.github.io/) with the French language data (`fra`)
- R with the `magick` and `tesseract` packages
- Python 3 with `pillow`

## On your own book

Put your scans under `data/` (it is git-ignored) and point the scripts at it. Scans and OCR
output of copyrighted books should stay out of version control.

## Limits

- Splitting assumes the spine is exactly in the middle of the image.
- OCR is never perfect; a manual read-through against the printed pages is still needed.
- The cleaning step relies on punctuation, so it can merge or split paragraphs wrongly
  when a line ends mid-sentence with a full stop (for example an abbreviation).

## License

Code released under the [MIT License](LICENSE). The licence does not cover any book or text
processed with it.
