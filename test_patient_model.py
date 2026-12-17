
from backend.app.database.base import Base
from backend.app.models import Patient

print("Patient model imported successfully!")

print("\nRegistered database tables:")
print(Base.metadata.tables.keys())

print("\nPatient table columns:")

for column in Patient.__table__.columns:
    print(
        f"Name: {column.name} | "
        f"Type: {column.type} | "
        f"Primary Key: {column.primary_key}"
    )