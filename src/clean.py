
import pandas as pd


VALID_SEGMENTS = {
    "Enterprise",
    "Small Business",
    "Consumer",
    "Public Sector"
}


def clean_data(df):

    print("\nStarting data cleaning...")

    # Work on a copy of the original data
    df = df.copy()

    original_count = len(df)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    print(
        "Exact duplicate rows removed:",
        original_count - len(df)
    )

    # 2. Remove unnecessary whitespace
    string_columns = [
        "customer_name",
        "country",
        "segment",
        "email"
    ]

    for column in string_columns:
        df[column] = df[column].str.strip()

    # 3. Standardize email addresses
    df["email"] = df["email"].str.lower()

    # Preserve missing emails as NULL
    df["email"] = df["email"].replace("", pd.NA)

    # 4. Standardize country capitalization
    df["country"] = df["country"].str.title()

    # 5. Convert signup_date to datetime
    df["signup_date"] = pd.to_datetime(
        df["signup_date"],
        errors="coerce"
    )

    # 6. Validate required fields
    required_columns = [
        "customer_id",
        "customer_name",
        "country",
        "signup_date",
        "segment"
    ]

    if df[required_columns].isnull().any().any():
        raise ValueError(
            "Required columns contain missing values."
        )

    # 7. Validate customer ID uniqueness
    if df["customer_id"].duplicated().any():
        raise ValueError(
            "Duplicate customer IDs found."
        )

    # 8. Validate customer segments
    invalid_segments = set(df["segment"]) - VALID_SEGMENTS

    if invalid_segments:
        raise ValueError(
            f"Invalid customer segments: {invalid_segments}"
        )

    # 9. Reset index
    df = df.reset_index(drop=True)

    print("Data cleaning completed successfully.")
    print("Original records:", original_count)
    print("Cleaned records:", len(df))
    print("Missing emails retained:", df["email"].isna().sum())

    return df
