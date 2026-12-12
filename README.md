# Azure Flask Student Demo

A beginner-friendly Python Flask web application for managing student records in memory, packaged with Gunicorn and a GitHub Actions workflow for Azure App Service deployment.

## Features

- **Student Management Dashboard** (`/`): Responsive UI showing sample students in a table (`ID`, `Name`, `Program`, `Semester`) with live summary cards.
- **Add Student Form** (`POST /add`): Validates input (required fields, semester range `1–12`, unique student ID) and displays success or error messages.
- **Health Check Endpoint** (`GET /health`): Returns JSON health status and current student count (`200 OK`).
- **In-Memory Data Only**: Preloaded with sample students; no database setup required.

## Project Structure

```text
azure-flask-student-demo/
├── .github/
│   └── workflows/
│       └── azure-deploy.yml
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

## Windows PowerShell Setup Instructions

1. **Open PowerShell** in the project folder:

   ```powershell
   cd C:\path\to\azure-flask-student-demo
   ```

2. **Create and activate a virtual environment**:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   > If PowerShell blocks script execution, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and then activate `.venv` again.

3. **Install dependencies**:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Run a Python syntax check**:

   ```powershell
   python -m py_compile app.py
   ```

5. **Start the Flask development server**:

   ```powershell
   python app.py
   ```

   Open `http://127.0.0.1:5000` in your browser for the dashboard, and `http://127.0.0.1:5000/health` for the health endpoint.

> **Note on Gunicorn on Windows:** `gunicorn` is included in `requirements.txt` for Linux-based hosting (such as Azure App Service). Gunicorn requires Unix APIs and does not run directly on Windows; use `python app.py` locally on Windows.

## Production Startup (Linux / Azure App Service)

Azure App Service runs the Flask application exposed as `app` in `app.py` via Gunicorn:

```bash
gunicorn --bind=0.0.0.0:8000 app:app
```

## GitHub Actions CI/CD Setup (Azure App Service)

The workflow at `.github/workflows/azure-deploy.yml` runs on every push to `main`:

1. Checks out the repository (`actions/checkout@v4`).
2. Sets up Python (`actions/setup-python@v5`).
3. Installs dependencies from `requirements.txt`.
4. Runs `python -m py_compile app.py` to check syntax before deployment.
5. Logs into Azure using `azure/login@v2` and the `AZURE_CREDENTIALS` GitHub secret.
6. Deploys the app using `azure/webapps-deploy@v3`.

### Before Pushing to `main`

1. **Replace the placeholder Web App name** in `.github/workflows/azure-deploy.yml`:
   Change `AZURE_WEBAPP_NAME: "YOUR-AZURE-WEBAPP-NAME"` to the exact name of your Azure Web App.
2. **Add the `AZURE_CREDENTIALS` GitHub secret**:
   In your GitHub repository, go to **Settings → Secrets and variables → Actions → New repository secret**, name it `AZURE_CREDENTIALS`, and paste the JSON output from your Azure service principal (`az ad sp create-for-rbac --sdk-auth`). Never commit credentials to the repository.
