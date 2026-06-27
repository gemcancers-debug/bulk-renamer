#!/usr/bin/env python3
"""
Bulk File Renamer - Professional CLI Tool
Developed by Hamed Farifteh
"""

import os
import argparse
from pathlib import Path

def rename_files(folder, prefix="", suffix="", replace_from="", replace_to="", add_number=False, new_ext="", recursive=False, dry_run=True):
    folder_path = Path(folder).resolve()
    
    if not folder_path.exists():
        print(f"Error: Folder '{folder}' does not exist.")
        return

    # Get files
    if recursive:
        files = list(folder_path.rglob('*'))
    else:
        files = list(folder_path.iterdir())

    files = [f for f in files if f.is_file()]

    if not files:
        print("No files found.")
        return

    print(f"\nFound {len(files)} file(s) in: {folder_path}")
    print("-" * 60)

    renamed_count = 0

    for index, file in enumerate(files, 1):
        old_name = file.name
        new_name = old_name

        # Apply prefix
        if prefix:
            new_name = prefix + new_name

        # Apply suffix (before extension)
        if suffix:
            stem, ext = os.path.splitext(new_name)
            new_name = stem + suffix + ext

        # Replace text
        if replace_from and replace_to:
            new_name = new_name.replace(replace_from, replace_to)

        # Add numbering
        if add_number:
            stem, ext = os.path.splitext(new_name)
            new_name = f"{stem}_{index:03d}{ext}"

        # Change extension
        if new_ext:
            if not new_ext.startswith('.'):
                new_ext = '.' + new_ext
            stem, _ = os.path.splitext(new_name)
            new_name = stem + new_ext

        new_path = file.parent / new_name

        if dry_run:
            print(f"[PREVIEW] {old_name}  -->  {new_name}")
        else:
            try:
                file.rename(new_path)
                print(f"[RENAMED] {old_name}  -->  {new_name}")
                renamed_count += 1
            except Exception as e:
                print(f"[ERROR] Could not rename {old_name}: {e}")

    if not dry_run:
        print(f"\n✅ Successfully renamed {renamed_count} file(s).")
    else:
        print("\n⚠️  This was a DRY RUN. No files were actually renamed.")
        print("Remove --dry-run to apply changes.")


def main():
    parser = argparse.ArgumentParser(description="Bulk File Renamer by Hamed Farifteh")
    parser.add_argument("--folder", required=True, help="Target folder path")
    parser.add_argument("--prefix", default="", help="Add prefix to filenames")
    parser.add_argument("--suffix", default="", help="Add suffix to filenames")
    parser.add_argument("--replace", nargs=2, metavar=("FROM", "TO"), help="Replace text in filenames")
    parser.add_argument("--number", action="store_true", help="Add sequential numbering")
    parser.add_argument("--ext", default="", help="Change file extension (e.g. .jpg)")
    parser.add_argument("--recursive", action="store_true", help="Include subfolders")
    parser.add_argument("--dry-run", action="store_true", default=True, help="Preview changes without renaming")

    args = parser.parse_args()

    replace_from, replace_to = "", ""
    if args.replace:
        replace_from, replace_to = args.replace

    rename_files(
        folder=args.folder,
        prefix=args.prefix,
        suffix=args.suffix,
        replace_from=replace_from,
        replace_to=replace_to,
        add_number=args.number,
        new_ext=args.ext,
        recursive=args.recursive,
        dry_run=args.dry_run
    )

if __name__ == "__main__":
    main()