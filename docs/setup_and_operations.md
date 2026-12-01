# Setup and Operations Guide

## 1. Prerequisites

- Docker Desktop.
- Git.
- Snowflake account, warehouse, database, and required permissions.
- Power BI Desktop.
- Python environment matching the project's dependency versions when running scripts locally.

## 2. Environment setup

Clone the repository and create a local environment file:

```powershell
git clone <your-repository-url>
cd retail-data-platform
Copy-Item .env.example .env
```

Fill in the required values in `.env`. Never commit this file.

## 3. Start services

```powershell
docker compose up -d --build
docker compose ps
```

Confirm that the Airflow services, PostgreSQL metadata database, and Redis service are running and healthy.

## 4. Airflow

Open the configured Airflow web URL. In the current local configuration, the API server is mapped to host port `8080`, typically:

```text
http://localhost:8080
```

Use the credentials configured for the local Airflow deployment.

## 5. Snowflake checks

Before running the pipeline, confirm:
- Account connectivity.
- Warehouse availability.
- Database and schema permissions.
- Stage and file-format permissions.
- Access to Bronze tables.

## 6. dbt checks

Activate the project's configured dbt environment and run commands from the dbt project directory:

```bash
dbt debug
dbt deps
dbt seed
dbt run
dbt test
```

The actual order may depend on whether seeds, snapshots, sources, or models are required first. Follow the project's configured workflow.

## 7. Run and monitor

1. Confirm source files are present.
2. Trigger or enable the ingestion DAG.
3. Monitor task states in Airflow Grid view.
4. Inspect logs for failures.
5. Verify Bronze load results in Snowflake.
6. Confirm dbt transformation completion.
7. Validate Gold models.
8. Refresh Power BI.

## 8. Useful Docker commands

```powershell
docker compose ps
docker compose logs -f
docker compose logs -f airflow-scheduler
docker compose logs -f postgres
docker compose restart
docker compose down
```

Service names can differ by Compose configuration. Use `docker compose config --services` to list the actual service names.

Avoid `docker compose down -v` unless you intentionally want to remove named volumes and understand the data-loss implications.

## 9. Airflow metadata database

Airflow uses PostgreSQL for internal metadata. In the current local setup, the PostgreSQL service is exposed on host port `5435` and uses database `airflow`; verify the current Compose configuration before relying on these values.

This database contains Airflow operational metadata, not the retail sales/customer/product warehouse data.

## 10. Troubleshooting checklist

### Airflow UI unavailable
- Check `docker compose ps`.
- Inspect API server and scheduler logs.
- Confirm host port mapping.

### DAG not visible
- Check DAG processor logs.
- Confirm the DAG file is in the mounted DAG folder.
- Check for Python import or parsing errors.

### Snowflake load fails
- Check credentials and connection configuration.
- Confirm role permissions.
- Check stage, file format, target schema, and source file path.

### dbt fails
- Run `dbt debug`.
- Check profile target and environment variables.
- Inspect the first model/test failure in the logs.

### Power BI refresh fails
- Check Snowflake credentials and warehouse availability.
- Check whether the source objects still exist and the user has access.
- Verify column names and data types.

## 11. Security

Never place passwords, access tokens, private keys, or Fernet keys in documentation, screenshots, or source control. Use placeholders in `.env.example` and keep real values in local environment configuration.
