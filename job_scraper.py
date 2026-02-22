import requests
import os
from dotenv import load_dotenv
load_dotenv()

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
if not RAPIDAPI_KEY:
    print("❌ API key not loaded from .env")

def fetch_job_links(domain: str, is_internship: bool = False) -> list:
    url = "https://jsearch.p.rapidapi.com/search"
    querystring = {
        "query": f"{domain} internship" if is_internship else domain,
        "page": "1",
        "num_pages": "1"
    }
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    try:
        response = requests.get(url, headers=headers, params=querystring)
        response.raise_for_status()
        data = response.json()
        jobs = data.get("data", [])
        links = []
        for job in jobs[:5]:  # top 5 results
            title = job.get("job_title", "No title")
            link = job.get("job_apply_link", "")
            if link:
                links.append(f"[{title}]({link})")
        return links if links else ["No relevant job openings found."]
    except Exception as e:
        return [f"❌ Error fetching job listings: {str(e)}"]
