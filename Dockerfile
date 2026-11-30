FROM apache/airflow:3.3.2

# Cosmos, Snowflake provider and the libraries our generator and loader use run in Airflow's Python
RUN pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" astronomer-cosmos \
    apache-airflow-providers-snowflake snowflake-connector-python python-dotenv faker pandas numpy

# dbt goes into a separate venv so its dependencies can't clash with Airflow's
RUN python -m venv /opt/airflow/dbt_venv && \
    /opt/airflow/dbt_venv/bin/pip install --no-cache-dir dbt-snowflake