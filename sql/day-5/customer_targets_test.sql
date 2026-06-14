set nocount on;
go
use sql_learning;
go
SELECT
    c.customer_id,
    c.customer_name,
    t.target_amount,
    o.order_id,
    o.order_amount
FROM customers c
LEFT JOIN customer_targets t
    ON c.customer_id = t.customer_id
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
ORDER BY c.customer_id, o.order_id;
go

SELECT
    c.customer_id,
    c.customer_name,
    SUM(t.target_amount) AS total_target,
    SUM(o.order_amount) AS total_order
FROM customers c
LEFT JOIN customer_targets t
    ON c.customer_id = t.customer_id
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY c.customer_id;
go
