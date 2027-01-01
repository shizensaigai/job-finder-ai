from fastapi import FastAPI, HTTPException
from app.schemas.vacancy import Vacancy
from fastapi import status
from app.services.search_service import search_vacancies


app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Job Finder AI is running!"}

@app.post("/vacancies/search", status_code=status.HTTP_200_OK)
def post_vacancies(vacancy: Vacancy):
    return search_vacancies(vacancy)