# Nova Retail Group: On-Premise Data Platform

A local, on-premise batch ETL platform for Nova Retail Group built with
**Docker, PostgreSQL, PySpark**, and **Task Scheduler** automation.
It implements a **Medallion Architecture** (Bronze → Silver → Gold) and loads
analytics-ready data into a local PostgreSQL warehouse.

---

## Architecture

```
Raw CSVs ──► [Extract] ──► Bronze (raw copy) ──► Silver (clean + join)
                                                      │
                                                      ▼
PostgreSQL  ◄── [Load] ◄────────────── Gold (fact + summary)
(silver/gold schemas)
```

Orchestration: **Windows Task Scheduler** (primary) or **Airflow** (optional, via Docker).

---

## Project Structure

```
nova-retail-data-platform/
├── python/                  # Pipeline source code
│   ├── __init__.py
│   ├── config.py            # Reads DB settings from .env
│   ├── logger.py            # Shared logging config
│   ├── spark_session.py     # Creates the Spark session
│   ├── extract.py           # Reads raw CSVs into Spark
│   ├── scale_data.py        # Optionally duplicates data to simulate scale
│   ├── bronze.py            # Bronze layer (raw landing)
│   ├── silver.py            # Silver layer (clean + join)
│   ├── gold.py              # Gold layer (analytics tables)
│   ├── load.py              # Loads CSVs into PostgreSQL
│   └── pipeline.py          # Orchestrates the full run
├── sql/
│   └── init.sql             # Optional schema setup (auto-created anyway)
├── airflow/
│   └── dags/
│       └── novaretail_pipeline.py   # Optional Airflow DAG
├── scripts/
│   ├── run_pipeline.bat     # Windows Task Scheduler entry point
│   └── run_pipeline.sh      # Linux/Mac cron entry point
├── data/
│   ├── raw/                 # Put the Olist CSVs here
│   ├── bronze/              # Generated
│   ├── silver/              # Generated
│   └── gold/                # Generated
├── logs/                    # Pipeline run logs
├── docker-compose.yml       # PostgreSQL (+ optional Airflow)
├── requirements.txt
├── .env.example
└── README.md
```

---

## Prerequisites

- **Docker Desktop** (for PostgreSQL)
- **Python 3.10+**
- **Java 8 or 11** (required by PySpark)

---

## Setup & Run

### 1. Clone and enter the project
```bash
git clone <your-repo-url>
cd nova-retail-data-platform
```

### 2. Add the raw data
Download the [Olist e-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
and place these CSV files in `data/raw/`:

```
olist_orders_dataset.csv
olist_order_items_dataset.csv
olist_products_dataset.csv
olist_customers_dataset.csv
olist_sellers_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
```

### 3. Configure environment
```bash
cp .env.example .env      # Windows: copy .env.example .env
```

### 4. Start PostgreSQL
```bash
docker compose up -d postgres
```
This starts PostgreSQL on **localhost:5433** (user/password/db: `retail_user` / `retail_password` / `retail_db`).

### 5. Create a virtual environment and install dependencies
```bash
py -3.11 -m venv venv

# Windows
source venv/Scripts/activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 6. Run the pipeline
Run as a **module** from the project root so imports resolve:
```bash
python -m python.pipeline
```

The pipeline will:
1. Extract raw CSVs
2. Write Bronze copies
3. Build the Silver curated table
4. Build Gold fact + summary tables
5. Load `silver` and `gold` schemas into PostgreSQL (schemas auto-created)

### 7. Verify results
```bash
docker exec -it retail_postgres psql -U retail_user -d retail_db \
  -c "SELECT * FROM gold.sales_summary LIMIT 10;"
```

---

## Automation

### Option A - Windows Task Scheduler (primary)
1. Open **Task Scheduler** → **Create Basic Task**
2. Set the trigger (e.g. daily)
3. Action → **Start a program** → point to:
   `scripts\run_pipeline.bat`
4. Logs are written to `logs\pipeline_<date>.log`

### Option B - Cron (Linux/Mac)
```bash
chmod +x scripts/run_pipeline.sh
crontab -e
# run daily at 02:00
0 2 * * * /full/path/to/nova-retail-data-platform/scripts/run_pipeline.sh
```

### Option C - Airflow (optional)
```bash
docker compose up -d        # starts postgres + airflow
```
Open http://localhost:8080 (admin / admin), enable the `novaretail_pipeline` DAG.
> Note: the Airflow worker needs PySpark + Java available to run the real
> pipeline. For a pure beginner setup, Task Scheduler (Option A) is simplest.

---

## Output Tables

| Schema | Table | Description |
|--------|-------|-------------|
| silver | sales_data | Cleaned, joined order/customer/payment data |
| gold | fact_sales | Analytics fact table |
| gold | sales_summary | Revenue + orders by state and product category |

---

## Business Questions Answered
- Which regions generate the highest sales revenue?
- Which product categories contribute most to profitability?
- How do payment methods compare across transactions?
- Which states have the most orders?
