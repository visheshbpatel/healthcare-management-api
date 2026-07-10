from fastapi import APIRouter

from app.schemas.patient import PatientCreate
from app.storage.patient_storage import load_patients, save_patients
from app.models.patient import Patient

router = APIRouter(
    prefix="/patient",
    tags=["Patients"]
)

@router.get("/")
def get_patients():
    return{
        "message":"Patients endpoint is working"
    }


@router.post("/")
def create_patient(patient: PatientCreate):
    
    patients = load_patients()

    patient_id = f"P{len(patients)+1:03}"

    patient_model = Patient(
        patient_id=patient_id,
        **patient.model_dump()
    )

    patients[patient_id] = patient_model.model_dump(mode="json")

    save_patients(patients)

    return{
        "patient_id":patient_id,
        "message":"Patient created successfully"
    }
