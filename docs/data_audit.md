# Part A - Data Audit Report

## Raw Dataset Shape

- Rows: 4080
- Columns: 21
- Fully duplicated rows: 80

## Column Data Types and Missing Values

| Column | Data Type | Missing Values |
| --- | --- | --- |
| order_id | str | 0 |
| customer_id | str | 0 |
| order_date | str | 0 |
| order_hour | int64 | 0 |
| city | str | 0 |
| city_tier | str | 0 |
| cuisine_category | str | 0 |
| membership_level | str | 0 |
| payment_mode | str | 0 |
| weather | str | 0 |
| items_count | int64 | 0 |
| order_value_inr | int64 | 0 |
| delivery_distance_km | float64 | 0 |
| promised_eta_min | int64 | 0 |
| actual_delivery_min | int64 | 0 |
| restaurant_rating | float64 | 169 |
| customer_age | float64 | 195 |
| customer_tenure_days | int64 | 0 |
| orders_last_90d | int64 | 0 |
| avg_order_value_inr | int64 | 0 |
| refund_requested | int64 | 0 |

## Numeric Summary

| Statistic | order_hour | items_count | order_value_inr | delivery_distance_km | promised_eta_min | actual_delivery_min | restaurant_rating | customer_age | customer_tenure_days | orders_last_90d | avg_order_value_inr | refund_requested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| count | 4080.0 | 4080.0 | 4080.0 | 4080.0 | 4080.0 | 4080.0 | 3911.0 | 3885.0 | 4080.0 | 4080.0 | 4080.0 | 4080.0 |
| mean | 17.283 | 3.589 | 397.344 | 4.132 | 36.512 | 50.958 | 4.084 | 40.798 | 557.574 | 10.913 | 370.72 | 0.107 |
| std | 3.78 | 1.584 | 370.4 | 2.369 | 9.917 | 18.84 | 0.492 | 13.889 | 293.422 | 5.775 | 184.174 | 0.309 |
| min | 10.0 | 1.0 | 95.0 | 0.4 | 15.0 | 13.0 | 2.5 | 18.0 | 3.0 | 1.0 | 156.0 | 0.0 |
| 25% | 14.0 | 2.0 | 244.75 | 2.4 | 29.0 | 39.0 | 3.7 | 28.0 | 417.75 | 5.0 | 262.0 | 0.0 |
| 50% | 18.0 | 3.0 | 312.0 | 3.7 | 35.0 | 49.0 | 4.1 | 41.0 | 588.0 | 13.0 | 298.5 | 0.0 |
| 75% | 20.0 | 5.0 | 430.0 | 5.4 | 42.0 | 59.0 | 4.4 | 53.0 | 755.0 | 15.0 | 355.0 | 0.0 |
| max | 23.0 | 9.0 | 8874.0 | 14.0 | 80.0 | 290.0 | 5.0 | 65.0 | 1309.0 | 22.0 | 963.0 | 1.0 |

## Cleaning Decisions

1. Exact duplicate rows were removed, keeping the first occurrence.
2. Order dates were converted to datetime using YYYY-MM-DD format.
3. Missing restaurant ratings were replaced using the column median.
   The median is less sensitive to extreme observations than the mean.
4. Missing customer ages were replaced using the rounded median.
   Rounding retains whole-number ages.
5. High-value orders were flagged using the upper 1.5 x IQR fence.
   They were retained because unusually expensive orders may
   contain useful information for refund-risk prediction.

## Limitations

Cleaning statistics were calculated using all rows,
as permitted by the assignment.
This is a known simplification because the future test
set contributes to the cleaning statistics.
Scaling will be fitted inside the Part B modelling pipeline.

## Final Validation

- Cleaned rows: 4000
- Missing values: 0
- Duplicate order IDs: 0
- High-value orders flagged: 410
