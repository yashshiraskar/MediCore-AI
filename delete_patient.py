
from backend.app.database.session import SessionLocal
from backend.app.models import Patient


db = SessionLocal()

try:
    patient = db.query(Patient).filter(
        Patient.patient_code == "SYN-P001"
    ).first()

    if patient:
        db.delete(patient)
        db.commit()

        print("Patient deleted successfully!")
        print("Deleted Patient Code:", patient.patient_code)

    else:
        print("Patient not found!")

except Exception as error:
    db.rollback()
    print("Error deleting patient:", error)

finally:
    db.close()