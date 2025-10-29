import pandas as pd
import os

def transform_mental_health_data():
    """Transform the mental health/social media CSV ingested in the raw file."""

    # Define paths
    base_dir = os.path.dirname(os.path.dirname(__file__))
    raw_path = os.path.join(base_dir, "data", "raw", "mental_health.csv")
    processed_path = os.path.join(base_dir, "data", "processed")

    # Load dataset into dataframe
    df = pd.read_csv(raw_path)
    print("Raw data loaded successfully")

    # Transform the dataframe (e.g., removing the User_ID column)
    if "User_ID" in df.columns:
        df = df.drop(columns=["User_ID"])

    # Clean column names: remove whitespaces, replace with underscores, make lowercase
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Create total healthy balance column
    healthy_life_rate_cols = ["sleep_quality(1-10)", "days_without_social_media", "exercise_frequency(week)"]
    df["healthy_life_rate_total"] = df[healthy_life_rate_cols].sum(axis=1, skipna=True)

    # Save the cleaned CSV file
    processed_file_path = os.path.join(processed_path, "cleaned_mental_health.csv")
    df.to_csv(processed_file_path, index=False)

    print(f"Our cleaned dataset has been saved: {processed_file_path}")
    print(df.head())

    return df


if __name__ == "__main__":
    transform_mental_health_data()

