-- Fictional schema/query example; contains no real credentials or data.
SELECT
    customer_id,
    COUNT(*) AS order_count,
    SUM(total_amount) AS lifetime_value
FROM demo_orders
WHERE order_status = 'completed'
  AND created_at >= DATE '2026-01-01'
GROUP BY customer_id
HAVING SUM(total_amount) > 1000
ORDER BY lifetime_value DESC;
