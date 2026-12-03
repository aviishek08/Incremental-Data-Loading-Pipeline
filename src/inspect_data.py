import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "customers.csv")

# inspect duplicate customer IDs
print("\n========== DUPLICATE CUSTOMER IDs ==========")

duplicate_ids = df[
    df["customer_id"].duplicated(keep=False)
].sort_values("customer_id")

print(duplicate_ids.to_string(index=False))


# Inspect duplicate emails
print("\n========== DUPLICATE EMAILS ==========")

duplicate_emails = df[
    df["email"].notna() &
    df["email"].duplicated(keep=False)
].sort_values("email")

print(duplicate_emails.to_string(index=False))


# inspect missing emails
print("\n========== MISSING EMAILS ==========")

missing_emails = df[df["email"].isna()]

print(missing_emails.to_string(index=False))


# inspect invalid signup dates
print("\n========== INVALID SIGNUP DATES ==========")

parsed_dates = pd.to_datetime(
    df["signup_date"],
    errors="coerce"
)

invalid_dates = df[parsed_dates.isna()]

print(invalid_dates.to_string(index=False))
print("Invalid date count:", len(invalid_dates))