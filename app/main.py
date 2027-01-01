from fastapi import FastAPI, HTTPException
from app.schemas.vacancy import Vacancy
from fastapi import status
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Job Finder AI is running!"}

@app.post("/vacancies/search", status_code=status.HTTP_200_OK)
def post_vacancies(vacancy: Vacancy,) -> Vacancy:
    if vacancy.query:
        return vacancy.model_validate(Vacancy)
    else:
        raise HTTPException(status_code=422, detail="empty query")