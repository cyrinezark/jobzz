import os
import json
import requests
from dotenv import load_dotenv

load_dotenv() 

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

url = "https://api.adzuna.com/v1/api/jobs/us/search/1"
params = {
    "app_id": APP_ID,
    "app_key": APP_KEY,
    "results_per_page": 10,
    "what": "data engineer",
}

response = requests.get(url, params=params)
response.raise_for_status()

data = response.json()
print(json.dumps(data, indent=2))