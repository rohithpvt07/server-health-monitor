# Server Health Monitor

A Python tool that checks CPU, memory and disk usage, stores each reading in SQLite,
and flags an ALERT when any value crosses a limit. Runs in Docker. Cost: zero.

## Run without Docker
    pip install psutil
    python monitor.py
Stop with Ctrl+C.

## Run with Docker
    docker build -t health-monitor .
    docker run --rm -e LIMIT=50 -v health-data:/app/data health-monitor

## Put it on GitHub
Create an empty public repository named server-health-monitor, then:

    git init
    git add monitor.py Dockerfile README.md
    git commit -m "Add server health monitor"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/server-health-monitor.git
    git push -u origin main

## See the saved data
    python -c "import sqlite3; [print(r) for r in sqlite3.connect('data/health.db').execute(\"SELECT * FROM health WHERE status != 'OK'\")]"
(This reads the data from a run without Docker. Set LIMIT=1 to create test alerts.)

## Explain it in an interview
**30-second answer:** "I built a small monitoring tool in Python. Every few seconds it reads CPU,
memory and disk usage, saves them to a SQLite database and raises an alert above a set limit.
I packaged it with Docker so it runs the same way on any machine."

**Likely questions**
- Why monitoring? To catch problems such as a full disk before they cause downtime.
- Why SQLite? It is built into Python and needs no server.
- Why Docker? It bundles the code and its dependency together.
- Image vs container? An image is the template; a container is a running copy of it.
- What does -v do? It keeps the database after the container is removed.
- What does -e LIMIT=50 do? It changes the alert level without editing code.
- Does it monitor the host from Docker? Not fully: the disk figure is the container's filesystem.
- How would you improve it? Send email alerts, add a dashboard, run it on EC2, use CloudWatch.
