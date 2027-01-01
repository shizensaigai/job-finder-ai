from pydantic import BaseModel, Field


class Vacancy(BaseModel):
    query: str
    experience: int | None = None
    area: str | None = None
    salary: int = Field(gt=0, default=None)
    remote: bool | None = None