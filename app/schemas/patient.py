from pydantic import BaseModel, EmailStr
from datetime import date

from app.enums.gender import Gender
from app.enums.blood_group import BloodGroup
from app.models.address import Address
from app.models.emergency_contact import EmergencyContact


class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
    gender: Gender
    email: EmailStr
    phone_number: str
    blood_group: BloodGroup
    height_cm: float
    weight_kg: float
    occupation: str | None = None
    address: Address
    emergency_contact: EmergencyContact


class PatientCreate(PatientBase):
    pass


class PatientResponse(PatientBase):
    age:int
    bmi:float

