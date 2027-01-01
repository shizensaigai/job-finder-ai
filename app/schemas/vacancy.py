from pydantic import BaseModel, Field


class Vacancy(BaseModel):
    query: str = Field(min_length=1)
    experience: int | None = None
    area: str | None = None
    salary: int = Field(gt=0, default=int | None)
    remote: bool | None = None