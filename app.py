
from flask import Flask, render_template, request, redirect, url_for
from db import get_connection

app = Flask(__name__)


# Original Stage 1 homepage
@app.route("/")
def home():
    return render_template("index.html")


# Test PostgreSQL connection
@app.route("/db-test")
def database_test():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS total FROM applications")
            result = cur.fetchone()

    return f"Database connected! Applications: {result['total']}"


# READ: Display all applications
@app.route("/applications")
def applications():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                    a.application_id,
                    c.name AS company,
                    a.role,
                    s.status_name,
                    a.date_applied
                FROM applications a
                JOIN companies c ON a.company_id = c.company_id
                JOIN statuses s ON a.status_id = s.status_id
                ORDER BY a.application_id
            """)
            rows = cur.fetchall()

    return render_template("applications.html", applications=rows)


# Retrieve company and status options from PostgreSQL
def get_dropdown_data():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT company_id, name FROM companies ORDER BY name")
            companies = cur.fetchall()

            cur.execute("SELECT status_id, status_name FROM statuses ORDER BY status_name")
            statuses = cur.fetchall()

    return companies, statuses


# CREATE: Add a new application
@app.route("/applications/new", methods=["GET", "POST"])
def new_application():
    if request.method == "POST":
        company_id = request.form["company_id"]
        status_id = request.form["status_id"]
        role = request.form["role"].strip()
        date_applied = request.form["date_applied"]
        notes = request.form.get("notes", "").strip()

        if not role or not date_applied:
            return "Role and date are required.", 400

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO applications
                    (company_id, status_id, role, date_applied, notes)
                    VALUES (%s, %s, %s, %s, %s)
                """, (company_id, status_id, role, date_applied, notes))

        return redirect(url_for("applications"))

    companies, statuses = get_dropdown_data()

    return render_template(
        "application_form.html",
        application=None,
        companies=companies,
        statuses=statuses
    )


# UPDATE: Edit an existing application
@app.route("/applications/<int:application_id>/edit", methods=["GET", "POST"])
def edit_application(application_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            if request.method == "POST":
                company_id = request.form["company_id"]
                status_id = request.form["status_id"]
                role = request.form["role"].strip()
                date_applied = request.form["date_applied"]
                notes = request.form.get("notes", "").strip()

                if not role or not date_applied:
                    return "Role and date are required.", 400

                cur.execute("""
                    UPDATE applications
                    SET company_id = %s,
                        status_id = %s,
                        role = %s,
                        date_applied = %s,
                        notes = %s
                    WHERE application_id = %s
                """, (company_id, status_id, role, date_applied, notes, application_id))

                if cur.rowcount == 0:
                    return "Application not found.", 404

                return redirect(url_for("applications"))

            cur.execute(
                "SELECT * FROM applications WHERE application_id = %s",
                (application_id,)
            )
            application = cur.fetchone()

    if application is None:
        return "Application not found.", 404

    companies, statuses = get_dropdown_data()

    return render_template(
        "application_form.html",
        application=application,
        companies=companies,
        statuses=statuses
    )


# DELETE: Remove an application
@app.route("/applications/<int:application_id>/delete", methods=["POST"])
def delete_application(application_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM applications WHERE application_id = %s",
                (application_id,)
            )

    return redirect(url_for("applications"))


# REPORT: Filter applications by company, status, and date
@app.route("/reports")
def reports():
    companies, statuses = get_dropdown_data()

    company_id = request.args.get("company_id", "")
    status_id = request.args.get("status_id", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    query = """
        SELECT
            a.application_id,
            c.name AS company,
            a.role,
            s.status_name,
            a.date_applied
        FROM applications a
        JOIN companies c ON a.company_id = c.company_id
        JOIN statuses s ON a.status_id = s.status_id
        WHERE 1 = 1
    """

    values = []

    if company_id:
        query += " AND a.company_id = %s"
        values.append(company_id)

    if status_id:
        query += " AND a.status_id = %s"
        values.append(status_id)

    if start_date:
        query += " AND a.date_applied >= %s"
        values.append(start_date)

    if end_date:
        query += " AND a.date_applied <= %s"
        values.append(end_date)

    query += " ORDER BY a.application_id"

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, values)
            rows = cur.fetchall()

    return render_template(
        "reports.html",
        applications=rows,
        total=len(rows),
        companies=companies,
        statuses=statuses,
        company_id=company_id,
        status_id=status_id,
        start_date=start_date,
        end_date=end_date
    )


if __name__ == "__main__":
    app.run(debug=True)
