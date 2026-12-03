# Incremental Data Loading Pipeline

A Python-based data engineering project that extracts customer data from CSV files, cleans and validates records, detects new and updated customer profiles, and incrementally loads changes into a PostgreSQL database.

## Project Overview

This project demonstrates a basic incremental ETL (Extract, Transform, Load) pipeline.

Instead of reloading the entire dataset every time, the pipeline compares incoming customer records with existing database records and processes only new or modified records.

It also maintains an execution log to track pipeline runs and their results.

## Technologies Used

- **Python** – Pipeline development
- **Pandas** – Data extraction, cleaning and transformation
- **PostgreSQL** – Database storage
- **SQLAlchemy** – Database connectivity and SQL execution
- **psycopg2** – PostgreSQL database driver
- **python-dotenv** – Environment variable management
- **SQL** – Table creation and incremental UPSERT operations
- **Git** – Version control

## Project Structure

```text
incremental-data-loading-pipeline/
│
├── data/
│   ├── customers.csv
│   └── daily_customers.csv
│
├── sql/
│   └── create_tables.sql
│
├── src/
│   ├── __init__.py
│   ├── clean.py
│   ├── database.py
│   ├── extract.py
│   ├── inspect_data.py
│   ├── profile_load.py
│   ├── profile_transform.py
│   ├── profile_incremental_load.py
│   ├── test_clean.py
│   └── test_profile_transform.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Pipeline Workflow

1. **Extract:** Read customer records from CSV files using Pandas.
2. **Clean:** Remove duplicate rows, standardize values, convert dates and validate required fields.
3. **Compare:** Compare incoming records against existing PostgreSQL records.
4. **Identify Changes:** Categorize records as new, updated or unchanged.
5. **Load:** Insert new records and update modified records using PostgreSQL UPSERT.
6. **Log:** Record execution details, processed records and pipeline status in PostgreSQL.

## Database Tables

### customer_profiles

Stores customer information.

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| customer_name | Customer name |
| country | Customer country |
| signup_date | Customer signup date |
| segment | Customer business segment |
| email | Customer email address |
| loaded_at | Last successful insert or update timestamp |

### pipeline_logs

Stores pipeline execution history.

| Column | Description |
|---|---|
| log_id | Unique execution log identifier |
| execution_time | Execution timestamp |
| records_processed | Number of incoming records |
| records_inserted | Number of new records |
| records_updated | Number of updated records |
| execution_status | SUCCESS or FAILED |
| error_message | Error details if execution fails |

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/aviishek08/Incremental-Data-Loading-Pipeline.git
cd Incremental-Data-Loading-Pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Update the database credentials:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=incremental_pipeline
```

### 5. Create the PostgreSQL database

Create a PostgreSQL database named:

```sql
CREATE DATABASE incremental_pipeline;
```

Connect to the database and execute the SQL statements in:

```text
sql/create_tables.sql
```

### 6. Test the database connection

```bash
python -m src.database
```

### 7. Run the initial data load

```bash
python -m src.profile_load
```

This loads the cleaned customer dataset into the `customer_profiles` table.

**Note:** Run the initial load only once on an empty customer table.

### 8. Run the incremental pipeline

```bash
python -m src.profile_incremental_load
```

This processes incoming records from `data/daily_customers.csv`, identifies changes and loads only new or updated records.

## Testing

Run the data-cleaning test:

```bash
python -m src.test_clean
```

Run the change-detection test:

```bash
python -m src.test_profile_transform
```

## Key Features

- CSV-based data extraction
- Data cleaning and validation
- Duplicate record handling
- Missing-value handling
- New and updated record detection
- Incremental database loading
- PostgreSQL UPSERT using `ON CONFLICT`
- Idempotent processing
- Database-based execution logging
- Environment-based database configuration

## Future Improvements

- Automate daily data ingestion.
- Integrate an external data source or API.
- Implement automated scheduling.
- Add more comprehensive automated tests.
- Introduce monitoring and alerting.