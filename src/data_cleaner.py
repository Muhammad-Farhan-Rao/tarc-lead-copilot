import pandas as pd

REQUIRED_COLUMNS = [
    "Company Name",
    "Industry",
    "Contact Role",
    "Website",
    "LinkedIn URL",
    "Reason Relevant",
    "Recommended TARC Service"
]


def clean_data(file_path):
    """
    Reads and cleans a CSV file.
    """

    try:
        print("\nReading CSV file...")

        try:
            df = pd.read_csv(file_path, encoding="utf-8")
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding="cp1252")
        print(df.columns.tolist())

        # Check required columns
        missing_columns = [
            column for column in REQUIRED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:
            print("Missing columns:")
            for column in missing_columns:
                print(f"- {column}")
            return None

        print("CSV loaded successfully.")

        # Count duplicates
        duplicates = df.duplicated().sum()

        # Remove duplicates
        df = df.drop_duplicates()

        print(f"Duplicate rows removed: {duplicates}")

        # Count missing values
        missing_values = df.isnull().sum().sum()

        # Fill missing values
        df = df.fillna("Not Available")

        print(f"Missing values filled: {missing_values}")

        print(f"Final number of records: {len(df)}")

        return df

    except FileNotFoundError:
        print("Error: File not found.")
        return None

    except Exception as e:
        print(f"Unexpected Error: {e}")
        return None