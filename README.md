# J&T Express Recruitment System (Misamis Occidental)

Web-based recruitment and applicant tracking built with Flask + MySQL and Tailwind CSS.

## Features (MVP)
- HR: Post/close jobs by branch and position, manage applicants, schedule interviews
- Applicants: Register, browse jobs, apply with resume upload, view status
- Notifications via email
- Role-based auth for HR and applicants

## Tech
- Flask, SQLAlchemy, Flask-Login, Flask-Migrate, Flask-Mail
- MySQL (`recruitment_system`)
- Tailwind CSS via CDN

## Setup
1. Copy environment and set secrets
```bash
cp .env.example .env
```
2. Create MySQL database
```sql
CREATE DATABASE recruitment_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
3. Install Python packages (use venv if available)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
4. Run app
```bash
export FLASK_APP=run.py
flask run
```

## ERD
See provided ERD image; models implemented in `app/models.py`.