import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
import json
import time

from db import execute_query, execute_script
from analyzer import QueryAnalyzer

app = typer.Typer()
console = Console()

@app.command()
def status():
    """
    Shows a dashboard of database health metrics.
    """
    console.print(Panel("[bold cyan]PostgreSQL Performance Dashboard[/bold cyan]"))
    
    # Cache Hit Ratio
    cache = execute_query("SELECT * FROM view_cache_hit_ratio")
    if cache:
        ratio = cache[0][2]
        color = "green" if ratio > 95 else "yellow" if ratio > 80 else "red"
        console.print(f"Cache Hit Ratio: [{color}]{ratio}%[/{color}]")

    # Slowest Queries
    console.print("\n[bold]Top 5 Slowest Queries:[/bold]")
    slow_queries = execute_query("SELECT query, calls, mean_exec_time_ms FROM view_slow_queries LIMIT 5")
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Query Snippet", width=40)
    table.add_column("Calls", justify="right")
    table.add_column("Mean Time (ms)", justify="right")

    for q, calls, m_time in slow_queries:
        table.add_row(q[:37] + "...", str(calls), f"{m_time:.2f}")
    console.print(table)

@app.command()
def analyze(sql: str):
    """
    Analyzes a specific query's execution plan.
    """
    console.print(f"[yellow]Analyzing Query:[/yellow] {sql}\n")
    
    explain_query = f"EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {sql}"
    try:
        raw_result = execute_query(explain_query)
        metrics = QueryAnalyzer.parse_explain_json(raw_result[0][0])
        
        # Display Metrics
        table = Table(title="Execution Metrics")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="magenta")
        
        table.add_row("Execution Time", f"{metrics['execution_time_ms']:.2f} ms")
        table.add_row("Planning Time", f"{metrics['planning_time_ms']:.2f} ms")
        table.add_row("Total Cost", str(metrics['total_cost']))
        table.add_row("Actual Rows", str(metrics['actual_rows']))
        table.add_row("Estimated Rows", str(metrics['estimated_rows']))
        table.add_row("Scan Type", metrics['scan_type'])
        
        console.print(table)
        
        # Recommendations
        recs = QueryAnalyzer.get_recommendation(metrics)
        console.print("\n[bold green]Recommendations:[/bold green]")
        for r in recs:
            console.print(f"- {r}")
            
    except Exception as e:
        console.print(f"[red]Error analyzing query: {e}[/red]")

@app.command()
def benchmark(sql: str, iterations: int = 5):
    """
    Runs a query multiple times and shows performance consistency.
    """
    console.print(f"[yellow]Benchmarking Query ({iterations} runs):[/yellow] {sql}\n")
    
    times = []
    with Live(console=console, refresh_per_second=4) as live:
        for i in range(iterations):
            start = time.time()
            execute_query(sql)
            end = time.time()
            duration = (end - start) * 1000
            times.append(duration)
            live.update(f"Run {i+1}/{iterations}: {duration:.2f} ms")

    avg = sum(times) / len(times)
    min_t = min(times)
    max_t = max(times)
    
    console.print(f"\n[bold cyan]Results:[/bold cyan]")
    console.print(f"Average: {avg:.2f} ms")
    console.print(f"Min: {min_t:.2f} ms")
    console.print(f"Max: {max_t:.2f} ms")

@app.command()
def compare(sql: str):
    """
    Runs a comparison (Pre-index vs Post-index) and generates a report.
    Note: Requires applying optimize.sql manually between steps if needed, 
    but this command automates the data capture.
    """
    console.print("[bold yellow]Step 1: Capturing Baseline (Pre-Optimization)...[/bold yellow]")
    explain_query = f"EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {sql}"
    before_raw = execute_query(explain_query)
    before_metrics = QueryAnalyzer.parse_explain_json(before_raw[0][0])
    
    console.print(f"Current Execution Time: {before_metrics['execution_time_ms']:.2f} ms")
    
    apply = typer.confirm("Do you want to apply the optimized indexes from sql/optimize.sql now?")
    if apply:
        execute_script("../sql/optimize.sql")
        console.print("[green]Indexes applied and statistics updated.[/green]")
        
        console.print("\n[bold yellow]Step 2: Capturing Post-Optimization Metrics...[/bold yellow]")
        after_raw = execute_query(explain_query)
        after_metrics = QueryAnalyzer.parse_explain_json(after_raw[0][0])
        
        console.print(f"New Execution Time: {after_metrics['execution_time_ms']:.2f} ms")
        
        from reporter import generate_report
        generate_report(sql, before_metrics, after_metrics)
    else:
        console.print("[red]Comparison aborted.[/red]")

if __name__ == "__main__":
    app()
