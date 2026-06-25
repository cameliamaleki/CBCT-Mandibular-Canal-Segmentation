from pathlib import Path

import pandas as pd

from helper_functions import (
    find_medical_images,
    read_medical_image,
    get_unique_labels,
)


RAW_DIR = Path("data/raw")
OUTPUT_FILE = Path("results/metrics/medical_files_summary.csv")


# Check if a file probably contains segmentation labels.
def is_probably_label_file(file_path):
    file_text = str(file_path).lower()

    label_words = [
        "label",
        "labels",
        "mask",
        "seg",
        "annotation",
    ]

    for word in label_words:
        if word in file_text:
            return True

    return False


# Summarize one medical image file.
def summarize_one_file(file_path):
    image_array, image_info = read_medical_image(file_path)

    row = {
        "path": str(file_path),
        "filename": file_path.name,
        "shape_zyx": image_info["shape_zyx"],
        "spacing_xyz": image_info["spacing_xyz"],
        "dtype": image_info["dtype"],
        "min": image_info["min"],
        "max": image_info["max"],
        "mean": image_info["mean"],
        "unique_labels": "",
    }

    if is_probably_label_file(file_path):
        label_counts = get_unique_labels(image_array)
        row["unique_labels"] = str(label_counts)

    return row


# Create a CSV summary of the dataset files.
def main():
    print("=" * 70)
    print("Medical Files Summary")
    print("=" * 70)

    if not RAW_DIR.exists():
        print(f"Raw data folder does not exist: {RAW_DIR}")
        return

    medical_files = find_medical_images(RAW_DIR)

    if len(medical_files) == 0:
        print(f"No medical image files found inside: {RAW_DIR.resolve()}")
        print("This is okay if the dataset is still downloading.")
        return

    print(f"Found {len(medical_files)} medical image files.")

    rows = []

    for index, file_path in enumerate(medical_files):
        print(f"[{index + 1}/{len(medical_files)}] Reading: {file_path}")

        try:
            row = summarize_one_file(file_path)
            rows.append(row)

        except Exception as error:
            rows.append({
                "path": str(file_path),
                "filename": file_path.name,
                "error": str(error),
            })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    summary_table = pd.DataFrame(rows)
    summary_table.to_csv(OUTPUT_FILE, index=False)

    print("\nSaved summary file:")
    print(OUTPUT_FILE.resolve())

    print("\nFirst rows:")
    print(summary_table.head())


if __name__ == "__main__":
    main()