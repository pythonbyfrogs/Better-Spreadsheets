import pandas as pd
from pathlib import Path
import shutil

# load | returns a copy to dont break original dataframe
def load_spreadsheet(file_path):

    if str(file_path).endswith(".xlsx"):
        df = pd.read_excel(file_path)
    elif str(file_path).endswith(".csv"):
        df = pd.read_csv(file_path)
    else:
        print("Unsupported file format.")
        return None

    return df.copy()

# remove whitespaces
def trim_whitespace(df):
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()
    return df

# clean duplicates
def remove_duplicates(df):
    df = df.drop_duplicates()
    return df

# standardize text
def standardize_text(df):
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.lower()
    return df

# remove empty rows
def remove_empty_rows(df):
    return df.dropna(how="all")

# remove empty columns
def remove_empty_columns(df):
    return df.dropna(axis=1, how="all")

# corrects columns names
def rename_columns(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df

# Checks for missing values
def check_missing_values(df):
    return df.isna().sum()
