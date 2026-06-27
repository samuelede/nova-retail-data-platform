-- Optional schema setup for the Nova Retail warehouse.
-- The pipeline (load.py) creates these schemas automatically,
-- but this file documents the warehouse layout and can be run
-- manually if you prefer to pre-create everything.

CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;

-- Tables are created automatically by pandas.to_sql when the
-- pipeline runs (if_exists='replace'). Their structure mirrors:
--   silver.sales_data    -> curated joined order/customer/payment data
--   gold.fact_sales      -> analytics fact table
--   gold.sales_summary   -> revenue + orders by state and category
