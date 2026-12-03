import pandas as pd
from sqlalchemy import text

from src.database import engine
from src.extract import extract_data
from src.clean import clean_data
from src.profile_transform import identify_profile_changes


def run_incremental_load():

    records_processed = 0
    records_inserted = 0
    records_updated = 0

    try:
        print("\n========== INCREMENTAL LOAD STARTED ==========\n")

        # Step 1: Extract data
        raw_data = extract_data("daily_customers.csv")
        records_processed = len(raw_data)

        # Step 2: Clean data
        cleaned_data = clean_data(raw_data)

        # Step 3: Identify changes
        new_records, updated_records, unchanged_records = (
            identify_profile_changes(cleaned_data)
        )

        records_inserted = len(new_records)
        records_updated = len(updated_records)

        # Step 4: Combine new and updated records
        changed_records = pd.concat(
            [new_records, updated_records],
            ignore_index=True
        )

        # Step 5: Load changed records
        if not changed_records.empty:

            changed_records = changed_records.astype(object).where(
                pd.notna(changed_records),
                None
            )

            records = changed_records.to_dict(orient="records")

            upsert_query = text("""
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
                ON CONFLICT (customer_id)
                DO UPDATE SET
                    customer_name = EXCLUDED.customer_name,
                    country = EXCLUDED.country,
                    signup_date = EXCLUDED.signup_date,
                    segment = EXCLUDED.segment,
                    email = EXCLUDED.email,
                    loaded_at = CURRENT_TIMESTAMP
            """)

            with engine.begin() as connection:
                connection.execute(upsert_query, records)

        else:
            print("\nNo new or updated records to load.")

        # Step 6: Record successful execution
        with engine.begin() as connection:
            connection.execute(
                text("""
                    INSERT INTO pipeline_logs (
                        records_processed,
                        records_inserted,
                        records_updated,
                        execution_status
                    )
                    VALUES (
                        :processed,
                        :inserted,
                        :updated,
                        :status
                    )
                """),
                {
                    "processed": records_processed,
                    "inserted": records_inserted,
                    "updated": records_updated,
                    "status": "SUCCESS"
                }
            )

        print("\n========== INCREMENTAL LOAD COMPLETED ==========")
        print("Records processed:", records_processed)
        print("New records inserted:", records_inserted)
        print("Existing records updated:", records_updated)
        print("Unchanged records skipped:", len(unchanged_records))
        print("Status: SUCCESS")

    except Exception as error:

        # Record failed execution
        with engine.begin() as connection:
            connection.execute(
                text("""
                    INSERT INTO pipeline_logs (
                        records_processed,
                        records_inserted,
                        records_updated,
                        execution_status,
                        error_message
                    )
                    VALUES (
                        :processed,
                        :inserted,
                        :updated,
                        :status,
                        :error
                    )
                """),
                {
                    "processed": records_processed,
                    "inserted": records_inserted,
                    "updated": records_updated,
                    "status": "FAILED",
                    "error": str(error)
                }
            )

        print("\n========== INCREMENTAL LOAD FAILED ==========")
        print("Error:", error)
        raise


if __name__ == "__main__":
    run_incremental_load()
