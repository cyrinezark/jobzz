import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_NAME = os.getenv("POSTGRES_DB")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        dbname=DB_NAME,
    )

def transform():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, payload FROM raw_jobs")
    rows = cur.fetchall()

    inserted = 0 
    skipped = 0

    for raw_id, payload in rows:
        job_id = payload.get("id")
        title = payload.get("title")

        if not job_id or not title:
            skipped += 1 
            continue #data check if row missing then skip

        company = payload.get("company", {}).get("display_name")
        location = payload.get("location", {})
        city = location.get("display_name")

        salary_min = payload.get("salary_min")
        salary_max = payload.get("salary_max")
        contract_type = payload.get("contract_type")
        contract_time = payload.get("contract_time")
        category = payload.get("category", {}).get("label")
        created_date = payload.get("created", "")[:10] or None
        description = payload.get("description")

        cur.execute(
            """
            INSERT INTO fact_jobs (
                job_id, title, company, city, salary_min, salary_max,
                contract_type, contract_time, category, created_date, description
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (job_id) DO NOTHING
            """,
            (job_id, title, company, city, salary_min, salary_max,
             contract_type, contract_time, category, created_date, description),
        )
        inserted += 1

    conn.commit()
    cur.close()
    conn.close()

    print(f"Processed {len(rows)} raw rows: {inserted} inserted/attempted, {skipped} skipped (missing data)")


if __name__ == "__main__":
    transform()