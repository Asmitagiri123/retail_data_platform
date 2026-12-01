# System Architecture

## 1. Purpose

This document explains the architecture of the Nepal Retail Data Engineering Platform and the responsibilities of each component.

## 2. High-level flow

```mermaid
flowchart LR
    A[Python generators] --> B[CSV landing zone]
    B --> C[Snowflake loader]
    C --> D[Bronze]
    D --> E[dbt Silver]
    E --> F[dbt Gold]
    F --> G[Power BI]
    H[Apache Airflow] -. orchestrates .-> A
    H -. orchestrates .-> C
    H -. triggers .-> E
    I[PostgreSQL] --- H
```

## 3. Components

### Python data generators

Generate synthetic master and transactional data representing a retail environment. The generator scripts create customer, product, store, supplier, festival-calendar, sales, and returns datasets.

### CSV landing zone

Stores generated CSV files before ingestion. Daily transaction files are organized by date, while master/reference files are stored separately.

### Snowflake

Acts as the central analytical data warehouse. It stores raw source data and transformed analytical models across the Bronze, Silver, and Gold layers.

### dbt

Implements SQL-based transformations, tests, snapshots, and dimensional modelling. dbt separates transformation logic into version-controlled models.

### Apache Airflow

Coordinates the pipeline, including data generation, file checks, Bronze loading, source freshness checks, and the dbt transformation workflow.

### PostgreSQL metadata database

Stores Airflow's internal metadata, such as DAG definitions/serialized information, DAG runs, task instances, task state, connections, variables, and XCom records. It does not store the project's retail analytical datasets.

### Power BI

Connects to selected Gold-layer reporting tables to present KPIs, trends, comparisons, and business insights.

## 4. Medallion layers

| Layer | Responsibility | Example objects |
|---|---|---|
| Bronze | Raw landing and ingestion traceability | `RAW_SALES`, `RAW_RETURNS`, `RAW_PRODUCTS` |
| Silver | Standardized, cleaned, deduplicated, validated data | `stg_sales`, `stg_products`, `stg_customers` |
| Gold | Dimensional models and business aggregates | `dim_date`, `fct_sales`, `agg_daily_sales` |

## 5. Design principles

- Preserve raw source information in Bronze.
- Keep transformations reproducible and version controlled.
- Apply data quality checks before publishing analytics-ready data.
- Use incremental processing where appropriate.
- Separate orchestration metadata from business data.
- Build Gold models around explicit business grains.
- Keep credentials outside source control.

## 6. Architecture diagram for final presentation

Replace or supplement the diagram above with a screenshot/export of the final implemented architecture. Ensure the diagram matches the actual deployed services and task dependencies.
