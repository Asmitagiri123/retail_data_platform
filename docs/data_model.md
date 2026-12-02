# Data Model and Dimensional Design

## 1. Purpose

The Gold layer provides reusable analytical dimensions, facts, and pre-aggregated reporting models.

## 2. Fact table grains

A grain defines exactly what one row represents. Confirm these descriptions against the implemented dbt SQL.

### `fct_sales`

Intended grain: one row per sales invoice line, identified by the transaction and line business key (or its generated unique key).

Measures may include:
- Quantity
- Unit price
- Discount
- Gross sales
- Net sales
- VAT amount
- Cost amount
- Margin amount

### `fct_returns`

Intended grain: one row per return record, identified by `return_id`.

Measures/attributes may include:
- Returned quantity
- Refund amount
- Return reason
- Return timestamp
- Days to return
- Orphan-return indicator

## 3. Dimensions

| Dimension | Describes |
|---|---|
| `dim_date` | Calendar date, year, quarter, month, week, weekday, weekend, holiday, festival |
| `dim_customer` | Customer descriptive attributes and historical versions |
| `dim_product` | Product, brand, category, subcategory, supplier, price/cost attributes and historical versions |
| `dim_store` | Store, city, region, format, opening date |
| `dim_payment_method` | Standardized payment method and payment type |

Customer and product dimensions are snapshot-based and may be Type 2 dimensions. In that case, a business identifier can appear in multiple historical rows; the surrogate key identifies a specific version.

## 4. Aggregate table grains

| Aggregate | Intended grain |
|---|---|
| `agg_daily_sales` | Date × store × city × category (plus included festival attributes) |
| `agg_festival_impact` | Festival/normal-period comparison at its implemented grouping level |
| `agg_loyalty_contribution` | Month × loyalty tier |
| `agg_return_kpis` | Month × category |
| `agg_top_products` | Month × product |

Always use the implemented model's `GROUP BY` clause to confirm the final grain.

## 5. Power BI modelling guidance

The Power BI model should reflect the grain and keys of the imported Gold tables.

- Use one-to-many relationships from unique dimension keys to matching fact/aggregate foreign keys.
- Prefer single-direction filtering from dimensions to facts/aggregates.
- Do not join tables using a descriptive column that is not unique on the dimension side.
- Do not connect a category-level aggregate directly to `dim_product` using `category` if that dimension contains multiple products per category.
- If a monthly aggregate has a month key, use a matching unique month dimension or a properly designed month key. Do not connect a month-level table to a daily date table through a non-unique month label.
- For Type 2 dimensions, use the surrogate version key where the fact table stores it. Do not assume the business key is unique.
- Avoid unnecessary fact-to-fact relationships. Shared dimensions are generally the safer way to filter multiple fact tables.

## 6. Suggested semantic model

A practical model may contain:
- Shared date/month dimensions.
- Store dimension.
- Product dimension and, if needed, a separate category dimension.
- Loyalty-tier dimension if multiple tables need to share it.
- Sales and returns facts if detailed drill-through analysis is required.
- Aggregate tables for the existing summary dashboard.

Not every dimension must be related to every aggregate. Create only relationships supported by matching keys and compatible grain.

## 7. Validation before creating relationships

For each proposed relationship, verify:

1. The dimension-side key is unique.
2. The aggregate/fact-side key exists and has compatible data type.
3. The two columns represent the same business concept and grain.
4. Null or unknown keys are handled.
5. Filtering the dimension produces expected changes in visuals.


