# Data dictionary

| Table | Grain | Main analytical use |
|---|---|---|
| orders | One row/order | Status and timestamps |
| order_items | One row/order line | Product, seller, price, freight |
| customers | One row/customer record | Location and unique customer key |
| products | One row/product | Product attributes/category |
| sellers | One row/seller | Seller location |
| payments | One row/payment record | Payment type, installments, value |
| reviews | One row/review record | Review score and timestamps |
| geolocation | ZIP-prefix lookup | Geographic mapping; duplicate prefixes possible |
| category_translation | One row/category translation | English category labels |

Validate actual source types and duplicate keys before creating relationships.
