import json
from clean_data import clean_jobs
from api import get_jobs
from datetime import datetime, timezone
from database_connection import create_connection

# this functions takes tehe job listings recevied and saves to a file .json

def save_jobs(jobs, filename="jobs.json"):

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(jobs, file, indent=4)

    print(f"Saved {len(jobs)} jobs to {filename}")



