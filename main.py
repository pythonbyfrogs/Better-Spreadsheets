from input import import_spreadsheet
from features.data_cleaning.Cleaner import *

# Setup & Start
print("\nHello, welcome to Better Spreadsheets!")
print("What would you like to do with your spreadsheets today?\n")

# Main Menu
print("[1] Clean Spreadsheets")
print("[2] Exit")
print("[3] Help")
op = int(input("Enter your choice: "))

if op == 1:
    file_path = import_spreadsheet()

    if file_path:
        df = load_spreadsheet(file_path)

        if df is not None:
            print(df.copy())

            print("\nMaking major changes...")

            df = trim_whitespace(df)
            df = remove_duplicates(df)
            df = standardize_text(df)
            df = remove_empty_rows(df)
            df = remove_empty_columns(df)
            df = rename_columns(df)

            print("\nCleaning completed!")
            print(df)

            output_path = Path("users/better_spreadsheets") / f"{Path(file_path).stem}_cleaned{Path(file_path).suffix}"
            if output_path.suffix == ".xlsx":
                df.to_excel(output_path, index=False)
            elif output_path.suffix == ".csv":
                df.to_csv(output_path, index=False)
            print(f"\nCleaned spreadsheet saved at: {output_path}")

if op == 2:
    print("Exiting program...")
    exit()

if op == 3:
    print("\nHelp Menu:")
    print("1. Clean Spreadsheets: This option allows you to clean and format your spreadsheets.")
    print("2. Exit: This option exits the program.")
    print("3. Help: This option displays the help menu.\n")
#