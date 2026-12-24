-- Category and state revenue
SELECT category,SUM(item_revenue) revenue FROM analytics.vw_delivered_order_items GROUP BY category ORDER BY revenue DESC;
SELECT customer_state,SUM(item_revenue) revenue,COUNT(DISTINCT order_id) orders FROM analytics.vw_delivered_order_items GROUP BY customer_state ORDER BY revenue DESC;
-- Repeat customer rate
WITH c AS(SELECT customer_unique_id,COUNT(DISTINCT order_id) n FROM analytics.vw_order_base WHERE customer_unique_id IS NOT NULL GROUP BY customer_unique_id) SELECT COUNT(*) customers,COUNT(*) FILTER(WHERE n>=2) repeat_customers,ROUND(100.0*COUNT(*) FILTER(WHERE n>=2)/NULLIF(COUNT(*),0),2) repeat_customer_pct FROM c;
-- Seller delivery; minimum 10 delivered order lines
SELECT seller_id,COUNT(*) line_items,ROUND(AVG(delivery_days)::numeric,2) avg_delivery_days,ROUND(100.0*AVG(is_late::int),2) late_pct FROM analytics.vw_delivered_order_items GROUP BY seller_id HAVING COUNT(*)>=10 ORDER BY avg_delivery_days DESC;
-- Delivery and review association (descriptive)
WITH d AS(SELECT order_id,CASE WHEN delivered_ts>estimated_delivery_ts THEN 'Late' WHEN delivered_ts IS NOT NULL THEN 'On time' ELSE 'Unknown' END delivery_group FROM analytics.vw_order_base),r AS(SELECT order_id,AVG(review_score::numeric) review_score FROM reviews GROUP BY order_id) SELECT d.delivery_group,ROUND(AVG(r.review_score),2) avg_review_score,COUNT(r.review_score) reviewed_orders FROM d LEFT JOIN r USING(order_id) GROUP BY d.delivery_group;
-- Payment usage
SELECT payment_type,COUNT(DISTINCT order_id) orders,SUM(payment_value::numeric) payment_value FROM payments GROUP BY payment_type ORDER BY orders DESC;
-- Customer revenue bands
WITH c AS(SELECT customer_unique_id,SUM(item_revenue) revenue FROM analytics.vw_delivered_order_items WHERE customer_unique_id IS NOT NULL GROUP BY customer_unique_id) SELECT CASE WHEN revenue>=500 THEN 'High value (>=500)' WHEN revenue>=200 THEN 'Mid value (200-499.99)' ELSE 'Lower value (<200)' END segment,COUNT(*) customers,SUM(revenue) segment_revenue FROM c GROUP BY 1 ORDER BY segment_revenue DESC;
