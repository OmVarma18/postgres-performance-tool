-- Optimization: Adding Indexes
-- 1. Index on users(user_id) is already there (Primary Key)
-- 2. Index on orders(user_id) for faster JOINs
CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id);
-- 3. Index on orders(total_amount) for faster filtering
CREATE INDEX IF NOT EXISTS idx_orders_total_amount ON orders(total_amount);
-- 4. Index on transactions(order_id) for JOINs
CREATE INDEX IF NOT EXISTS idx_transactions_order_id ON transactions(order_id);
-- 5. Index on products(category) if we frequently filter by category
CREATE INDEX IF NOT EXISTS idx_products_category ON products(category);
-- Update statistics
ANALYZE;