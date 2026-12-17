
from backend.app.database.session import SessionLocal
from backend.app.models import Patient


db = SessionLocal()

try:
    patients = db.query(Patient).all()

    for patient in patients:
        print("Patient ID:", patient.id)
        print("Patient Code:", patient.patient_code)
        print("Patient Name:", patient.full_name)
        print("Date of Birth:", patient.date_of_birth)
        print("------------------------")

except Exception as error:
    print("Error retrieving patients:", error)

finally:
    db.close()