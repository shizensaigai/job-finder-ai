import os,httpx
from dotenv import load_dotenv

load_dotenv()
API_URL = "https://api.superjob.ru/2.0/vacancies/"

def fetch_vacancies(query: str, count: int = 10) -> dict:
    api_key = os.getenv('SUPERJOB_APP_ID')
    if not api_key or not api_key.strip():
        raise ValueError("SUPERJOB_APP_ID is not set")
    headers = {
        "X-Api-App-Id": api_key
    }
    params = {
        "keyword": query,
        "count": count
    }
    
    response = httpx.get(API_URL, headers=headers, params=params, timeout=15)
    
    response.raise_for_status()

    return response.json()["objects"]