from src.extract import extract_data
from src.clean import clean_data


if __name__ == "__main__":

    # Extract raw dataset
    raw_data = extract_data("customers.csv")

    # Clean dataset
    cleaned_data = clean_data(raw_data)

    print("\n========== CLEANED DATA PREVIEW ==========")
    print(cleaned_data.head().to_string(index=False))

    print("\n========== DATA QUALITY CHECK ==========")
    print(cleaned_data.isnull().sum())

    print(
        "\nDuplicate customer IDs:",
        cleaned_data["customer_id"].duplicated().sum()
    )