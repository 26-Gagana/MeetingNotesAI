from flask import Flask, render_template, request, redirect, url_for, session, send_file

from config import Config
from extensions import db, bcrypt

from models.user import User
from services.meeting_processor import process_transcript
from flask import send_file
import json

from models.report import Report
from models.download import Download
from services.admin_service import AdminService
from models.feedback import Feedback
app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

bcrypt.init_app(app)

# ----------------------------
# Login Page
# ----------------------------

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and bcrypt.check_password_hash(user.password, password):
            session["user"] = user.email
            session["role"] = user.role

            if user.role == "admin":
                return redirect(url_for("admin_dashboard"))

            return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Invalid Email or Password"
        )

    return render_template("login.html")

# ----------------------------
# Register
# ----------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        password = request.form["password"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:

            return render_template(
                "register.html",
                error="Email already registered."
            )

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")
        user = User(
            full_name=full_name,
            email=email,
            password=hashed_password,
            role="user"
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")
# ----------------------------
# Dashboard
# ----------------------------

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html")

# ----------------------------
# Admin Dashboard
# ----------------------------

@app.route("/admin")
def admin_dashboard():

    if "user" not in session:

        return redirect(url_for("login"))

    if session.get("role") != "admin":

        return redirect(url_for("dashboard"))

    stats = AdminService.get_dashboard_data()

    return render_template(
        "admin_dashboard.html",
        stats=stats
    )
# ----------------------------
# Generate Summary
# ----------------------------

@app.route("/generate", methods=["POST"])
def generate():

    if "user" not in session:
        return redirect(url_for("login"))

    transcript = request.form.get("transcript", "").strip()

    uploaded_file = request.files.get("transcript_file")

    # If a file is uploaded, read its content
    if uploaded_file and uploaded_file.filename != "":

        transcript = uploaded_file.read().decode("utf-8")

    # If both textarea and file are empty
    if not transcript:

        return render_template(
            "dashboard.html",
            error="Please paste a transcript or upload a .txt file."
        )

    meeting = process_transcript(transcript)

    user = User.query.filter_by(
        email=session["user"]
    ).first()

    report = Report(

        user_id=user.id,

        transcript=transcript,

        summary=meeting.summary,

        decisions=json.dumps(meeting.decisions),

        action_items=json.dumps([
            {
                "owner": item.owner,
                "task": item.task,
                "due_date": item.due_date
            }
            for item in meeting.action_items
        ])

    )

    db.session.add(report)

    db.session.commit()

    session["report_id"] = report.id

    return render_template(
        "result.html",
        meeting=meeting
    )

# ----------------------------
# Logout
# ----------------------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))

@app.route("/download/json")
def download_json():

    if "report_id" in session:

        user = User.query.filter_by(
            email=session["user"]
        ).first()

        download = Download(

            report_id=session["report_id"],

            user_id=user.id,

            file_type="JSON"

        )

        db.session.add(download)

        db.session.commit()

    return send_file(
        "output/summary.json",
        as_attachment=True
    )


@app.route("/download/report")
def download_report():

    if "report_id" in session:

        user = User.query.filter_by(
            email=session["user"]
        ).first()

        download = Download(

            report_id=session["report_id"],

            user_id=user.id,

            file_type="Markdown"

        )

        db.session.add(download)

        db.session.commit()

    return send_file(
        "output/report.md",
        as_attachment=True
    )
with app.app_context():

    db.create_all()

    # Create default admin if it doesn't exist
    admin = User.query.filter_by(email="admin@gmail.com").first()

    if not admin:

        hashed_password = bcrypt.generate_password_hash(
            "admin123"
        ).decode("utf-8")

        admin = User(
            full_name="Administrator",
            email="admin@gmail.com",
            password=hashed_password,
            role="admin"
        )

        db.session.add(admin)

        db.session.commit()

        print("✅ Default Admin Created")

# ----------------------------------------------------
# ADMIN USERS
# ----------------------------------------------------

@app.route("/admin/users")
def admin_users():

    users = User.query.order_by(User.id.desc()).all()

    return render_template(
        "admin_users.html",
        users=users
    )


# ----------------------------------------------------
# ADMIN REPORTS
# ----------------------------------------------------

@app.route("/admin/reports")
def admin_reports():

    reports = Report.query.order_by(
        Report.generated_at.desc()
    ).all()

    return render_template(
        "admin_reports.html",
        reports=reports
    )


# ----------------------------------------------------
# ADMIN DOWNLOADS
# ----------------------------------------------------

@app.route("/admin/downloads")
def admin_downloads():

    downloads = Download.query.order_by(
        Download.downloaded_at.desc()
    ).all()

    return render_template(
        "admin_downloads.html",
        downloads=downloads
    )


# ----------------------------------------------------
# ADMINS
# ----------------------------------------------------

@app.route("/admin/admins")
def admin_admins():

    admins = User.query.filter_by(role="admin").all()

    return render_template(
        "admin_admins.html",
        admins=admins
    )


# ----------------------------------------------------
# DELETE USER
# ----------------------------------------------------

@app.route("/admin/delete_user/<int:user_id>")
def delete_user(user_id):

    user = User.query.get_or_404(user_id)

    if user.role == "admin":
        return redirect(url_for("admin_users"))

    db.session.delete(user)
    db.session.commit()

    return redirect(url_for("admin_users"))


# ----------------------------------------------------
# VIEW REPORT
# ----------------------------------------------------

@app.route("/admin/report/<int:report_id>")
def view_report(report_id):

    report = Report.query.get_or_404(report_id)

    return render_template(
        "view_report.html",
        report=report
    )


# ----------------------------------------------------
# DELETE REPORT
# ----------------------------------------------------

@app.route("/admin/delete_report/<int:report_id>")
def delete_report(report_id):

    report = Report.query.get_or_404(report_id)

    db.session.delete(report)
    db.session.commit()

    return redirect(url_for("admin_reports"))

if __name__ == "__main__":
    app.run(debug=True)









# from flask import (
#     Flask,
#     render_template,
#     request,
#     redirect,
#     url_for,
#     session,
#     send_file
# )
#
# import json
#
# from config import Config
# from extensions import db, bcrypt
#
# from models.user import User
# from models.report import Report
# from models.download import Download
#
# from services.meeting_processor import process_transcript
# from services.admin_service import AdminService
#
# app = Flask(__name__)
#
# app.config.from_object(Config)
#
# db.init_app(app)
# bcrypt.init_app(app)
#
# # ----------------------------
# # Login
# # ----------------------------
#
# @app.route("/", methods=["GET", "POST"])
# def login():
#
#     if request.method == "POST":
#
#         email = request.form["email"]
#         password = request.form["password"]
#
#         user = User.query.filter_by(email=email).first()
#
#         if user and bcrypt.check_password_hash(user.password, password):
#
#             session["user"] = user.email
#             session["role"] = user.role
#
#             if user.role == "admin":
#                 return redirect(url_for("admin_dashboard"))
#
#             return redirect(url_for("dashboard"))
#
#         return render_template(
#             "login.html",
#             error="Invalid Email or Password"
#         )
#
#     return render_template("login.html")
#
# # ----------------------------
# # Register
# # ----------------------------
#
# @app.route("/register", methods=["GET", "POST"])
# def register():
#
#     if request.method == "POST":
#
#         full_name = request.form["full_name"]
#         email = request.form["email"]
#         password = request.form["password"]
#
#         existing_user = User.query.filter_by(email=email).first()
#
#         if existing_user:
#
#             return render_template(
#                 "register.html",
#                 error="Email already registered."
#             )
#
#         hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")
#
#         user = User(
#             full_name=full_name,
#             email=email,
#             password=hashed_password,
#             role="user"
#         )
#
#         db.session.add(user)
#         db.session.commit()
#
#         return redirect(url_for("login"))
#
#     return render_template("register.html")
#
# # ----------------------------
# # User Dashboard
# # ----------------------------
#
# @app.route("/dashboard")
# def dashboard():
#
#     if "user" not in session:
#         return redirect(url_for("login"))
#
#     return render_template("dashboard.html")
#
# # ----------------------------
# # Admin Dashboard
# # ----------------------------
#
# @app.route("/admin")
# def admin_dashboard():
#
#     if "user" not in session:
#         return redirect(url_for("login"))
#
#     if session.get("role") != "admin":
#         return redirect(url_for("dashboard"))
#
#     stats = AdminService.get_dashboard_data()
#
#     return render_template(
#         "admin_dashboard.html",
#         stats=stats
#     )
#
# # ----------------------------
# # Generate Meeting Summary
# # ----------------------------
#
# @app.route("/generate", methods=["POST"])
# def generate():
#
#     if "user" not in session:
#         return redirect(url_for("login"))
#
#     transcript = request.form.get("transcript", "").strip()
#
#     uploaded_file = request.files.get("transcript_file")
#
#     if uploaded_file and uploaded_file.filename != "":
#         transcript = uploaded_file.read().decode("utf-8")
#
#     if transcript == "":
#         return render_template(
#             "dashboard.html",
#             error="Please paste a transcript or upload a transcript file."
#         )
#
#     meeting = process_transcript(transcript)
#
#     user = User.query.filter_by(
#         email=session["user"]
#     ).first()
#
#     report = Report(
#
#         user_id=user.id,
#
#         transcript=transcript,
#
#         summary=meeting.summary,
#
#         decisions=json.dumps(meeting.decisions),
#
#         action_items=json.dumps(
#             [
#                 {
#                     "owner": item.owner,
#                     "task": item.task,
#                     "due_date": item.due_date
#                 }
#                 for item in meeting.action_items
#             ]
#         )
#
#     )
#
#     db.session.add(report)
#     db.session.commit()
#
#     session["report_id"] = report.id
#
#     return render_template(
#         "result.html",
#         meeting=meeting
#     )
#
# # ----------------------------
# # Logout
# # ----------------------------
#
# @app.route("/logout")
# def logout():
#
#     session.clear()
#
#     return redirect(url_for("login"))
#
# # ----------------------------
# # Download JSON
# # ----------------------------
#
# @app.route("/download/json")
# def download_json():
#
#     if "report_id" in session:
#
#         user = User.query.filter_by(
#             email=session["user"]
#         ).first()
#
#         download = Download(
#
#             report_id=session["report_id"],
#
#             user_id=user.id,
#
#             file_type="JSON"
#
#         )
#
#         db.session.add(download)
#         db.session.commit()
#
#     return send_file(
#         "output/summary.json",
#         as_attachment=True
#     )
#
# # ----------------------------
# # Download Markdown
# # ----------------------------
#
# @app.route("/download/report")
# def download_report():
#
#     if "report_id" in session:
#
#         user = User.query.filter_by(
#             email=session["user"]
#         ).first()
#
#         download = Download(
#
#             report_id=session["report_id"],
#
#             user_id=user.id,
#
#             file_type="Markdown"
#
#         )
#
#         db.session.add(download)
#         db.session.commit()
#
#     return send_file(
#         "output/report.md",
#         as_attachment=True
#     )
#
# with app.app_context():
#
#     db.create_all()
#
#     admin = User.query.filter_by(
#         email="admin@gmail.com"
#     ).first()
#
#     if not admin:
#
#         password = bcrypt.generate_password_hash(
#             "admin123"
#         ).decode("utf-8")
#
#         admin = User(
#
#             full_name="Administrator",
#
#             email="admin@gmail.com",
#
#             password=password,
#
#             role="admin"
#
#         )
#
#         db.session.add(admin)
#         db.session.commit()
#
#         print("✅ Default Admin Created")
#
#         if __name__ == "__main__":
#             app.run(debug=True)