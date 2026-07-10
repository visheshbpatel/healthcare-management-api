from fastapi import APIRouter

router = APIRouter(
    prefix="/patient",
    tags=["Patients"]
)

@router.get("/")
def get_patients():
    return{
        "message":"Patients endpoint is working"
    }