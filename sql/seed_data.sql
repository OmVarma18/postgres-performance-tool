-- Seed Data Generation (1M+ Rows)

-- Seed Users (100,000 users)
INSERT INTO users (username, email)
SELECT 
    'user_' || i,
    'user_' || i || '@example.com'
FROM generate_series(1, 100000) AS i;

-- Seed Products (1,000 products)
INSERT INTO products (name, category, price, stock_quantity)
SELECT 
    'product_' || i,
    (ARRAY['Electronics', 'Books', 'Clothing', 'Home', 'Beauty'])[floor(random() * 5 + 1)],
    (random() * 1000)::numeric(10,2),
    floor(random() * 500)
FROM generate_series(1, 1000) AS i;

-- Seed Orders (1,000,000 orders)
INSERT INTO orders (user_id, total_amount, status)
SELECT 
    floor(random() * 100000 + 1),
    (random() * 500)::numeric(10,2),
    (ARRAY['pending', 'shipped', 'delivered', 'cancelled'])[floor(random() * 4 + 1)]
FROM generate_series(1, 1000000) AS i;

-- Seed Transactions (1,000,000 transactions)
INSERT INTO transactions (order_id, payment_method, amount)
SELECT 
    i,
    (ARRAY['Credit Card', 'PayPal', 'Stripe', 'Bank Transfer'])[floor(random() * 4 + 1)],
    o.total_amount
FROM generate_series(1, 1000000) AS i
JOIN orders o ON o.order_id = i;

ANALYZE;
