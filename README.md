# Login Threat Dashboard

Finds suspicious login activity using Python, PostgreSQL and SQL.
**All data is synthetic**, with attacks planted on purpose.

![Dashboard](outputs/dashboard.png)

## What it does
1. Generates login records with duplicates, blank cities and mixed-case statuses
2. Cleans them with Pandas (5,199 raw rows to 5,099 clean)
3. Loads them into PostgreSQL
4. Detects brute force, password spraying and unusual night logins with SQL
5. Draws a dashboard with Matplotlib

## Results
All three planted attacks were detected. See [the incident report](docs/report.md).

## Run it
    pip install -r requirements.txt
    createdb logindb
    sh run_all.sh

On Windows, use Git Bash with Python and PostgreSQL on the PATH.

## Structure
- `scripts/` data generation, cleaning, dashboard
- `sql/` table load and detection queries
- `outputs/` query results and dashboard image
- `docs/` incident report and Power BI steps
