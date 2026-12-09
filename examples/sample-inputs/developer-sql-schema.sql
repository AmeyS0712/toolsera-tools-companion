-- Fictional SQL schema
CREATE TABLE demo_customers (customer_id INTEGER PRIMARY KEY, display_name TEXT NOT NULL);
CREATE TABLE demo_orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES demo_customers(customer_id), order_total DECIMAL(10,2) NOT NULL CHECK (order_total >= 0));
