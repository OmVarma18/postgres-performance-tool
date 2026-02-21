# PostgreSQL Performance CLI Tool

A powerful terminal-based tool for database administrators and backend engineers to benchmark, analyze, and optimize PostgreSQL query performance.

## 🚀 Features

- **Health Dashboard:** Live view of cache hit ratios and slowest queries.
- **Query Analysis:** Detailed breakdown of execution plans (`EXPLAIN ANALYZE`).
- **Benchmarking:** Run queries multiple times to measure performance consistency.
- **Optimization Comparison:** Automated "Before vs After" reports for index optimization.
- **Rich Terminal UI:** Beautifully formatted tables and panels using `rich`.

## 🛠️ Tech Stack

- **Database:** PostgreSQL (14+)
- **Environment:** Python (uv package manager)
- **Database Driver:** Psycopg2
- **CLI Framework:** Typer
- **UI/Formatting:** Rich

## 📋 Prerequisites

### 1. Enable `pg_stat_statements`
This tool requires the `pg_stat_statements` extension to track slow queries.

Edit your `postgresql.conf`:
```ini
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.track = all
```
**Restart your PostgreSQL service** after making these changes.

### 2. Create the Extension
Run this in your PostgreSQL console:
```sql
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
```

## 🏗️ Setup & Installation

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Install dependencies using uv:**
   ```bash
   uv sync
   ```

3. **Configure Database Connection:**
   The tool uses environment variables for configuration. You can edit `backend/db.py` directly or set them:
   - `DB_NAME` (default: postgres)
   - `DB_USER` (default: postgres)
   - `DB_PASSWORD` (default: postgres)
   - `DB_HOST` (default: localhost)

4. **Initialize Schema & Seed Data (1M+ Rows):**
   ```bash
   uv run setup_db.py
   ```

## ⌨️ CLI Usage

Navigate to `backend/` and run the following commands:

### Check Database Health
```bash
uv run cli.py status
```

### Analyze a Specific Query
```bash
uv run cli.py analyze "SELECT * FROM orders WHERE total_amount > 450"
```

### Benchmark Query Performance
```bash
uv run cli.py benchmark "SELECT count(*) FROM transactions"
```

### Run Performance Comparison
Capture baseline, apply indexes from `sql/optimize.sql`, and generate a report.
```bash
uv run cli.py compare "SELECT * FROM orders JOIN users ON orders.user_id = users.user_id WHERE orders.total_amount > 400"
```

## 📁 Project Structure

```
postgres-performance-tool/
├── backend/
│   ├── cli.py         # Main CLI Entry Point
│   ├── db.py          # Database Connection Pool
│   ├── analyzer.py    # Query Plan Analysis Logic
│   ├── reporter.py    # Markdown Report Generator
│   └── setup_db.py    # Database Initialization Script
├── sql/
│   ├── schema.sql           # Table Definitions
│   ├── seed_data.sql        # 1M Row Generator
│   ├── monitoring_views.sql # DB Performance Views
│   └── optimize.sql         # Recommended Indexes
└── README.md
```
