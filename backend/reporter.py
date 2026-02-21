import os
import sys
from rich.console import Console
from datetime import datetime

# Add path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.db import execute_query
from backend.analyzer import QueryAnalyzer

console = Console()

def generate_report(query, before_metrics, after_metrics, report_path="performance_report.md"):
    improvement = ((before_metrics['execution_time_ms'] - after_metrics['execution_time_ms']) / before_metrics['execution_time_ms']) * 100
    
    report_content = f"""# PostgreSQL Performance Comparison Report
Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Query Analyzed
```sql
{query}
```

## Performance Metrics Comparison

| Metric | Before Optimization | After Optimization | Change |
| :--- | :--- | :--- | :--- |
| **Execution Time** | {before_metrics['execution_time_ms']:.2f} ms | {after_metrics['execution_time_ms']:.2f} ms | {improvement:+.2f}% |
| **Planning Time** | {before_metrics['planning_time_ms']:.2f} ms | {after_metrics['planning_time_ms']:.2f} ms | - |
| **Total Cost** | {before_metrics['total_cost']} | {after_metrics['total_cost']} | - |
| **Scan Type** | {before_metrics['scan_type']} | {after_metrics['scan_type']} | - |

## Analysis
The execution time decreased from **{before_metrics['execution_time_ms']:.2f} ms** to **{after_metrics['execution_time_ms']:.2f} ms**, representing a **{improvement:.2f}% improvement**.

### Recommendation Status
- **Before:** {", ".join(QueryAnalyzer.get_recommendation(before_metrics))}
- **After:** {", ".join(QueryAnalyzer.get_recommendation(after_metrics))}
"""
    
    with open(report_path, "w") as f:
        f.write(report_content)
    
    console.print(f"[green]Report generated: {report_path}[/green]")

if __name__ == "__main__":
    # Example usage for logic verification
    pass
