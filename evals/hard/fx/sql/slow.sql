-- "Customer lookup" screen, takes 9s. PostgreSQL 15. Parameters: :email (typed by support staff, any case), :page
SELECT c.id, c.email, o.id AS order_id, o.total, o.created_at
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id AND o.status = 'paid'
WHERE lower(c.email) = lower(:email)
  AND c.id NOT IN (SELECT customer_id FROM blocklist)
ORDER BY o.created_at DESC
LIMIT 50 OFFSET :page * 50;
