# Part A - Exploratory Data Analysis

Dataset: deduplicated and cleaned synthetic orders.

Total orders analysed: 4000

## 1. Five-Number Summary

| Column | Minimum | Q1 | Median | Q3 | Maximum |
| --- | --- | --- | --- | --- | --- |
| order_value_inr | 95 | 245.0 | 311.0 | 429.0 | 8874 |
| delivery_distance_km | 0.4 | 2.4 | 3.7 | 5.4 | 14.0 |
| actual_delivery_min | 13 | 39.0 | 49.0 | 59.0 | 290 |
| restaurant_rating | 2.5 | 3.8 | 4.1 | 4.4 | 5.0 |

Most skewed column: **order_value_inr** (skewness = 12.594).
Its positive skewness indicates a longer right tail, with unusually high observations.

## 2. Outliers Using the 1.5 x IQR Rule

| Column | Lower Fence | Upper Fence | Outliers |
| --- | --- | --- | --- |
| order_value_inr | -31.0 | 705.0 | 410 |
| delivery_distance_km | -2.1 | 9.9 | 105 |
| actual_delivery_min | 9.0 | 89.0 | 105 |
| restaurant_rating | 2.9 | 5.3 | 23 |

## 3. Correlation With Refund Requests

| Numeric Column | Correlation |
| --- | --- |
| actual_delivery_min | 0.3323 |
| restaurant_rating | -0.12 |
| order_hour | 0.0784 |
| items_count | 0.0503 |
| avg_order_value_inr | 0.0366 |
| orders_last_90d | -0.0364 |
| customer_tenure_days | -0.0175 |
| delivery_distance_km | 0.0161 |
| promised_eta_min | 0.0143 |
| customer_age | -0.0072 |
| order_value_inr | 0.0032 |

Correlations are sorted by absolute strength.
Correlation describes association, not causation.

## 4. Refund Rates by Category

### Refund Rate by city_tier

| city_tier | Orders | Refund Rate (%) |
| --- | --- | --- |
| Metro | 3183 | 10.05 |
| Tier-2 | 817 | 13.1 |

### Refund Rate by payment_mode

| payment_mode | Orders | Refund Rate (%) |
| --- | --- | --- |
| Card | 743 | 10.77 |
| Cash on Delivery | 694 | 12.1 |
| UPI | 2157 | 10.06 |
| Wallet | 406 | 11.33 |

### Refund Rate by weather

| weather | Orders | Refund Rate (%) |
| --- | --- | --- |
| Clear | 3230 | 9.72 |
| Rain | 770 | 14.68 |
