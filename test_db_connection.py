
from sqlalchemy import text

from backend.app.database.connection import engine


try:
    with engine.connect() as connection:

        # Check PostgreSQL version
        result = connection.execute(text("SELECT version()"))
        database_version = result.scalar()

        print("Database connection successful!")
        print("PostgreSQL version:", database_version)

        # Check database, user, and schema
        result = connection.execute(
            text(
                "SELECT current_database(), "
                "current_user, current_schema()"
            )
        )

        database_details = result.fetchone()

        print("\nDatabase details:")
        print("Database:", database_details[0])
        print("User:", database_details[1])
        print("Schema:", database_details[2])

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)