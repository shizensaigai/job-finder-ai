from fastapi import FastAPI
from app.schemas.vacancy import Vacancy
from fastapi import status
from app.services.vacancy_service import search_vacancies
from app.clients.superjob import fetch_vacancies

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Job Finder AI is running!"}

@app.post("/vacancies/search", status_code=status.HTTP_200_OK)
def post_vacancies(vacancy: Vacancy):
    return search_vacancies(vacancy)

@app.get("/vacancies/search")
def get_vacancies_superjob(query: str, count: int = 10):
    return fetch_vacancies(query, count)