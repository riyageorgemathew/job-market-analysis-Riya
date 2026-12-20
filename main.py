from api import get_jobs
from clean_data import clean_jobs
from data_storage import insert_jobs

# Get search information from the user
search_term = input("Enter job title: ")
location = input("Enter location: ")

# Retrieve jobs from Adzuna API
jobs = get_jobs(search_term, location)

#print(f"Retrieved {len(jobs)} jobs from Adzuna")

# Clean the job listings
cleaned_jobs = clean_jobs(jobs)

# Insert cleaned jobs into MySQL
insert_jobs(cleaned_jobs)