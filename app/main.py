from fastapi import FastAPI
from app.schemas.vacancy import Vacancy
from fastapi import status
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Job Finder AI is running!"}

@app.post("/vacancies/search")
def post_vacancies(vacancy: Vacancy,) -> Vacancy:
    if vacancy.query:
        return vacancy.model_validate()
    else:
        raise status.HTTP_422_UNPROCESSABLE_CONTENT