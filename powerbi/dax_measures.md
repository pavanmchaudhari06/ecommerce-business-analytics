# DAX measure starter pack

Assumed model: `FactOrderItems` (one row/order line), `FactOrders` (one row/order), dimensions for customer/product/seller/date, and `FactPayments`.

```dax
Item Revenue = SUM(FactOrderItems[item_revenue])
Freight Revenue = SUM(FactOrderItems[freight_value])
Orders = DISTINCTCOUNT(FactOrderItems[order_id])
Customers = DISTINCTCOUNT(FactOrderItems[customer_unique_id])
Average Order Value = DIVIDE([Item Revenue], [Orders])
Units Sold = COUNTROWS(FactOrderItems)
Repeat Customers = COUNTROWS(FILTER(VALUES(FactOrderItems[customer_unique_id]), CALCULATE(DISTINCTCOUNT(FactOrderItems[order_id])) >= 2))
Repeat Customer Rate = DIVIDE([Repeat Customers], [Customers])
Average Review Score = AVERAGE(FactOrders[review_score])
Late Orders = CALCULATE(DISTINCTCOUNT(FactOrders[order_id]), FactOrders[is_late] = TRUE())
Late Delivery Rate = DIVIDE([Late Orders], DISTINCTCOUNT(FactOrders[order_id]))
Average Delivery Days = AVERAGE(FactOrders[delivery_days])
```

Use the one-row-per-order table for delivery and review metrics; joining to order items can multiply order-level values.
