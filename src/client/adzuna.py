import os
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

job_names = ["data scientist", "data engineer", "data analyst", "alternance"]
max_pages = 50
country = "fr" 

def fetch_adzuna_jobs(job_names, page):
    url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/{page}"
    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "results_per_page": 10,
        "what": job_names,
        "where": "marseille",
    }
    response = requests.get(url, params=params)
    print(response.text)
    response.raise_for_status()
    return response.json()