from datetime import datetime
from enum import Enum

from . import db


class ComplaintStatus(Enum):
    DRAFT = "borrador"
    SUBMITTED = "enviado"
    IN_REVIEW = "en revisión"
    RESPONDED = "respondido"
    CLOSED = "cerrado"


class DataCategory(Enum):
    CONTACT = "contacto"
    FINANCIAL = "financiero"
    HEALTH = "salud"
    LOCATION = "ubicación"
    EMPLOYMENT = "laboral"
    OTHER = "otro"


class Person(db.Model):
    __tablename__ = "persons"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(30))
    city = db.Column(db.String(80))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    complaints = db.relationship("Complaint", back_populates="person", cascade="all, delete-orphan")

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"<Person {self.full_name} ({self.email})>"


class Institution(db.Model):
    __tablename__ = "institutions"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False, unique=True)
    sector = db.Column(db.String(100))
    description = db.Column(db.Text)
    website = db.Column(db.String(255))
    contact_email = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    complaints = db.relationship("Complaint", back_populates="institution", cascade="all, delete-orphan")

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"<Institution {self.name}>"


class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    data_category = db.Column(db.Enum(DataCategory), default=DataCategory.OTHER, nullable=False)
    status = db.Column(db.Enum(ComplaintStatus), default=ComplaintStatus.SUBMITTED, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    person_id = db.Column(db.Integer, db.ForeignKey("persons.id"), nullable=False)
    institution_id = db.Column(db.Integer, db.ForeignKey("institutions.id"), nullable=False)

    person = db.relationship("Person", back_populates="complaints")
    institution = db.relationship("Institution", back_populates="complaints")
    follow_ups = db.relationship("FollowUp", back_populates="complaint", cascade="all, delete-orphan")

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"<Complaint {self.title} ({self.status.value})>"


class FollowUp(db.Model):
    __tablename__ = "follow_ups"

    id = db.Column(db.Integer, primary_key=True)
    complaint_id = db.Column(db.Integer, db.ForeignKey("complaints.id"), nullable=False)
    note = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    complaint = db.relationship("Complaint", back_populates="follow_ups")

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"<FollowUp {self.id} for Complaint {self.complaint_id}>"
