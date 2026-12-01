# Data Quality and Validation

## 1. Objective

Data quality checks help prevent invalid, incomplete, or inconsistent source records from silently becoming trusted analytical data.

## 2. Source issues simulated by the project

The synthetic generator is designed to include selected data-quality scenarios, such as:
- Duplicate sales lines.
- Missing store identifiers.
- Invalid or non-positive quantities.
- Late-arriving event timestamps.
- Return records referencing unknown transactions.

Verify the actual configured rates and current generated sample before publishing numeric percentages.

## 3. Bronze traceability

Raw tables retain source-level records and ingestion metadata such as:
- `_source_file`
- `_ingest_ts`

These columns support lineage, load auditing, and freshness checks.

## 4. Silver validation

The sales checking model identifies invalid records and assigns rejection reasons. Rejected records are made available through the quarantine model.

Examples of validation rules:
- Required transaction and line identifiers must be present.
- Store identifiers must be valid for accepted records.
- Quantity and price values must satisfy the implemented business rules.
- Timestamps must be parseable.
- Duplicate transaction-line records are resolved according to the model's deduplication logic.

Other staging models standardize fields such as customer names, email addresses, phone numbers, product text, and payment methods.

## 5. dbt tests

The project uses dbt tests such as:
- `not_null`
- `unique`
- `relationships`
- `accepted_values`

A relationship test for return-to-sales references may be configured with warning severity to allow orphan returns to be identified without necessarily failing the whole transformation. Verify the current YAML configuration.

## 6. Source freshness

The raw sales source uses `_ingest_ts` as its freshness field. The configured warning and error thresholds are 36 hours and 72 hours respectively; confirm these values in the active source YAML.

## 7. Reconciliation

Recommended checks:
- Source file row count versus rows loaded into Bronze.
- Bronze row count by `_source_file`.
- Accepted versus quarantined sales counts.
- Duplicate business-key count after deduplication.
- Fact table row counts versus valid staging records.
- Sales totals in fact tables versus aggregate tables.
- Return totals and refund amounts with orphan returns handled consistently.

## 8. Recording test evidence

For each important test, record:
- Test name.
- Date/time executed.
- Model/table checked.
- Expected result.
- Actual result.
- Pass/fail status.
- Screenshot or query output reference.

Do not state that a test passed unless it has actually been executed successfully.
