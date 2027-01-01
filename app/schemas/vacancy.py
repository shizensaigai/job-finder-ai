from pydantic import BaseModel, Field


class Vacancy(BaseModel):
    query: str = Field(min_length=1)
    experience: int | None = None
    area: str | None = None
    salary: int = Field(ge=0, default=None)
    remote: bool | None = None