from datetime import date

from backend.app.database.session import SessionLocal
from backend.app.models import Patient

db = SessionLocal()

try:
    patient = Patient(
        patient_code="SYN-P001",
        full_name="Rahul Sharma",
        date_of_birth=date(1998, 5, 15)
    )

    db.add(patient)
    db.commit()
    db.refresh(patient)

    print("Patient created successfully!")
    print("Patient ID:", patient.id)
    print("Patient Code:", patient.patient_code)
    print("Patient Name:", patient.full_name)

except Exception as error:
    db.rollback()
    print("Error creating patient:", error)

finally:
    db.close()