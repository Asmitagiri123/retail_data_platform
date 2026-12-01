# Data Dictionary

This document describes the principal source datasets and warehouse objects. Confirm exact column names and types against the current Snowflake DDL/dbt models before treating this as a final schema contract.

## 1. Source master datasets

### Customers

| Column | Meaning |
|---|---|
| `customer_id` | Business identifier for a customer |
| `customer_name` | Customer name |
| `email` | Customer email address |
| `phone` | Customer phone number |
| `city` | Customer city |
| `loyalty_tier` | Customer loyalty segment |
| `signup_date` | Customer signup date |
| `updated_at` | Source update timestamp |

### Products

| Column | Meaning |
|---|---|
| `product_id` | Business identifier for a product |
| `product_name` | Product name |
| `brand` | Product brand |
| `category` | Product category |
| `sub_category` | Product subcategory |
| `supplier_id` | Supplier business identifier |
| `list_price` | Listed selling price |
| `cost` | Product cost |
| `status` | Product status |
| `updated_at` | Source update timestamp |

### Stores

| Column | Meaning |
|---|---|
| `store_id` | Store business identifier |
| `store_name` | Store name |
| `city` | Store city |
| `region` | Store region |
| `format` | Store format |
| `open_date` | Store opening date |

### Suppliers

| Column | Meaning |
|---|---|
| `supplier_id` | Supplier business identifier |
| `supplier_name` | Supplier name |
| `city` | Supplier city |

### Festival calendar

| Column | Meaning |
|---|---|
| `calendar_date` | Calendar date |
| `is_holiday` | Whether the date is marked as a holiday |
| `festival_name` | Festival or calendar-event label |
| `sales_multiplier` | Synthetic demand multiplier used by the generator |

## 2. Daily transactional datasets

### Sales

| Column | Meaning |
|---|---|
| `txn_id` | Transaction/invoice identifier |
| `line_no` | Line number within the transaction |
| `store_id` | Store identifier |
| `product_id` | Product identifier |
| `customer_id` | Customer identifier |
| `quantity` | Units sold |
| `unit_price` | Selling price per unit |
| `discount` | Discount amount for the line, according to generator definition |
| `payment_method` | Payment method supplied by source |
| `channel` | Sales channel |
| `event_ts` | Source transaction event timestamp |
| `_source_file` | Ingested source filename |
| `_ingest_ts` | Warehouse ingestion timestamp |

### Returns

| Column | Meaning |
|---|---|
| `return_id` | Return identifier |
| `txn_id` | Original transaction identifier |
| `line_no` | Original transaction line number |
| `quantity` | Quantity returned |
| `refund_amount` | Refund amount |
| `reason_code` | Return reason |
| `return_ts` | Return event timestamp |
| `_source_file` | Ingested source filename |
| `_ingest_ts` | Warehouse ingestion timestamp |

## 3. Bronze objects

| Table | Description | Loading behavior in current design |
|---|---|---|
| `RAW_SALES` | Raw sales invoice lines | Append-oriented |
| `RAW_RETURNS` | Raw return records | Append-oriented |
| `RAW_PRODUCTS` | Product master state | Replace/full-load |
| `RAW_CUSTOMERS` | Customer master state | Replace/full-load |
| `RAW_STORES` | Store reference data | Initial/reference load |
| `RAW_SUPPLIERS` | Supplier reference data | Initial/reference load |

## 4. Silver models

| Model | Purpose |
|---|---|
| `stg_sales_checked` | Typed sales source with duplicate handling and rejection reasons |
| `quarantine_sales` | Rejected sales rows and reasons |
| `stg_sales` | Valid, standardized sales lines |
| `stg_returns` | Typed and deduplicated return records |
| `stg_products` | Standardized product attributes |
| `stg_customers` | Standardized customer attributes |
| `stg_stores` | Standardized store attributes |
| `stg_suppliers` | Standardized supplier attributes |

## 5. Gold dimensions and facts

| Model | Purpose |
|---|---|
| `dim_date` | Calendar, holiday, festival, and date attributes |
| `dim_customer` | Customer dimension with historical versions where snapshot history is retained |
| `dim_product` | Product dimension with historical versions where snapshot history is retained |
| `dim_store` | Store descriptive attributes |
| `dim_payment_method` | Standardized payment-method attributes |
| `fct_sales` | Sales line-level fact table |
| `fct_returns` | Return-level fact table linked to original sales where possible |

## 6. Gold aggregates

| Model | Intended analytical grain / purpose |
|---|---|
| `agg_daily_sales` | Daily sales grouped by date, festival attributes, store/city, and category |
| `agg_festival_impact` | Festival/normal-period comparison and revenue uplift |
| `agg_loyalty_contribution` | Monthly contribution by loyalty tier |
| `agg_return_kpis` | Monthly/category return and refund KPIs |
| `agg_top_products` | Monthly product performance and ranking |

The exact grain must be checked in each model's `GROUP BY` clause. Use the actual SQL definition as the source of truth.
