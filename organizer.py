import shutil
from pathlib import Path
import json



downloads = Path.home() / "Downloads"



categories = [
    "Images",
    "Videos",
    "Documents",
    "Archives",
    "Music",
    "Subtitles",
    "Programs",
    "Torrents",
    "DiskImages",
    "Others"
]



def load_custom_categories():

    with open("settings.json", "r") as file:

        settings = json.load(file)

    return list(
        settings["rules"].keys()
    )



def load_custom_rules():

    with open("settings.json", "r") as file:

        settings = json.load(file)

    return settings["rules"]



def create_folders(folder):

    all_categories = categories + load_custom_categories()

    for category in all_categories:
        
        category_folder = Path(folder) / category
        
        category_folder.mkdir(exist_ok=True)

    print("Folders created successfully!")



file_types = {
    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",
    ".heic": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".webm": "Videos",

    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",

    # Music
    ".mp3": "Music",
    ".wav": "Music",
    ".flac": "Music",

    # Linux programs/installers
    ".deb": "Programs",
    ".appimage": "Programs",
    ".sh": "Programs",
    ".jar": "Programs",

    # Torrents
    ".torrent": "Torrents",

    # Subtitles
    ".srt": "Subtitles",

    # Disk images
    ".iso": "DiskImages",
    ".img": "DiskImages"
}



def get_category(item):

    if item.name.endswith(".tar.gz"):
        return "Archives"

    extension = item.suffix.lower()
    
    custom_rules = load_custom_rules()

    for category, rules in custom_rules.items():

        if extension in rules["extensions"]:
            return category

    if extension not in file_types:
        print(f"Unknown extension: {extension}")

    return file_types.get(extension, "Others")
    


def get_destination(item, category, folder):

    with open("settings.json", "r") as file:

        settings = json.load(file)

    custom_destination = (
        settings["rules"]
        .get(category, {})
        .get("destination", "")
    )

    if custom_destination:

        destination_folder = Path(custom_destination)

    else:

        destination_folder = Path(folder) / category

    destination_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    destination = (
        destination_folder / item.name
    )

    if destination.exists():

        counter = 1

        while destination.exists():

            new_name = (
                f"{item.stem} ({counter})"
                f"{item.suffix}"
            )

            destination = (
                destination_folder / new_name
            )

            counter += 1

    return destination



def move_file(item, category, folder):

    destination = get_destination(item, category, folder)

    shutil.move(str(item), str(destination))

    print(f"Moved: {item.name} -> {category}")



def preview_downloads(folder):

    preview_list = []

    for item in Path(folder).iterdir():

        if item.is_dir():
            continue

        if not item.is_file():
            continue

        if item.suffix.lower() in [".crdownload", ".part", ".tmp"]:
            continue

        category = get_category(item)

        preview_list.append(
            (item.name, category)
        )

    return preview_list



def organize_downloads(folder):

    create_folders(folder)

    print(f"Scanning: {folder}\n")
    
    moved_files = 0

    for item in Path(folder).iterdir():

        if item.is_dir():
            if item.name not in categories:
                print(f"Folder found: {item.name}")
            continue

        if not item.is_file():
            continue

        if item.suffix.lower() in [".crdownload", ".part", ".tmp"]:
            print(f"Skipping active download: {item.name}")
            continue

        category = get_category(item)

        move_file(item, category, folder)
        
        moved_files += 1
    
    return moved_files   




        
if __name__ == "__main__":
    organize_downloads(Path.home() / "Downloads")

