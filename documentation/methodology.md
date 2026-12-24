# Methodology

1. Download the original Olist CSV package and keep raw files unchanged in `data/raw/`.
2. Profile row counts, data types, missing values, duplicate keys, timestamps and referential integrity.
3. Parse timestamps and translate category names while preserving meaningful nulls.
4. Use order-item grain for product revenue and order grain for delivery/review metrics. Use `customer_unique_id` for repeat-purchase analysis.
5. Calculate sales from item `price`; report freight separately and analyze payment records independently.
6. Treat delivery/review comparisons as descriptive, not causal. Record denominators and exclusions for every KPI.
