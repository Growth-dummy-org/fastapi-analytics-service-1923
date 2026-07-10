from pydantic import BaseModel


class Analytics(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
