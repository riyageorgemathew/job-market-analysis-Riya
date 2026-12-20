from api import get_jobs
from database_connection import create_connection
from datetime import datetime, timezone

def clean_jobs(jobs):# makes consistent formating
    cleaned_jobs = []

    collected_at = datetime.now(timezone.utc).isoformat()
    for job in jobs:
        cleaned_job = {
            "job_id": job.get("id"),
            "title": job.get("title"),
            "company": (job.get("company") or {}).get("display_name"),
            "location": (job.get("location") or {}).get("display_name"),
            "date_posted": job.get("created"),
            "salary_min": job.get("salary_min"),
            "salary_max": job.get("salary_max"),
            "salary_is_predicted": job.get("salary_is_predicted"),
            "category": (job.get("category") or {}).get("label"),
            "contract_type": job.get("contract_type"),
            "contract_time": job.get("contract_time"),
            "description": job.get("description"),
            "job_url": job.get("redirect_url"),
            "collected_at": collected_at,
            "raw_data": job
        }

        cleaned_jobs.append(cleaned_job)

    return cleaned_jobs
