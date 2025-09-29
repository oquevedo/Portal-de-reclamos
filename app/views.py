from flask import Blueprint, flash, redirect, render_template, request, url_for

from . import db
from .controllers import (
    EntityAlreadyExists,
    add_follow_up,
    get_or_create_institution,
    get_or_create_person,
    list_complaints,
    register_complaint,
)
from .models import Complaint, ComplaintStatus, DataCategory


main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    complaints = list_complaints()
    return render_template("index.html", complaints=complaints, ComplaintStatus=ComplaintStatus)


@main_bp.route("/reclamos", methods=["POST"])
def submit_complaint():
    form = request.form
    try:
        person = get_or_create_person(
            full_name=form.get("full_name", ""),
            email=form.get("email", ""),
            phone_number=form.get("phone_number", ""),
            city=form.get("city", ""),
        )
        institution = get_or_create_institution(
            name=form.get("institution_name", ""),
            sector=form.get("institution_sector", ""),
        )
        selected_category = form.get("data_category", DataCategory.OTHER.value)
        try:
            data_category = DataCategory(selected_category)
        except ValueError:
            data_category = DataCategory.OTHER
    except EntityAlreadyExists as exc:
        flash(str(exc), "error")
        return redirect(url_for("main.index"))

    complaint = register_complaint(
        person=person,
        institution=institution,
        title=form.get("title", ""),
        description=form.get("description", ""),
        data_category=data_category,
    )
    flash("Reclamo registrado correctamente", "success")
    return redirect(url_for("main.view_complaint", complaint_id=complaint.id))


@main_bp.route("/reclamos/<int:complaint_id>")
def view_complaint(complaint_id: int):
    complaint = db.session.get(Complaint, complaint_id)
    if complaint is None:
        flash("El reclamo solicitado no existe", "error")
        return redirect(url_for("main.index"))
    return render_template(
        "complaint_detail.html",
        complaint=complaint,
        ComplaintStatus=ComplaintStatus,
    )


@main_bp.route("/reclamos/<int:complaint_id>/seguimientos", methods=["POST"])
def add_complaint_follow_up(complaint_id: int):
    note = request.form.get("note", "")
    author = request.form.get("author", "")
    try:
        add_follow_up(complaint_id, note, author)
    except Exception:  # noqa: BLE001 - en producción se debería registrar el error
        flash("No fue posible agregar el seguimiento", "error")
    else:
        flash("Seguimiento agregado", "success")
    return redirect(url_for("main.view_complaint", complaint_id=complaint_id))


@main_bp.app_template_filter("status_badge")
def status_badge(status: ComplaintStatus) -> str:
    mapping = {
        ComplaintStatus.SUBMITTED: "badge-primary",
        ComplaintStatus.IN_REVIEW: "badge-warning",
        ComplaintStatus.RESPONDED: "badge-info",
        ComplaintStatus.CLOSED: "badge-success",
        ComplaintStatus.DRAFT: "badge-secondary",
    }
    return mapping.get(status, "badge-secondary")


@main_bp.app_context_processor
def inject_enums():
    return {
        "data_categories": list(DataCategory),
        "statuses": list(ComplaintStatus),
    }
