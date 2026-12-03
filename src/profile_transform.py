import pandas as pd
from sqlalchemy import text

from src.database import engine


def identify_profile_changes(incoming_data):

    query = text("""
        SELECT
            customer_id,
            customer_name,
            country,
            signup_date,
            segment,
            email
        FROM customer_profiles
    """)

    with engine.connect() as connection:
        existing_data = pd.read_sql(query, connection)

    # Compare incoming records with existing database records
    existing_data = existing_data.set_index("customer_id")
    incoming_data = incoming_data.set_index("customer_id")

    # Find new customers
    new_records = incoming_data[
        ~incoming_data.index.isin(existing_data.index)
    ]

    # Find customers that already exist
    common_ids = incoming_data.index.intersection(
        existing_data.index
    )

    existing_common = existing_data.loc[common_ids].copy()
    incoming_common = incoming_data.loc[common_ids].copy()

    # Handle missing emails consistently
    existing_common["email"] = existing_common["email"].fillna("")
    incoming_common["email"] = incoming_common["email"].fillna("")

    # Compare customer attributes
    changed_mask = (
        incoming_common != existing_common
    ).any(axis=1)

    updated_records = incoming_common[changed_mask]
    unchanged_records = incoming_common[~changed_mask]

    # Restore customer_id as a regular column
    new_records = new_records.reset_index()
    updated_records = updated_records.reset_index()
    unchanged_records = unchanged_records.reset_index()

    print("\n========== CHANGE DETECTION ==========")
    print("New records:", len(new_records))
    print("Updated records:", len(updated_records))
    print("Unchanged records:", len(unchanged_records))

    return new_records, updated_records, unchanged_records