-- SQL: Instacart Repeat-Purchase & Replenishment Cadence Analysis
-- Expected tables: orders, order_products__prior, products, departments

-- 1. Department-level reorder rate & volume
SELECT
  d.department,
  COUNT(*) AS total_item_orders,
  SUM(op.reordered) AS reordered_items,
  ROUND(AVG(op.reordered) * 100.0, 2) AS reorder_rate_pct
FROM order_products__prior op
JOIN products p ON op.product_id = p.product_id
JOIN departments d ON p.department_id = d.department_id
GROUP BY d.department
ORDER BY reorder_rate_pct DESC;

-- 2. Reorder rate by customer order depth (habit-formation curve)
SELECT
  CASE
    WHEN o.order_number <= 3 THEN '1-3 orders (New)'
    WHEN o.order_number <= 10 THEN '4-10 orders (Growing)'
    ELSE '11+ orders (Habitual)'
  END AS customer_stage,
  COUNT(*) AS line_items,
  ROUND(AVG(op.reordered) * 100.0, 2) AS reorder_rate_pct
FROM order_products__prior op
JOIN orders o ON op.order_id = o.order_id
GROUP BY 1
ORDER BY reorder_rate_pct ASC;

-- 3. User-Item replenishment cadence trigger candidates
SELECT
  o.user_id,
  op.product_id,
  COUNT(*) AS times_ordered,
  ROUND(AVG(o.days_since_prior_order), 1) AS avg_cadence_days,
  MAX(o.order_number) AS last_order_number
FROM order_products__prior op
JOIN orders o ON op.order_id = o.order_id
WHERE o.days_since_prior_order IS NOT NULL
GROUP BY o.user_id, op.product_id
HAVING COUNT(*) >= 3
ORDER BY times_ordered DESC;
