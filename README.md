# Bulk File Renamer

A powerful and safe command-line tool to rename multiple files at once.

**Developed by Hamed Farifteh**

## Features
- Add prefix or suffix to filenames
- Replace text in filenames
- Add numbering (001, 002, ...)
- Change file extension
- Dry-run mode (preview before applying)
- Recursive mode (include subfolders)

## Installation
```bash
pip install -r requirements.txt
```

## Usage Examples

```bash
# Preview changes (recommended first)
python bulk_renamer.py --folder ./downloads --prefix "Project_" --dry-run

# Add prefix
python bulk_renamer.py --folder ./photos --prefix "Vacation_2026_"

# Replace text
python bulk_renamer.py --folder ./docs --replace "old" "new"

# Add numbering
python bulk_renamer.py --folder ./files --number
```