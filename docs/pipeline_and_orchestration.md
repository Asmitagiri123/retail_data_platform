# Pipeline and Orchestration

## 1. Overview

Apache Airflow coordinates the daily data workflow. The pipeline separates source-file preparation and Bronze ingestion from dbt transformations.

## 2. DAGs

### `retail_daily_pipeline`

The ingestion/orchestration DAG is designed to:

1. Generate daily data.
2. Wait for expected source files.
3. Check whether new data is available.
4. Load new files into Snowflake Bronze.
5. Verify the Bronze load.
6. Run source freshness checks.
7. Trigger the dbt transformation DAG and wait for completion.

The current project configuration has used a daily schedule, a start date around 2026-11-24, `catchup=False`, and `max_active_runs=1`. Verify the live DAG configuration before documenting these as final operational settings.

### `retail_dbt_transform`

This DAG runs dbt models through Astronomer Cosmos. It is configured as a separately triggered transformation workflow rather than an independently scheduled daily workflow in the current design.

The Cosmos configuration should be checked in the current DAG source for:
- dbt project directory
- dbt profile configuration
- execution mode
- test behavior
- dependency installation behavior
- task concurrency

## 3. Task responsibilities

| Task/stage | Responsibility |
|---|---|
| Generate data | Creates daily source CSVs |
| Wait for source files | Waits until expected files exist |
| Check new data | Determines whether there is new source data to ingest |
| Load to Bronze | Executes the Snowflake loader |
| Verify Bronze | Confirms expected source data reached Bronze |
| Source freshness | Checks recency of raw source data |
| Trigger dbt | Starts the dbt transformation DAG and waits for completion |

Use the exact task IDs from the current DAG code when preparing screenshots or a final task inventory.

## 4. Scheduling and reliability

The current design includes:
- Daily scheduling for the ingestion workflow.
- `catchup=False`.
- A single active run at a time.
- Task retries and retry delay.
- A failure callback that records task/DAG execution context in logs.
- A file sensor with a configured timeout.
- A branch/skip path when no new data is detected.

Verify the exact retry counts, delays, sensor timeout, and schedule in the current source code.

## 5. Monitoring

In the Airflow UI:
- DAGs page: inspect DAG availability and paused state.
- Grid view: inspect run-by-run task status.
- Graph view: inspect task dependencies.
- Task logs: inspect execution output and errors.
- Task instance details: inspect state, duration, start time, and end time.

Airflow metadata is stored in its PostgreSQL metadata database. Retail business records remain in Snowflake.

## 6. Failure investigation

When a task fails:

1. Open the failed DAG run in Airflow.
2. Select the failed task instance.
3. Read the task log from the first error through the final traceback.
4. Check whether the source file exists and is valid.
5. Check the Airflow connection and environment variables.
6. Check Snowflake permissions and target objects if the task interacts with Snowflake.
7. Retry only after understanding and addressing the failure cause.

## 7. Evidence to capture

Add screenshots of:
- The DAG list.
- The ingestion DAG Graph view.
- A successful DAG Grid view.
- A representative task log.
- The Cosmos/dbt transformation DAG.
