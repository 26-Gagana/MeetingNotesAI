# 🤖 Meeting Notes AI

An AI-powered web application that transforms meeting transcripts into concise summaries, key decisions, and actionable tasks. The application allows users to upload meeting transcripts or paste text, generates AI-driven insights, and enables administrators to monitor users, reports, and downloads through a dedicated dashboard.

---

## 📌 Project Overview

Meeting Notes AI is designed to simplify meeting documentation by automatically extracting meaningful information from meeting transcripts.

The application generates:

- Meeting Summary
- Key Decisions
- Action Items
- Owner Assignment
- Due Dates (when available)

It also provides report downloads in JSON and Markdown formats and stores generated reports in a SQLite database.

---

## ✨ Features

### 👤 User Module

- User Registration
- Secure Login
- Password Encryption using Bcrypt
- Upload Meeting Transcript (.txt)
- Paste Transcript
- AI Summary Generation
- Download JSON Report
- Download Markdown Report
- Transcript Validation

---

### 👨‍💼 Admin Module

- Admin Login
- Dashboard Analytics
- View Registered Users
- View AI Reports
- View Download History
- Manage Admins
- Delete Users
- Delete Reports
- Dark / Light Mode

---

## 🧠 AI Capabilities

The application automatically extracts:

- Meeting Summary
- Discussion Highlights
- Key Decisions
- Action Items
- Responsible Person (Owner)
- Due Date (if mentioned)

---

## 🛠️ Technologies Used

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Backend

- Python
- Flask

### Database

- SQLite
- SQLAlchemy ORM

### Security

- Flask-Bcrypt
- Flask Sessions

### AI Processing

- NLP-based Meeting Processing
- Structured Information Extraction

---

## 📂 Project Structure

```
MeetingNotesAI
│
├── app.py
├── config.py
├── requirements.txt
│
├── models
│   ├── user.py
│   ├── report.py
│   ├── download.py
│   └── feedback.py
│
├── services
│   ├── meeting_processor.py
│   └── admin_service.py
│
├── templates
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── result.html
│   ├── admin_dashboard.html
│   ├── admin_users.html
│   ├── admin_reports.html
│   ├── admin_downloads.html
│   ├── admin_admins.html
│   └── view_report.html
│
├── static
│   ├── css
│   ├── js
│   └── images
│
├── output
│
└── instance
    └── meeting_ai.db
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/MeetingNotesAI.git
```

Move into the project

```bash
cd MeetingNotesAI
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## 👨‍💼 Default Admin Credentials

Email

```
admin@gmail.com
```

Password

```
admin123
```

---

## 🗄️ Database

The application uses SQLite.

Database file:

```
instance/meeting_ai.db
```

Tables:

- users
- reports
- downloads
- feedback

---

## 📊 Application Workflow

1. Register a new user.
2. Login to the application.
3. Upload or paste a meeting transcript.
4. AI processes the transcript.
5. Generate Summary, Decisions, and Action Items.
6. Store report in SQLite database.
7. Download JSON or Markdown report.
8. Admin monitors users, reports, and downloads.

---

## 📸 Screenshots

Add screenshots here.
![img_2.png](img_2.png)
![img_3.png](img_3.png)
![img_4.png](img_4.png)
![img_5.png](img_5.png)
![img_6.png](img_6.png)
![img_7.png](img_7.png)
- Login Page
- Registration Page
- User Dashboard
- AI Generated Report
- Admin Dashboard
- Users Management
- Reports Management
- Downloads Management

---

## 🚀 Future Enhancements

- PDF Report Export
- DOCX Export
- Email Report Sharing
- Speech-to-Text Integration
- Multiple Language Support
- AI Meeting Analytics
- Calendar Integration
- Cloud Database Support

---

## 👩‍💻 Author

**Gagana Shree S**

Bachelor of Engineering (Computer Science & Engineering)

---

## 📄 License

This project is developed for educational and academic purposes.