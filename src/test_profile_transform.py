from src.extract import extract_data
from src.clean import clean_data
from src.profile_transform import identify_profile_changes


if __name__ == "__main__":

    # Extract incoming data
    raw_data = extract_data("daily_customers.csv")

    # Clean incoming data
    cleaned_data = clean_data(raw_data)

    # Identify changes
    new_records, updated_records, unchanged_records = (
        identify_profile_changes(cleaned_data)
    )

    print("\n========== CHANGE SUMMARY ==========")
    print("New:", len(new_records))
    print("Updated:", len(updated_records))
    print("Unchanged:", len(unchanged_records))