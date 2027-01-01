from fastapi.testclient import TestClient
from app.main import app
from app.schemas.vacancy import Vacancy

client = TestClient(app)
payload = {
    "query": "Python backend",
    "experience": 1,
    "salary": 100000
}

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Job Finder AI is running!"}

def test_vacancies_search():
    response = client.post("/vacancies/search", json=payload)
    assert response.status_code == 200
    assert response.json() == {**payload, "area": None, "remote":None}