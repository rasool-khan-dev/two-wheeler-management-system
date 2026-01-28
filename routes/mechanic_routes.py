from flask import Blueprint, session, redirect, url_for
from flask import render_template, request
from models.user_model import get_db_connection

mechanic_bp = Blueprint("mechanic", __name__, url_prefix="/mechanic")

@mechanic_bp.route("/dashboard")
def mechanic_dashboard():
    if "user_id" not in session or session.get("role") != "mechanic":
        return redirect(url_for("auth.login"))

    mechanic_name = session.get("username")  # same as services route

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*) as count
        FROM services
        WHERE assigned_to = ?
        GROUP BY status
    """, (mechanic_name,))

    rows = cursor.fetchall()
    conn.close()

    # default values
    total = pending = in_progress = completed = 0

    for r in rows:
        total += r["count"]
        if r["status"] == "Pending":
            pending = r["count"]
        elif r["status"] == "In Progress":
            in_progress = r["count"]
        elif r["status"] == "Completed":
            completed = r["count"]

    return render_template(
        "mechanic_dashboard.html",
        total_tasks=total,
        pending_count=pending,
        in_progress_count=in_progress,
        completed_count=completed
    )

@mechanic_bp.route("/services")
def mechanic_services():
    if "user_id" not in session or session.get("role") != "mechanic":
        return redirect(url_for("auth.login"))

    mechanic_name = session.get("username")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM services
        WHERE assigned_to = ?
        ORDER BY created_at DESC
    """, (mechanic_name,))

    services = cursor.fetchall()
    conn.close()

    return render_template(
        "mechanic_services.html",
        services=services
    )
@mechanic_bp.route("/update-status/<int:service_id>", methods=["POST"])
def update_status(service_id):
    if "user_id" not in session or session.get("role") != "mechanic":
        return redirect(url_for("auth.login"))

    new_status = request.form["status"]

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE services SET status = ? WHERE id = ?",
        (new_status, service_id)
    )
    conn.commit()
    conn.close()

    return redirect(url_for("mechanic.mechanic_services"))
