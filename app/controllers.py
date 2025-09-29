"""Controladores que encapsulan la lógica de negocio de la plataforma."""

from typing import Iterable, Optional

from sqlalchemy.exc import IntegrityError

from . import db
from .models import Complaint, ComplaintStatus, DataCategory, FollowUp, Institution, Person


class PortalError(RuntimeError):
    """Error base para la capa de control."""


class EntityAlreadyExists(PortalError):
    pass


class EntityNotFound(PortalError):
    pass


def create_person(full_name: str, email: str, phone_number: str = "", city: str = "") -> Person:
    person = Person(full_name=full_name.strip(), email=email.lower().strip(), phone_number=phone_number, city=city)
    db.session.add(person)
    try:
        db.session.commit()
    except IntegrityError as exc:  # uniqueness violation
        db.session.rollback()
        raise EntityAlreadyExists("Ya existe una persona registrada con ese correo electrónico") from exc
    return person


def get_or_create_person(**kwargs) -> Person:
    email = kwargs.get("email", "").lower().strip()
    person = Person.query.filter_by(email=email).first()
    if person:
        return person
    return create_person(**kwargs)


def create_institution(name: str, sector: str = "", description: str = "", website: str = "", contact_email: str = "") -> Institution:
    institution = Institution(
        name=name.strip(),
        sector=sector,
        description=description,
        website=website,
        contact_email=contact_email,
    )
    db.session.add(institution)
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise EntityAlreadyExists("La institución ya está registrada") from exc
    return institution


def get_or_create_institution(name: str, **kwargs) -> Institution:
    institution = Institution.query.filter_by(name=name.strip()).first()
    if institution:
        return institution
    return create_institution(name=name, **kwargs)


def register_complaint(
    *,
    person: Person,
    institution: Institution,
    title: str,
    description: str,
    data_category: DataCategory = DataCategory.OTHER,
    status: ComplaintStatus = ComplaintStatus.SUBMITTED,
) -> Complaint:
    complaint = Complaint(
        person=person,
        institution=institution,
        title=title.strip(),
        description=description.strip(),
        data_category=data_category,
        status=status,
    )
    db.session.add(complaint)
    db.session.commit()
    return complaint


def update_complaint_status(complaint_id: int, status: ComplaintStatus, note: str = "", author: str = "") -> Complaint:
    complaint = Complaint.query.get(complaint_id)
    if not complaint:
        raise EntityNotFound("El reclamo indicado no existe")
    complaint.status = status
    if note:
        follow_up = FollowUp(complaint=complaint, note=note.strip(), author=author)
        db.session.add(follow_up)
    db.session.commit()
    return complaint


def list_complaints(limit: Optional[int] = None) -> Iterable[Complaint]:
    query = Complaint.query.order_by(Complaint.created_at.desc())
    if limit is not None:
        query = query.limit(limit)
    return query.all()


def add_follow_up(complaint_id: int, note: str, author: str = "") -> FollowUp:
    complaint = Complaint.query.get(complaint_id)
    if not complaint:
        raise EntityNotFound("El reclamo indicado no existe")
    follow_up = FollowUp(complaint=complaint, note=note.strip(), author=author.strip())
    db.session.add(follow_up)
    db.session.commit()
    return follow_up
