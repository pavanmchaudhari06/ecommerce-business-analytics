SELECT 'orders' table_name,COUNT(*) FROM orders UNION ALL SELECT 'order_items',COUNT(*) FROM order_items UNION ALL SELECT 'customers',COUNT(*) FROM customers UNION ALL SELECT 'products',COUNT(*) FROM products UNION ALL SELECT 'sellers',COUNT(*) FROM sellers UNION ALL SELECT 'payments',COUNT(*) FROM payments UNION ALL SELECT 'reviews',COUNT(*) FROM reviews;
SELECT COUNT(*) order_items_without_order FROM order_items i LEFT JOIN orders o USING(order_id) WHERE o.order_id IS NULL;
SELECT COUNT(*) orders_without_customer FROM orders o LEFT JOIN customers c USING(customer_id) WHERE c.customer_id IS NULL;
SELECT order_id,COUNT(*) FROM orders GROUP BY order_id HAVING COUNT(*)>1;
SELECT order_id,order_item_id,COUNT(*) FROM order_items GROUP BY order_id,order_item_id HAVING COUNT(*)>1;
