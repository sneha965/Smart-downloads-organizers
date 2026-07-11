import os
import shutil

# Path of your Downloads folder
downloads_folder = r"C:\Users\downloads"

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"],
}

# Create folders if they don't exist
for folder in file_types.keys():
    folder_path = os.path.join(downloads_folder, folder)

    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# Organize files
for file in os.listdir(downloads_folder):

    file_path = os.path.join(downloads_folder, file)

    # Ignore folders
    if os.path.isdir(file_path):
        continue

    extension = os.path.splitext(file)[1].lower()

    moved = False

    for folder, extensions in file_types.items():

        if extension in extensions:

            destination = os.path.join(downloads_folder, folder, file)

            shutil.move(file_path, destination)

            print(f"{file} moved to {folder}")

            moved = True

            break

    if not moved:
        print(f"{file} has no matching folder")