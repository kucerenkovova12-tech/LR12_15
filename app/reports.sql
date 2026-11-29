SELECT p.id, p.name, SUM(oi.quantity) AS units, SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi
JOIN products p ON p.id = oi.product_id
WHERE oi.created_at >= :since
GROUP BY p.id, p.name
ORDER BY units DESC
LIMIT 5
