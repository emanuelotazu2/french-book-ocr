# Step 2: OCR a folder of page images with Tesseract (French by default).
#
# Usage:
#   Rscript scripts/02_ocr.R INPUT_DIR OUTPUT_DIR [LANG]
#
# Writes OUTPUT_DIR/book_text.txt, one block of text per page, in page order.

library(magick)
library(tesseract)

# Sort file names "naturally" so that page 2 comes before page 10
# (plain alphabetical order would put _10 before _2).
natural_order <- function(x) {
  nums <- regmatches(x, gregexpr("[0-9]+", x))
  keys <- lapply(nums, function(n) as.numeric(n))
  max_len <- max(lengths(keys))
  if (max_len == 0) return(order(x))  # names without numbers: plain alphabetical
  mat <- do.call(rbind, lapply(keys, function(k) c(k, rep(0, max_len - length(k)))))
  do.call(order, as.data.frame(mat))
}

process_images <- function(image_dir, output_dir, lang = "fra") {
  dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)

  engine <- tesseract(lang)
  image_paths <- list.files(image_dir, pattern = "\\.png$", full.names = TRUE)
  image_paths <- image_paths[natural_order(basename(image_paths))]

  all_text <- character(0)
  for (img_path in image_paths) {
    page <- image_read(img_path)
    all_text <- c(all_text, ocr(page, engine = engine))
  }

  # useBytes keeps accents and dashes intact whatever the system locale is
  writeLines(enc2utf8(all_text), file.path(output_dir, "book_text.txt"), useBytes = TRUE)
  invisible(all_text)
}

if (sys.nframe() == 0 && !interactive()) {  # only when run as a script, not when sourced
  args <- commandArgs(trailingOnly = TRUE)
  if (length(args) < 2) stop("Usage: Rscript scripts/02_ocr.R INPUT_DIR OUTPUT_DIR [LANG]")
  lang <- if (length(args) >= 3) args[3] else "fra"
  process_images(args[1], args[2], lang)
  cat("OCR finished:", file.path(args[2], "book_text.txt"), "\n")
}
