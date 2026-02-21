import sys
import os
from rich.console import Console

# Add current directory to path so we can import db
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.db import execute_script

console = Console()

def setup():
    sql_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sql'))
    schema_file = os.path.join(sql_dir, 'schema.sql')
    seed_file = os.path.join(sql_dir, 'seed_data.sql')

    try:
        console.print("[yellow]Creating database schema...[/yellow]")
        execute_script(schema_file)
        console.print("[green]Schema created successfully![/green]")

        console.print("[yellow]Seeding data (this may take a minute for 1M+ rows)...[/yellow]")
        execute_script(seed_file)
        console.print("[green]Data seeding complete![/green]")

    except Exception as e:
        console.print(f"[red]Error during database setup: {e}[/red]")
        console.print("[bold yellow]Tip: Ensure your DB environment variables are set or your local PostgreSQL is running with 'postgres' user and password.[/bold yellow]")

if __name__ == "__main__":
    setup()
