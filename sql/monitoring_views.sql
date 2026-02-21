-- Monitoring Views for Database Performance Analysis
-- 1. Slowest Queries (Top 10 by total execution time)
-- Note: Requires pg_stat_statements extension to be enabled
CREATE OR REPLACE VIEW view_slow_queries AS
SELECT query,
    calls,
    total_exec_time / 1000 AS total_exec_time_sec,
    mean_exec_time AS mean_exec_time_ms,
    rows,
    100.0 * total_exec_time / sum(total_exec_time) OVER () AS percentage_of_total
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 10;
-- 2. Index Usage Statistics
-- Identifies tables with high sequential scans (potential candidates for indexing)
CREATE OR REPLACE VIEW view_index_usage AS
SELECT relname AS table_name,
    seq_scan,
    seq_tup_read,
    idx_scan,
    idx_tup_fetch,
    CASE
        WHEN (seq_scan + idx_scan) = 0 THEN 0
        ELSE ROUND(100.0 * idx_scan / (seq_scan + idx_scan), 2)
    END AS index_usage_percentage
FROM pg_stat_user_tables
ORDER BY seq_scan DESC;
-- 3. Cache Hit Ratio
-- High hit ratio (>99%) is ideal for performance
CREATE OR REPLACE VIEW view_cache_hit_ratio AS
SELECT sum(heap_blks_read) as heap_read,
    sum(heap_blks_hit) as heap_hit,
    ROUND(
        100.0 * sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)),
        2
    ) as hit_ratio
FROM pg_statio_user_tables;