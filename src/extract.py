import os
import json
from datetime import date 
from client.adzuna import (
    fetch_adzuna_jobs,
    job_names,
    max_pages,
)

def extract():
    all_jobs = []

    for term in job_names:
        page = 1

        while page <= max_pages:
            data = fetch_adzuna_jobs(term, page)
            results = data["results"]

            if not results:
                print(f"{term} - page {page}: no more results, stopping.")
                break

            all_jobs.extend(results)
            print(f"{term} - page {page}: got {len(results)} results")

            page += 1

    os.makedirs("data/raw", exist_ok=True)

    today = date.today().isoformat()
    output_path = f"data/raw/jobs_{today}.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_jobs, f, indent=2, ensure_ascii=False)

    print(f"\nSaved {len(all_jobs)} total postings to {output_path}")


if __name__ == "__main__":
    extract()