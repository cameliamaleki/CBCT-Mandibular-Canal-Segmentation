from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
import SimpleITK as sitk


# Common medical image file formats
extension = [
    ".mha", ".nii", ".nii.gz", ".nrrd",]


# Check if a file is a medical image based on its extension
def is_medical_image(path: Path) -> bool:
    path_str = str(path).lower()
    return any(path_str.endswith(ext) for ext in extension)


# Search a folder and return all medical image files inside it
def find_medical_images(root_dir: str | Path) -> List[Path]:
    root_dir = Path(root_dir)

    if not root_dir.exists():
        raise FileNotFoundError(f"Folder does not exist: {root_dir}")

    image_files = []

    for path in root_dir.rglob("*"):
        if path.is_file() and is_medical_image(path):
            image_files.append(path)

    return sorted(image_files)


# Read a medical image with SimpleITK and return the image array plus useful metadata
def read_medical_image(path: str | Path) -> Tuple[np.ndarray, Dict]:
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")

    image = sitk.ReadImage(str(path))
    image_array = sitk.GetArrayFromImage(image)

    metadata = {
        "path": str(path),
        "shape_zyx": image_array.shape,
        "spacing_xyz": image.GetSpacing(),
        "origin_xyz": image.GetOrigin(),
        "direction": image.GetDirection(),
        "sitk_size_xyz": image.GetSize(),
        "dtype": str(image_array.dtype),
        "min": float(np.min(image_array)),
        "max": float(np.max(image_array)),
        "mean": float(np.mean(image_array)),
    }

    return image_array, metadata


# Normalize one 2D slice to values between 0 and 1 for visualization
def normalize_for_display(
    slice_2d: np.ndarray,
    lower_percentile: float = 1,
    upper_percentile: float = 99,
) -> np.ndarray:
    slice_2d = slice_2d.astype(np.float32)

    low = np.percentile(slice_2d, lower_percentile)
    high = np.percentile(slice_2d, upper_percentile)

    if high <= low:
        return np.zeros_like(slice_2d, dtype=np.float32)

    slice_2d = np.clip(slice_2d, low, high)
    slice_2d = (slice_2d - low) / (high - low)

    return slice_2d


# Count how many pixels or voxels belong to each label in a segmentation mask
def get_unique_labels(label_array: np.ndarray) -> Dict[int, int]:
    labels, counts = np.unique(label_array, return_counts=True)

    label_counts = {}

    for label, count in zip(labels, counts):
        label_counts[int(label)] = int(count)

    return label_counts


# Find a middle slice where a specific label exists
def find_middle_slice_with_label(
    label_array: np.ndarray,
    label_id: int,
) -> Optional[int]:
    mask = label_array == label_id

    z_indices = np.where(mask.any(axis=(1, 2)))[0]

    if len(z_indices) == 0:
        return None

    middle_index = len(z_indices) // 2
    return int(z_indices[middle_index])


# Create a 2D bounding box around a binary mask
def get_bbox_2d(mask_2d: np.ndarray) -> Optional[Tuple[int, int, int, int]]:
    ys, xs = np.where(mask_2d > 0)

    if len(xs) == 0 or len(ys) == 0:
        return None

    x_min = int(xs.min())
    x_max = int(xs.max())
    y_min = int(ys.min())
    y_max = int(ys.max())

    return x_min, y_min, x_max, y_max