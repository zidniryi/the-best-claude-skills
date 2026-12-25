CREATE TABLE customers (id bigint PRIMARY KEY, email text NOT NULL, country text, deleted_at timestamptz);
CREATE TABLE orders (id bigint PRIMARY KEY, customer_id bigint REFERENCES customers, status text, total numeric, created_at timestamptz NOT NULL);
CREATE TABLE blocklist (customer_id bigint);  -- nullable, some rows are NULL
CREATE INDEX orders_customer_created ON orders (customer_id, created_at);
CREATE INDEX customers_email ON customers (email);
-- orders: 30M rows, customers: 2M rows
