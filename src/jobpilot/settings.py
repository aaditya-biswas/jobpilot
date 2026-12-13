from datetime import time
from typing import Literal
from zoneinfo import ZoneInfo , ZoneInfoNotFoundError

from pydantic  import BaseModel, ConfigDict, EmailStr, Field, NonNegativeInt, field_validator, model_validator



Currency = Literal["INR", "USD", "EUR", "GBP", "SGD"]   # your list


def _clean(items : list[str]) -> list[str]:
    seen : set[str] = set()
    out : list[str] = []
    for string in items:
        string = string.strip()
        string = ' '.join(string.split())
        string = string.lower()
        if string and string not in seen:
            seen.add(string)
            out.append(string)
    return out


class Money(BaseModel):
    model_config = ConfigDict(extra='forbid')
    amount: int = Field(gt=0)
    currency : Currency
    
class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    # TUurns unknown keys ito error
    roles : list[str] = []
    locations : list[str] = ["remote india"]
    experience_years : tuple[NonNegativeInt, NonNegativeInt] = (0, 3)
    must_have : list[str] = []
    exclude_keywords : list[str] = []
    exclude_companies : list[str] = []
    display_currency : Currency = "INR"
    min_salary : Money | None = None 
    hours_per_year : int = Field(2080,ge=1000,le=3000)
    include_undisclosed_salary : bool = True
    min_score : int = Field(70, ge=0, le=100)
    top_n : int = Field(5, ge=1, le=20)
    resume_engine : Literal["latex", "html"]  = "latex"
    run_time : time = time(6, 0)
    timezone : str = "Asia/Kolkata"
    email_to : EmailStr | None = None
    github_user : str | None = None
    temperature : float = Field(0.2 , ge= 0, le= 1 )
    @field_validator('roles','locations','must_have','exclude_keywords', 'exclude_companies')
    @classmethod
    def _clean_lists(cls, v : list[str]) -> list[str]:
        return _clean(v)

    @field_validator('timezone')
    @classmethod
    def _valid_tz(cls,v : str) -> str:
        try:
            ZoneInfo(v)
        except (ZoneInfoNotFoundError,ValueError):
            raise ValueError(f"Unknown Time Zone {v!r}")
        return v

    @model_validator(mode='after')
    def _check_experience(self):
        lo,hi = self.experience_years
        if lo > hi:
            raise ValueError("Experience Years: Invalid Range (MIN > MAX)")
        return self 
    