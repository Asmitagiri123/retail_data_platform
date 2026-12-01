# Power BI Dashboard

## 1. Purpose

The Power BI report presents business-facing analysis from the Gold layer of the Nepal Retail Data Engineering Platform.

## 2. Current imported tables

The current report has been built using these Gold aggregate tables:

- `agg_daily_sales`
- `agg_festival_impact`
- `agg_loyalty_contribution`
- `agg_return_kpis`
- `agg_top_products`

The report also contains measures named:
- Margin %
- Return Rate

Document the exact DAX definitions below after copying them from Power BI.

## 3. Dashboard pages and visuals

Create a table of the actual report pages and visuals:

| Page | Visual | Source table | Business question |
|---|---|---|---|
| Overview | Update with actual visual | Update | Update |
| Sales trends | Update | `agg_daily_sales` | How does sales performance change over time? |
| Festival impact | Update | `agg_festival_impact` | How do festival periods compare with normal days? |
| Loyalty | Update | `agg_loyalty_contribution` | Which loyalty tiers contribute to revenue? |
| Returns | Update | `agg_return_kpis` | What are the return and refund patterns? |
| Top products | Update | `agg_top_products` | Which products perform best? |

Replace the example page names with the actual pages in the report.

## 4. Measures

### Margin %

Paste the exact DAX measure here:

```dax
-- Margin % = <paste the implemented DAX expression here>
```

Document:
- Numerator.
- Denominator.
- Whether the calculation is weighted or an average of row-level percentages.
- Whether VAT, discounts, and cost are included.

### Return Rate

Paste the exact DAX measure here:

```dax
-- Return Rate = <paste the implemented DAX expression here>
```

Document:
- Whether the rate is based on returned units, return transactions, or refund value.
- The denominator used.
- How orphan returns are handled.

## 5. Data model

Document whether the report currently uses:
- Separate aggregate tables without relationships; or
- A semantic model with shared dimensions and tested relationships.

If relationships are added, include a screenshot of Model view and list each relationship's columns, cardinality, and filter direction. Do not claim that the report uses a star schema until it has actually been implemented and validated.

## 6. Dashboard findings

Add only findings measured from the final report. Examples of questions to investigate:
- Which store has the highest revenue?
- Which category contributes the most revenue or margin?
- How do Dashain, Tihar, and Chhath periods compare with normal days?
- Which loyalty tier contributes the largest revenue share?
- Which products rank highest by revenue, units, or margin?
- Which categories have higher return rates?

Do not insert assumed values or illustrative percentages as actual project results.

## 7. Screenshots

Add screenshots of:
- Dashboard overview.
- Festival impact analysis.
- Loyalty contribution.
- Return KPIs.
- Top products.
- Power BI Model view, once implemented.

Store image files in a suitable documentation assets folder, for example `docs/images/`.
