import os 
import json 
import glob 
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_NAME = os.getenv("POSTGRES_DB")

def get_latest_json_file():
    files = sorted(glob.glob("data/raw/jobs_*.json"))
    if not files :
        raise FileNotFoundError("No JSON files found in data/raw/")
    return files [-1]

def load_raw():
    filepath = get_latest_json_file()
    print(f"Loading {filepath}...")

    with open(filepath, "r", encoding="utf-8") as f:
        jobs = json.load(f)

    conn =psycopg2.connect ( #connexion w postgres with the same credentials as docker 
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        dbname=DB_NAME,
    )
    cur = conn.cursor()

    inserted = 0
    for job in jobs: 
        cur.execute(
            "INSERT INTO raw_jobs (source, payload) VALUES (%s, %s)", #% place holder to fill safely the db !!!!
            ("adzuna", json.dumps(job)),
        )
        inserted += 1

    conn.commit() #postgres doesn't insert until commit
    cur.close()
    conn.close()

    print("Inserted {inserted} rows into raw_jobs")

if __name__ == "__main__":
    load_raw()
