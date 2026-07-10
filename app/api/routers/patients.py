from fastapi import APIRouter

from app.models.patient import Patient
from app.schemas.patient import PatientCreate, PatientResponse
from app.storage.patient_storage import load_patients, save_patients


router = APIRouter(
    prefix="/patient",
    tags=["Patients"]
)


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

    return {
        "patient_id": patient_id,
        "message": "Patient created successfully"
    }


@router.get(
    "/",
    response_model=list[PatientResponse]
)
def get_patients():

    patients = load_patients()

    return list(patients.values())