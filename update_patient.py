
from backend.app.database.session import SessionLocal
from backend.app.models import Patient


db = SessionLocal()

try:
    patient = db.query(Patient).filter(
        Patient.patient_code == "SYN-P001"
    ).first()

    if patient:
        patient.full_name = "Rahul Sharma Updated"

        db.commit()
        db.refresh(patient)

        print("Patient updated successfully!")
        print("Patient ID:", patient.id)
        print("Updated Name:", patient.full_name)

    else:
        print("Patient not found!")

except Exception as error:
    db.rollback()
    print("Error updating patient:", error)

finally:
    db.close()