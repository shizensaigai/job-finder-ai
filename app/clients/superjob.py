import os,httpx
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('SUPERJOB_APP_ID')
API_URL = "https://api.superjob.ru/2.0/vacancies/"

def fetch_vacancies(query: str, count: int = 10):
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