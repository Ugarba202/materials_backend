from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func
from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    # Primary identifier (UUID string later)
    id = Column(String, primary_key=True, index=True)

    # Academic Identity
    registration_number = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False)

    faculty = Column(String, nullable=False)
    department = Column(String, nullable=False)
    level = Column(String, nullable=False)

    program_type = Column(String, nullable=False)  # Diploma / Undergraduate

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
