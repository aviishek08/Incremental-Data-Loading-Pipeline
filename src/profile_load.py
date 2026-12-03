import pandas as pd
from sqlalchemy import text
from src.database import engine
from src.extract import extract_data
from src.clean import clean_data


def initial_profile_load():

    # Step 1: Extract raw data
    raw_data = extract_data("customers.csv")

    # Step 2: Clean the data
    cleaned_data = clean_data(raw_data)

    # Step 3: Convert missing values to Python None
    cleaned_data = cleaned_data.astype(object).where(
        pd.notna(cleaned_data),
        None
    )

    # Convert records into dictionaries
    records = cleaned_data.to_dict(orient="records")

    # Step 4: Insert records into PostgreSQL
    insert_query = text("""
        INSERT INTO customer_profiles (
            customer_id,
            customer_name,
            country,
            signup_date,
            segment,
            email
        )
        VALUES (
            :customer_id,
            :customer_name,
            :country,
            :signup_date,
            :segment,
            :email
        )
    """)

    with engine.begin() as connection:
        connection.execute(insert_query, records)

    print("\n========== INITIAL LOAD COMPLETED ==========")
    print("Records inserted:", len(records))


if __name__ == "__main__":
    initial_profile_load()
