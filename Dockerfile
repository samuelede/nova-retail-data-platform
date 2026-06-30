FROM apache/airflow:2.9.1

USER root
RUN apt-get update \
    && apt-get install -y --no-install-recommends default-jre-headless \
    && apt-get autoremove -yqq --purge \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow

# Modern pandas with the sql-other extra so it works with Airflow's
# pinned SQLAlchemy 1.4.x. pyspark + drivers for the pipeline.
# SQLAlchemy is intentionally NOT pinned here — Airflow controls it.
RUN pip install --no-cache-dir \
    "pandas[sql-other]==2.1.4" \
    "pyspark==3.5.1" \
    "psycopg2-binary==2.9.9" \
    "python-dotenv==1.0.1" \
    "pyarrow==16.1.0"