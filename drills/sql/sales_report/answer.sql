SELECT
    stores.store_id,
    stores.name,
    COUNT(orders.order_id) AS orders_count,
    COUNT(DISTINCT orders.buyer_id) AS buyers_count,
    COUNT(orders.order_id) - COUNT(orders.amount_rub) AS unknown_count,
    COALESCE(SUM(orders.amount_rub), 0) AS revenue,
    stores.plan_rub,
    CASE
        WHEN stores.plan_rub - COALESCE(SUM(orders.amount_rub), 0) < 0 THEN 0
        ELSE stores.plan_rub - COALESCE(SUM(orders.amount_rub), 0)
    END AS remaining_rub,
    CASE
        WHEN COALESCE(SUM(orders.amount_rub), 0) >= stores.plan_rub THEN 1
        ELSE 0
    END AS plan_met
FROM stores
LEFT JOIN orders
    ON orders.store_id = stores.store_id
    AND orders.day BETWEEN '2026-12-23' AND '2026-12-29'
    AND orders.status = 'paid'
GROUP BY stores.store_id
ORDER BY revenue DESC, stores.store_id ASC;
