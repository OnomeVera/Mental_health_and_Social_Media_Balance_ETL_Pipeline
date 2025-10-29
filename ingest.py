import pandas as pd
import os
import shutil  # for copying files

def extract_data():
    """Extract raw mental health data from a local file and copy to project data/raw"""

    # Path to your local dataset
    local_file = r"C:\Users\User\Desktop\Volts\week_4\week_4_mini_project\mental_health.csv"

    # Create destination folder inside your project if not existing
    raw_folder = os.path.join("data", "raw")
    os.makedirs(raw_folder, exist_ok=True)  # ensures data/raw exists

    # Destination path
    dest_path = os.path.join(raw_folder, "mental_health.csv")

    # Copy file to data/raw
    shutil.copy(local_file, dest_path)
    print(f" File copied successfully to: {dest_path}")

    #  Load data into pandas
    df = pd.read_csv(dest_path)
    print(f" Extracted {df.shape[0]} rows and {df.shape[1]} columns successfully!")
    print(" Sample data:")
    print(df.head())

    return df, dest_path


if __name__ == "__main__":
    extract_data()
