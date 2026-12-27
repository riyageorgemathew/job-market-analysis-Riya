from api import get_jobs
from clean_data import clean_jobs
import pandas as pd

from data_analysis import (
    average_salary_by_title,
    most_common_skills,
    most_common_locations,
    most_listed_companies
)

# Get search information from the user
search_term = input("Enter job title: ")
location = input("Enter location: ")

# Retrieve jobs from Adzuna API
jobs = get_jobs(search_term, location)

# Clean the job listings
cleaned_jobs = clean_jobs(jobs)

# Convert listings into a DataFrame
df = pd.DataFrame(cleaned_jobs)

# Run data analysis
salary_by_title = average_salary_by_title(df)
common_skills = most_common_skills(df)
common_locations = most_common_locations(df)
listed_companies = most_listed_companies(df)

# Display analysis results
print("\nAverage Salary by Job Title:")
print(salary_by_title)

print("\nMost Common Skills:")
print(common_skills)

print("\nMost Common Job Locations:")
print(common_locations)

print("\nCompanies with the Most Job Listings:")
print(listed_companies)
