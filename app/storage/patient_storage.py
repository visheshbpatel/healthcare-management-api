import json
from pathlib import Path


DATA_FILE = Path("app/data/patients.json")

def load_patients()-> dict:
    """
    load all the patients from the JSON file
    """

    if not DATA_FILE.exists():
        return {}

    with open(DATA_FILE, 'r') as f:
        return json.load(f)



def save_patients(patients:dict) -> None:
    """
    Save all patients to the JSON file
    """

    with open(DATA_FILE, 'w') as f:
        json.dump(patients, f, indent=4)