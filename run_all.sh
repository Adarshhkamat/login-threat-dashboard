#!/bin/sh
# Usage: sh run_all.sh   (needs a PostgreSQL database named logindb)
set -e
python scripts/1_make_data.py
python scripts/2_clean.py
psql -d logindb -v ON_ERROR_STOP=1 -f sql/1_load.sql
psql -d logindb -v ON_ERROR_STOP=1 -f sql/2_detect.sql
python scripts/3_dashboard.py
echo "Done. See the outputs folder."
