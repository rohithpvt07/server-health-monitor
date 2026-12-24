# Server Health Monitor

A Python tool that checks CPU, memory and disk usage, stores each reading in SQLite,
and flags an ALERT when any value crosses a limit. Runs in Docker. Cost: zero.

## Run without Docker
    pip install psutil
    python monitor.py


## Run with Docker
    docker build -t health-monitor .
    docker run --rm -e LIMIT=50 -v health-data:/app/data health-monitor

## GitHub 
    git init
    git add monitor.py Dockerfile README.md
    git commit -m "Add server health monitor"
    git branch -M main
    git remote add origin https://github.com/rohithpvt07/server-health-monitor.git
    git push -u origin main

## See the saved data
    python -c "import sqlite3; [print(r) for r in sqlite3.connect('data/health.db').execute(\"SELECT * FROM health WHERE status != 'OK'\")]"
(This reads the data from a run without Docker. Set LIMIT=1 to create test alerts.)


