from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)
payload = {
    "query": "Python backend",
    "experience": 1,
    "salary": 100000
}

payload_empty = {
    "query": "",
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
    assert response.json() == {**payload, "area": None, "remote": None}

def test_vacancies_model():
    response = client.post("/vacancies/search",json=payload_empty)
    assert response.status_code == 422