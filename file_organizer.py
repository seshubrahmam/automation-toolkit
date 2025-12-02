import os
import shutil

def organize_files(folder):
    extensions = {
        "Documents": [".pdf", ".docx", ".txt"],
        "Images": [".png", ".jpg", ".jpeg"],
        "Presentations": [".pptx", ".ppt"],
        "Logs": [".log"]
    }

    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if os.path.isfile(filepath):
            ext = os.path.splitext(filename)[1].lower()
            for category, exts in extensions.items():
                if ext in exts:
                    dest_folder = os.path.join(folder, category)
                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(filepath, os.path.join(dest_folder, filename))
                    break

if __name__ == "__main__":
    print("Organizes files into folders by file type.")