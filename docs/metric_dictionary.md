# Metric Dictionary

## Project: Quick-Commerce Customer Retention & Reorder Nudge Analytics

This document defines the business metrics used to analyse customer ordering behaviour and retention opportunities.

## 1. Customer Metrics

| Metric | Definition | Calculation | Analytical Use |
|---|---|---|---|
| Total Customers | Number of distinct customers | COUNT(DISTINCT user_id) | Measure customer base |
| Total Orders | Number of distinct orders | COUNT(DISTINCT order_id) | Measure order activity |
| Orders per Customer | Average number of orders per customer | Total Orders / Total Customers | Understand purchase frequency |
| Customer Order Frequency | Number of orders placed by each customer | COUNT(order_id) GROUP BY user_id | Segment customers by frequency |

## 2. Reorder Metrics

| Metric | Definition | Calculation | Analytical Use |
|---|---|---|---|
| Average Reorder Gap | Average days between consecutive orders | AVG(days_since_prior_order), excluding first orders | Understand reorder intervals |
| Median Reorder Gap | Median days between consecutive orders | MEDIAN(days_since_prior_order), excluding first orders | Reduce influence of extreme intervals |
| Reorder Rate | Share of product-order records marked as reordered | SUM(reordered) / COUNT(*) | Measure product-level repeat purchasing |
| Customer Reorder Share | Share of a customer's product-order records marked as reordered | SUM(reordered) / COUNT(*) by user_id | Compare repeat-purchase behaviour |

## 3. Customer Recency and Segmentation

| Metric | Definition | Calculation | Analytical Use |
|---|---|---|---|
| Customer Recency | Days since a customer's latest observed order | Dataset reference date - latest order date | Identify customers with longer gaps |
| Customer Lifetime Orders | Total observed orders for a customer | COUNT(order_id) GROUP BY user_id | Understand customer history |
| Frequency Segment | Customer grouping based on observed order count | Defined using distribution-based thresholds | Compare customer activity |
| At-Risk Customer | Customer whose observed reorder gap exceeds a defined threshold | Compare current recency with segment-specific historical behaviour | Prioritise retention analysis |

Note: The dataset does not provide calendar dates for orders. Customer recency must be estimated using a documented observation-window approach, not actual calendar dates.

## 4. Product and Category Metrics

| Metric | Definition | Calculation | Analytical Use |
|---|---|---|---|
| Product Order Count | Number of product-order records for a product | COUNT(*) GROUP BY product_id | Identify frequently purchased products |
| Department Order Share | Share of product-order records belonging to a department | Department records / All product-order records | Understand department contribution |
| Aisle Order Share | Share of product-order records belonging to an aisle | Aisle records / All product-order records | Identify important aisles |
| Product Reorder Rate | Share of a product's order records marked as reordered | SUM(reordered) / COUNT(*) by product_id | Identify repeat-purchase products |

## 5. Ordering-Time Metrics

| Metric | Definition | Calculation | Analytical Use |
|---|---|---|---|
| Orders by Day | Number of orders for each day of week | COUNT(order_id) GROUP BY order_dow | Understand weekly order patterns |
| Orders by Hour | Number of orders for each hour | COUNT(order_id) GROUP BY order_hour_of_day | Understand historical ordering times |
| Peak Ordering Period | Day/hour combination with the highest order volume | Aggregate and rank order counts | Identify high-activity periods |

## 6. Metric Calculation Rules

1. Use distinct order_id when counting orders.
2. Use distinct user_id when counting customers.
3. Exclude first orders when calculating reorder intervals.
4. Do not treat missing days_since_prior_order as zero.
5. Calculate product reorder metrics using order-product records, not order counts.
6. Exclude test orders from product-basket analysis because their product records are unavailable.
7. Clearly distinguish customer-level metrics from product-level metrics.
8. Define and document thresholds before labelling customers as at risk.
9. Use the same metric definitions in Python, MySQL and Power BI.
10. Treat historical ordering time as descriptive evidence, not proof of the ideal notification time.

## 7. Important Limitations

- No actual notification delivery or engagement data is available.
- No experiment or control group is available to measure notification effectiveness.
- The dataset is historical and does not represent a current quick-commerce operation.
- The 10,000-customer sample is intended for manageable project analysis and is not claimed to be statistically representative of the full population.
- The metric definitions may be refined after data auditing and exploratory analysis.
