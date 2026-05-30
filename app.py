# app.py
from flask import Flask, request
import sqlite3
from datetime import datetime
import re
import requests

project = Flask(__name__)

# ---------------- CREATE DATABASE TABLE ----------------
def create_table():
    connection = sqlite3.connect("patient_data.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS records(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            dob TEXT,
            email TEXT,
            glucose REAL,
            hemoglobin REAL,
            cholesterol REAL,
            remarks TEXT
        )
    """)

    connection.commit()
    connection.close()
def get_weather():

    try:

        url = "https://api.open-meteo.com/v1/forecast?latitude=12.97&longitude=77.59&current=temperature_2m"

        response = requests.get(url)

        data = response.json()

        return data["current"]["temperature_2m"]

    except:

        return "Unknown"

# ---------------- HOME PAGE ----------------
@project.route("/", methods=["GET", "POST"])
def patient_entry():

    result = ""

    if request.method == "POST":

        patient_name = request.form["username"]
        dob = request.form["dob"]
        email = request.form["email"]

        glucose_value = float(request.form["glucose"])
        hemoglobin_value = float(request.form["hemoglobin"])
        cholesterol_value = float(request.form["cholesterol"])

        # ---------------- EMAIL VALIDATION ----------------
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(email_pattern, email):
            return "<h3>Invalid Email Address</h3>"

        # ---------------- DOB VALIDATION ----------------
        entered_date = datetime.strptime(dob, "%Y-%m-%d").date()

        if entered_date > datetime.today().date():
            return "<h3>Date of Birth cannot be future date</h3>"

        # ---------------- NUMERIC VALIDATION ----------------
        if glucose_value <= 0 or hemoglobin_value <= 0 or cholesterol_value <= 0:
            return "<h3>Values must be greater than 0</h3>"
        temperature = get_weather()


        # ---------------- AI HEALTH PREDICTION ----------------
        if glucose_value > 140:
            remarks = f"High glucose level - Possible diabetes risk. Current temperature: {temperature}°C"

        elif hemoglobin_value < 12:
            remarks = f"Low hemoglobin - Possible anemia risk. Current temperature: {temperature}°C"

        elif cholesterol_value > 200:
            remarks = f"High cholesterol risk. Current temperature: {temperature}°C"

        else:
            remarks = f"Health values are normal. Current temperature: {temperature}°C"

        result = remarks

        # ---------------- INSERT INTO DATABASE ----------------
        connection = sqlite3.connect("patient_data.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO records
            (
                patient_name,
                dob,
                email,
                glucose,
                hemoglobin,
                cholesterol,
                remarks
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            patient_name,
            dob,
            email,
            glucose_value,
            hemoglobin_value,
            cholesterol_value,
            remarks
        ))

        connection.commit()
        connection.close()

    page = f"""

    <html>

    <head>

        <title>HealthDesk</title>

        <link
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
        rel="stylesheet">

    </head>

    <body class="container mt-4">

        <h2 class="mb-4">Patient Checkup Form</h2>

        <form method="POST">

            <div class="mb-3">
                <label class="form-label">Patient Name</label>
                <input type="text" name="username" class="form-control" required>
            </div>

            <div class="mb-3">
                <label class="form-label">Date of Birth</label>
                <input type="date" name="dob" class="form-control" required>
            </div>

            <div class="mb-3">
                <label class="form-label">Email Address</label>
                <input type="email" name="email" class="form-control" required>
            </div>

            <div class="mb-3">
                <label class="form-label">Glucose Level</label>
                <input type="number" name="glucose" class="form-control" required>
            </div>

            <div class="mb-3">
                <label class="form-label">Hemoglobin Value</label>
                <input type="number" name="hemoglobin" class="form-control" required>
            </div>

            <div class="mb-3">
                <label class="form-label">Cholesterol Value</label>
                <input type="number" name="cholesterol" class="form-control" required>
            </div>

            <button type="submit" class="btn btn-primary">
                Check Status
            </button>

        </form>

        <br>

        <h4>{result}</h4>

        <br>

        <a href="/records" class="btn btn-success">
            View Stored Records
        </a>

    </body>

    </html>

    """

    return page


# ---------------- VIEW RECORDS ----------------
@project.route("/records")
def show_records():

    connection = sqlite3.connect("patient_data.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM records")

    data = cursor.fetchall()

    connection.close()

    output = """

    <html>

    <head>

        <title>Records</title>

        <link
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
        rel="stylesheet">

    </head>

    <body class="container mt-4">

    <h2 class="mb-4">Stored Patient Records</h2>

    <table class="table table-bordered table-striped">

        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>DOB</th>
            <th>Email</th>
            <th>Glucose</th>
            <th>Hemoglobin</th>
            <th>Cholesterol</th>
            <th>Remarks</th>
            <th>Action</th>
        </tr>

    """

    for row in data:

        output += f"""

        <tr>
            <td>{row[0]}</td>
            <td>{row[1]}</td>
            <td>{row[2]}</td>
            <td>{row[3]}</td>
            <td>{row[4]}</td>
            <td>{row[5]}</td>
            <td>{row[6]}</td>
            <td>{row[7]}</td>

            <td>
                <a href="/edit/{row[0]}" class="btn btn-warning btn-sm">Edit</a>

                <a href="/delete/{row[0]}" class="btn btn-danger btn-sm">Delete</a>
            </td>
        </tr>

        """

    output += """

    </table>

    <a href="/" class="btn btn-secondary">
        Go Back
    </a>

    </body>

    </html>

    """

    return output


# ---------------- EDIT RECORD ----------------
@project.route("/edit/<int:record_id>", methods=["GET", "POST"])
def edit_record(record_id):

    connection = sqlite3.connect("patient_data.db")
    cursor = connection.cursor()

    if request.method == "POST":

        patient_name = request.form["username"]
        dob = request.form["dob"]
        email = request.form["email"]

        glucose_value = float(request.form["glucose"])
        hemoglobin_value = float(request.form["hemoglobin"])
        cholesterol_value = float(request.form["cholesterol"])

        # ---------------- AI HEALTH PREDICTION ----------------
        if glucose_value > 140:
            remarks = "High glucose level - Possible diabetes risk"

        elif hemoglobin_value < 12:
            remarks = "Low hemoglobin - Possible anemia risk"

        elif cholesterol_value > 200:
            remarks = "High cholesterol risk"

        else:
            remarks = "Health values are normal"

        cursor.execute("""
            UPDATE records
            SET
                patient_name=?,
                dob=?,
                email=?,
                glucose=?,
                hemoglobin=?,
                cholesterol=?,
                remarks=?
            WHERE id=?
        """, (
            patient_name,
            dob,
            email,
            glucose_value,
            hemoglobin_value,
            cholesterol_value,
            remarks,
            record_id
        ))

        connection.commit()
        connection.close()

        return """
        <html>
        <body class='container mt-4'>
            <h3>Record Updated Successfully</h3>
            <a href='/records' class='btn btn-primary'>Back to Records</a>
        </body>
        </html>
        """

    cursor.execute("SELECT * FROM records WHERE id=?", (record_id,))

    row = cursor.fetchone()

    connection.close()

    return f"""

    <html>

    <head>

        <title>Edit Record</title>

        <link
        href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
        rel="stylesheet">

    </head>

    <body class="container mt-4">

        <h2>Edit Patient Record</h2>

        <form method="POST">

            <div class="mb-3">
                <label>Name</label>
                <input type="text" name="username" value="{row[1]}" class="form-control" required>
            </div>

            <div class="mb-3">
                <label>Date of Birth</label>
                <input type="date" name="dob" value="{row[2]}" class="form-control" required>
            </div>

            <div class="mb-3">
                <label>Email</label>
                <input type="email" name="email" value="{row[3]}" class="form-control" required>
            </div>

            <div class="mb-3">
                <label>Glucose</label>
                <input type="number" name="glucose" value="{row[4]}" class="form-control" required>
            </div>

            <div class="mb-3">
                <label>Hemoglobin</label>
                <input type="number" name="hemoglobin" value="{row[5]}" class="form-control" required>
            </div>

            <div class="mb-3">
                <label>Cholesterol</label>
                <input type="number" name="cholesterol" value="{row[6]}" class="form-control" required>
            </div>

            <button type="submit" class="btn btn-primary">
                Update Record
            </button>

        </form>

        <br>

        <a href="/records" class="btn btn-secondary">
            Back
        </a>

    </body>

    </html>

    """


# ---------------- DELETE RECORD ----------------
@project.route("/delete/<int:record_id>")
def delete_record(record_id):

    connection = sqlite3.connect("patient_data.db")
    cursor = connection.cursor()

    cursor.execute("DELETE FROM records WHERE id=?", (record_id,))

    connection.commit()
    connection.close()

    return """

    <html>

    <body class='container mt-4'>

        <h3>Record Deleted Successfully</h3>

        <a href='/records' class='btn btn-primary'>
            Back to Records
        </a>

    </body>

    </html>

    """


# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":

    create_table()

    project.run(debug=True)

