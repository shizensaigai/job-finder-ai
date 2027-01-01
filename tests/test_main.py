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

payload_whitespaces = {
    "query": "    ",
    "experience": 1,
    "salary": 100000
}

payload_negative_salary = {
    "query": "Python backend",
    "experience": 1,
    "salary": -1
}

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Job Finder AI is running!"}

def test_vacancies_search():
    response = client.post("/vacancies/search", json=payload)
    assert response.status_code == 200
    assert response.json() == {**payload, "area": None, "remote": None}

def test_vacancies_search_empty_query():
    response = client.post("/vacancies/search", json=payload_empty)
    assert response.status_code == 422

def test_vacancies_search_query_whitespaces():
    response = client.post("/vacancies/search", json=payload_whitespaces)
    assert response.status_code == 422

def test_vacancies_search_negative_salary():
    response = client.post("/vacancies/search", json=payload_negative_salary)
    assert response.status_code == 422