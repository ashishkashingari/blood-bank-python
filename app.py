import re
from flask import Flask, abort, redirect, render_template, request, url_for
import mysql.connector

app = Flask(__name__)

# Enter your MySQL password here
DB = {"host": "localhost", "user": "root",
      "password": "YOUR_PAS", "database": "blood_bank"}

GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]


def run(sql, values=()):
    """Run one query. SELECT returns rows; other queries are saved."""
    db = mysql.connector.connect(**DB)
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(sql, values)
        if cursor.with_rows:
            return cursor.fetchall()
        db.commit()
    finally:
        db.close()


# Block forms sent from other websites
@app.before_request
def check_origin():
    origin = request.headers.get("Origin")
    if request.method == "POST" and origin and origin != request.host_url.rstrip("/"):
        abort(403)


@app.errorhandler(mysql.connector.Error)
def database_error(error):
    print(error)
    return "Database error. Check that MySQL is running and the password is correct.", 500


# Home page
@app.route("/")
def home():
    donors = run("SELECT available FROM donors")
    ready = sum(1 for d in donors if d["available"])
    return render_template("index.html", total=len(donors), ready=ready)


# Register a donor (CREATE)
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        group = request.form.get("blood_group", "")
        phone = request.form.get("phone", "").strip()
        city = request.form.get("city", "").strip()

        if name and city and group in GROUPS and re.fullmatch(r"[0-9]{10}", phone):
            run("INSERT INTO donors (name, blood_group, phone, city) VALUES (%s, %s, %s, %s)",
                (name, group, phone, city))
            message = "Donor registered successfully"
        else:
            message = "Enter valid details (10 digit phone)"
    return render_template("register.html", groups=GROUPS, message=message)


# Show and search donors (READ)
@app.route("/donors")
def donors():
    group = request.args.get("group", "")
    city = request.args.get("city", "").strip()
    status = request.args.get("status", "yes")

    found = run("SELECT * FROM donors ORDER BY id DESC")
    if group:
        found = [d for d in found if d["blood_group"] == group]
    if city:
        found = [d for d in found if city.lower() in d["city"].lower()]
    if status != "all":
        found = [d for d in found if d["available"]]

    return render_template("donors.html", donors=found, groups=GROUPS,
                           group=group, city=city, status=status)


# Change availability (UPDATE)
@app.route("/status/<int:donor_id>", methods=["POST"])
def change_status(donor_id):
    run("UPDATE donors SET available = NOT available WHERE id = %s", (donor_id,))
    return redirect(url_for("donors", status="all"))


# Remove a donor (DELETE)
@app.route("/delete/<int:donor_id>", methods=["POST"])
def delete_donor(donor_id):
    run("DELETE FROM donors WHERE id = %s", (donor_id,))
    return redirect(url_for("donors", status="all"))


if __name__ == "__main__":
    # No login, so the server only accepts connections from this computer
    app.run(host="127.0.0.1", port=3000)
