from fastapi import FastAPI,Path,HTTPException
import json
app = FastAPI()

def load_data():
    with open('patients.json','r') as file:
        data = json.load(file)
    return data
@app.get("/")
def home():
    return {"message":"Hello, World!"}
@app.get("/about")
def about():
    return {"message":"well come to my web page"}

@app.get("/view")
def get_patients():
    data = load_data()
    return data
@app.get("/pat/{patient_id}")
def veiw_patient(patient_id: int=Path(..., description="The ID of the patient to retrieve",example=1,ge=0)):
    data = load_data()
    for patient in data["patients"]:
        if patient["id"] == patient_id:
            return patient
    raise HTTPException(status_code=404, detail="Patient not found")
