# Django Employee Registration ModelForm

A Django `ModelForm` application backed by MySQL for registering employee details with regex validation, email verification, and government ID file uploads.

## Concepts Covered
- `ModelForm` creation and saving to MySQL
- Field-level `RegexValidator` and `EmailField` validation
- Uploading files via `request.FILES` and `enctype="multipart/form-data"`

## Getting Started

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
```

### 2. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment variables and MySQL
Copy `.env.example` to `.env` (or export the variables in your shell) and make sure the MySQL database `employee_db` exists:
```bash
# Example MySQL database creation
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS employee_db;"
```
Set `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` in your environment before running Django commands.

### 4. Apply migrations
```bash
python manage.py migrate
```

### 5. Run the development server
```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Notes
- Requires a running MySQL server configured via environment variables (see `.env.example`).
- This project is part of a Django learning and practice collection.
