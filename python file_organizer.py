import os
import shutil

# Define categories based on extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Others": []  # If extension not matched, it goes here
}

def organize_files(source_folder):
    # Create category folders if not exist
    for category in FILE_CATEGORIES.keys():
        folder_path = os.path.join(source_folder, category)
        os.makedirs(folder_path, exist_ok=True)

    # Iterate over files in source folder
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        # Skip if it’s a folder we created
        if os.path.isdir(file_path):
            continue

        # Extract extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                shutil.move(file_path, os.path.join(source_folder, category, filename))
                print(f"Moved {filename} → {category}")
                moved = True
                break

        # If no category matched → move to "Others"
        if not moved:
            shutil.move(file_path, os.path.join(source_folder, "Others", filename))
            print(f"Moved {filename} → Others")

if _name_ == "_main_":
    folder = input("Enter the path of the folder to organize: ")
    if os.path.exists(folder):
        organize_files(folder)
        print("\n✅ Files organized successfully!")
    else:
        print("❌ Folder does not exist!")
