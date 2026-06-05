# Automated Pipeline Scheduler

A data engineering project that automatically runs a COVID data 
pipeline on a schedule using Python.

## What it does
- Fetches live COVID data for 231 countries from a public API
- Transforms and cleans the data using pandas
- Loads it into a SQLite database
- Runs automatically every minute (demo) or daily (production)
- Logs each run with timestamps

## Tech Stack
- Python
- Pandas
- Requests
- Schedule
- SQLite

## How to run
1. Install dependencies: `pip install requests pandas schedule`
2. Run the scheduler: `python pipeline.py`
3. Press Ctrl+C to stop

## How to change the schedule
```python
# Every minute (demo)
schedule.every(1).minutes.do(run_pipeline)

# Every day at 8am (production)
schedule.every().day.at("08:00").do(run_pipeline)

# Every hour
schedule.every().hour.do(run_pipeline)
```

## Key concepts demonstrated
- Functions in Python
- Pipeline scheduling
- Automated data ingestion
- Logging with timestamps