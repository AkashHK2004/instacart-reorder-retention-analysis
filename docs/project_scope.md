# Quick-Commerce Customer Retention & Reorder Nudge Analytics

## Project Objective

Analyze historical customer ordering behaviour to identify customer segments, understand reorder patterns, and develop data-driven recommendations for customer retention and reorder nudges.

## Dataset

Source: Instacart Market Basket Analysis (2017)

The project uses six original CSV files:

- orders.csv
- order_products__prior.csv
- order_products__train.csv
- products.csv
- aisles.csv
- departments.csv

## Sampling Methodology

- Original unique customers: 206,209
- Selected customers: 10,000
- Sampling unit: user_id
- Random seed: 42
- All available orders for selected customers were retained.
- Associated prior and train product records were extracted.
- Original source files were preserved.

## Sample Statistics

| Metric | Value |
|---|---:|
| Unique customers | 10,000 |
| Total orders | 166,896 |
| Prior orders | 156,896 |
| Train orders | 6,380 |
| Test orders | 3,620 |
| Prior product rows | 1,578,962 |
| Train product rows | 67,402 |

## Data Validation

The sample passed the initial structural validation:

- All 10,000 selected customers were present.
- No unexpected customers were found.
- No duplicate user IDs were found in the customer sample.
- No duplicate order IDs were found.
- No product records referenced orders outside the selected sample.

## Known Dataset Limitations

- Test orders do not have corresponding product basket records.
- `days_since_prior_order` is missing for first orders.
- This is a historical case study, not actual operational data from a quick-commerce company.
- Historical ordering patterns cannot establish the causal impact of a reorder notification.

## Business Questions

1. How frequently do customers place repeat orders?
2. How do reorder intervals vary across customer groups?
3. Which customers show signs of declining ordering activity?
4. Which departments and aisles contribute most to repeat purchases?
5. What customer segments could benefit from reorder nudges?
6. When do customers historically tend to place orders?

## Technology Stack

Python, Pandas, MySQL 8.0, Excel, Power BI, Git and GitHub.

## Scope

This project focuses on customer retention analytics, reorder behaviour, customer segmentation and business recommendations. It does not claim to measure actual notification effectiveness without an experiment.
