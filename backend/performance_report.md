# PostgreSQL Performance Comparison Report
Generated on: 2026-02-20 20:03:31

## Query Analyzed
```sql
SELECT * FROM orders JOIN users ON orders.user_id = users.user_id WHERE orders.total_amount > 400
```

## Performance Metrics Comparison

| Metric | Before Optimization | After Optimization | Change |
| :--- | :--- | :--- | :--- |
| **Execution Time** | 289.97 ms | 195.03 ms | +32.74% |
| **Planning Time** | 1.26 ms | 0.61 ms | - |
| **Total Cost** | 28713.83 | 22408.83 | - |
| **Scan Type** | Hash Join | Hash Join | - |

## Analysis
The execution time decreased from **289.97 ms** to **195.03 ms**, representing a **32.74% improvement**.

### Recommendation Status
- **Before:** Query looks optimized for the current dataset.
- **After:** Query looks optimized for the current dataset.
