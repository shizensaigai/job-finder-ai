from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints


class Vacancy(BaseModel):
    query: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    experience: int | None = None
    area: str | None = None
    salary: int | None = Field(ge=0, default=None)
    remote: bool | None = None