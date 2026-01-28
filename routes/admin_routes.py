from flask import Blueprint, session, redirect, url_for
from flask import render_template, request
from models.service_model import create_services_table
from models.user_model import get_db_connection
from models.service_model import get_frequent_vehicles
from models.service_model import get_mechanic_load


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/dashboard")
def admin_dashboard():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    # Total services
    cursor.execute("SELECT COUNT(*) FROM services")
    total_services = cursor.fetchone()[0]

    # Pending services
    cursor.execute("SELECT COUNT(*) FROM services WHERE status = 'Pending'")
    pending_services = cursor.fetchone()[0]
    # frequent vehicles
    frequent_vehicles = get_frequent_vehicles()


    # Active today (created today)
    cursor.execute("""
        SELECT COUNT(*) FROM services
        WHERE DATE(created_at) = DATE('now')
    """)
    active_today = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "admin_dashboard.html",
        total_services=total_services,
        active_today=active_today,
        pending_services=pending_services,
        frequent_vehicles=frequent_vehicles
    )


@admin_bp.route("/add-service", methods=["GET", "POST"])
def add_service():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        vehicle_number = request.form["vehicle_number"]
        vehicle_name = request.form["vehicle_name"]
        customer_name = request.form["customer_name"]
        customer_number = request.form["customer_number"]
        service_type = request.form["service_type"]

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO services
            (vehicle_number, customer_name, service_type, status, created_at, customer_number, vehicle_name)
            VALUES (?, ?, ?, ?, datetime('now'), ?, ?)
        """, (
            vehicle_number,
            customer_name,
            service_type,
            "Pending",
            customer_number,
            vehicle_name
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("admin.admin_dashboard"))

    return render_template("add_service.html")

@admin_bp.route("/view-services")
def view_services():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM services")
    services = cursor.fetchall()
    conn.close()
    
     # ✅ ADD THIS new features mech and frequent vehicles
    frequent_vehicles = get_frequent_vehicles()
    mechanic_load = get_mechanic_load()

    load_map = {m["assigned_to"]: m["load"] for m in mechanic_load}

    return render_template(
        "view_services.html",
        services=services,
        frequent_vehicles=frequent_vehicles,
        load_map=load_map
    )

@admin_bp.route("/assign-service/<int:service_id>", methods=["POST"])
def assign_service(service_id):
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    mechanic_name = request.form["mechanic"]

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE services SET assigned_to = ? WHERE id = ?",
        (mechanic_name, service_id)
    )
    conn.commit()
    conn.close()

    return redirect(url_for("admin.view_services"))

@admin_bp.route("/delete-service/<int:service_id>", methods=["POST"])
def delete_service(service_id):
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM services WHERE id = ?", (service_id,))
    conn.commit()
    conn.close()

    return redirect(url_for("admin.view_services"))

