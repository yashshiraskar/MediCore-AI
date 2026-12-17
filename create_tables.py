
from backend.app.database.base import Base
from backend.app.database.connection import engine

# Import models so SQLAlchemy registers their tables
from backend.app.models import Patient

print("Creating database tables...")

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")