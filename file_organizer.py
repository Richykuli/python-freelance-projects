"""
File Organizer
----------------
Sorts all files in a target folder into subfolders based on file type
(Images, Documents, Videos, Audio, Archives, Code, Others).

Usage:
    python file_organizer.py "/path/to/folder"

If no path is given, it defaults to the current folder.
"""

import os
import shutil
import sys

# Map file extensions to category folder names
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".java", ".cpp"],
}


def get_category(extension: str) -> str:
    """Return the category name for a given file extension, or 'Others'."""
    extension = extension.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def organize_folder(folder_path: str) -> None:
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid folder.")
        return

    moved_count = 0

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip subfolders and the script itself
        if os.path.isdir(file_path):
            continue

        _, extension = os.path.splitext(filename)
        category = get_category(extension)

        category_folder = os.path.join(folder_path, category)
        os.makedirs(category_folder, exist_ok=True)

        destination = os.path.join(category_folder, filename)

        # Avoid overwriting a file with the same name
        if os.path.exists(destination):
            base, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(destination):
                destination = os.path.join(category_folder, f"{base}_{counter}{ext}")
                counter += 1

        shutil.move(file_path, destination)
        print(f"Moved: {filename} -> {category}/")
        moved_count += 1

    print(f"\nDone! Organized {moved_count} file(s) in '{folder_path}'.")


if __name__ == "__main__":
    target_folder = sys.argv[1] if len(sys.argv) > 1 else "."
    organize_folder(target_folder)
