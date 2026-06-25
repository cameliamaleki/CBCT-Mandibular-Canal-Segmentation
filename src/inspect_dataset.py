from pathlib import Path

RAW_DIR = Path("data/raw")


def main():
    print("=" * 60)
    print("ToothFairy2 Dataset Inspection")
    print("=" * 60)

    print("\nRaw dataset folder:")
    print(RAW_DIR.resolve())

    if not RAW_DIR.exists():
        print("\nERROR: data/raw folder does not exist.")
        return

    all_items = list(RAW_DIR.rglob("*"))
    files = [p for p in all_items if p.is_file()]
    folders = [p for p in all_items if p.is_dir()]

    print(f"\nTotal folders: {len(folders)}")
    print(f"Total files: {len(files)}")

    print("\nFirst 50 files/folders:")
    for path in all_items[:50]:
        print(path)

    print("\nFile extensions:")
    extensions = {}
    for path in files:
        ext = "".join(path.suffixes)
        extensions[ext] = extensions.get(ext, 0) + 1

    for ext, count in sorted(extensions.items()):
        print(f"{ext}: {count}")

    print("\nTop-level items inside data/raw:")
    for item in RAW_DIR.iterdir():
        print(item)


if __name__ == "__main__":
    main()