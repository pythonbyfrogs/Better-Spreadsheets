from pathlib import Path
import shutil


def import_spreadsheet():
    file_path = input("Please enter the path to your spreadsheet file: ")
    source = Path(file_path).expanduser()

    if not source.is_file():
        print("File not found.")
        return None

    destination_folder = Path("users/spreadsheets")
    destination_folder.mkdir(parents=True, exist_ok=True)
    better_folder = Path("users//better_spreadsheets")
    better_folder.mkdir(parents=True, exist_ok=True)

    destination = destination_folder / source.name
    shutil.copy2(source, destination)

    print(f"Spreadsheet imported successfully: {destination}")
    return destination
    return better_folder
#