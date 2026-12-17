
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class PatientCreate(BaseModel):
    patient_code: str
    full_name: str
    date_of_birth: date


class PatientUpdate(BaseModel):
    full_name: str | None = None
    date_of_birth: date | None = None


class PatientResponse(BaseModel):
    id: int
    patient_code: str
    full_name: str
    date_of_birth: date
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)