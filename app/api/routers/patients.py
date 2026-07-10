from fastapi import APIRouter, HTTPException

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

2
def get_patients():

    patients = load_patients()

    return list(patients.values())


@router.get(
    "/{patient_id}",
    response_model=PatientResponse,
    status_code=200
)
def get_patient(patient_id: str):

    patients = load_patients()

    if patient_id not in patients:
        raise HTTPException(
            status_code=404,
            detail="patient not found"
        )
    
    return patients[patient_id]


@router.put(
    "/{patinet_id}",
    response_model=PatientResponse,
    status_code=200
)
def update_patient(
    patient_id:str,
    patient: PatientCreate):

    patients = load_patients()

    if patient_id not in patients:
        raise HTTPException(
            status_code=502,
            detail="patient not exists"
        )
    
    updated_patient = Patient(
        patient_id=patient_id,
        **patient.model_dump()
    )

    patients[patient_id] = updated_patient.model_dump(mode="json")

    save_patients(patients)

    return updated_patient


@router.delete(
    "/{patient_id}",
    status_code=204
)
def delete_patient(patient_id:str):

    patients = load_patients()

    if patient_id not in patients:
        raise HTTPException(
            status_code=404,
            detail="patient not found"
        )
    
    del patients[patient_id]

    save_patients(patients)