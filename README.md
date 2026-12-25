
# DataPulse – Intelligent Business Analytics Platform

DataPulse is a Python-based business analytics platform that processes sales data, stores it in PostgreSQL, and presents useful business insights through an interactive Streamlit dashboard.

## Features

- CSV data extraction and processing
- Data cleaning and duplicate removal
- Missing value detection and handling
- ETL pipeline implementation
- PostgreSQL database integration
- Automated CSV-to-PostgreSQL loading
- SQL-based sales and customer analytics
- Interactive Streamlit dashboard
- Revenue and profit visualizations
- Product filtering
- CSV report download

## Technologies Used

- Python
- PostgreSQL
- SQL
- Pandas
- Streamlit
- Plotly
- Git and GitHub

## Project Structure

```text
DataPulse-AI/
│
├── app.py
├── etl_pipeline.py
├── clean_data.py
├── data_quality.py
├── analyze_sales.py
├── create_dataset.py
├── read_dataset.py
├── db_connection.py
├── load_to_postgres.py
├── customer_analytics.py
├── sales_data.csv
├── cleaned_sales_data.csv
├── etl_cleaned_data.csv
├── .gitignore
└── README.md
```

## How to Run

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install the required Python packages.
4. Configure your PostgreSQL database.
5. Create a local `.env` file with your database credentials.
6. Run the ETL pipeline:

```bash
python etl_pipeline.py
```

7. Start the dashboard:

```bash
python -m streamlit run app.py
```

## Neon PostgreSQL

The application accepts either `DATABASE_URL` or the existing `DB_HOST`, `DB_NAME`,
`DB_USER`, `DB_PASSWORD`, and `DB_PORT` variables. Local PostgreSQL remains the
default when `DATABASE_URL` is unset.

For Streamlit Community Cloud, add a secret named `DATABASE_URL` containing the
Neon pooled PostgreSQL connection string. Alternatively, configure a `[postgres]`
section with `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, and `DB_PORT`.
Do not commit real secrets or add `.env` to source control.

Neon recommends using the pooled `-pooler` connection string for the Streamlit
application. Use the direct (non-pooled) connection for schema migrations and
administrative tools.

## Project Purpose

The purpose of DataPulse is to demonstrate practical skills in Python programming, data engineering, SQL, database management, and business analytics.

## Author

Darshan Gowda V
## Dashboard Preview

![DataPulse Dashboard](dashboard.png)