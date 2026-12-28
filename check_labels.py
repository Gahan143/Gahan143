# /// script
# requires-python = ">=3.10"
# dependencies = ["pyarrow>=16"]
# ///
"""Run with `uv run check_labels.py` to check the public NyayaLM corpus."""

from collections import Counter
from io import BytesIO
from urllib.request import urlopen

import pyarrow.parquet as parquet


# Pin the snapshot so the row numbers stay meaningful after a new release.
REVISION = "0f9227b1a3d9b95bfa8e80d9355688a72966b665"
URL = (
    "https://huggingface.co/datasets/gahann/Nepali_law_articles_corpus/"
    f"resolve/{REVISION}/data/train-00000-of-00001.parquet"
)


def main():
    with urlopen(URL, timeout=60) as response:
        data = BytesIO(response.read())
    articles = parquet.read_table(data, columns=["language", "text", "title"])
    labels = Counter(articles["language"].to_pylist())
    print(f"{articles.num_rows} articles. Labels: {dict(labels)}")

    # A letter in this block is only a clue. Several languages use Devanagari.
    for number, row in enumerate(articles.to_pylist(), start=1):
        if row["language"] != "ne-en":
            continue
        block = Counter(c for c in row["text"] if "\u0900" <= c <= "\u097f")
        if any(c.isalpha() for c in block):
            continue
        bengali_letters = sum(
            c.isalpha() for c in row["text"] if "\u0980" <= c <= "\u09ff"
        )
        print(f"\nArticle {number}: {row['title']}")
        print("Devanagari block:", {f"U+{ord(c):04X}": n for c, n in block.items()})
        print("Bengali block letters:", bengali_letters)


if __name__ == "__main__":
    main()
