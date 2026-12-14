# Foodie Online Food Ordering

A small Flask application for browsing a food menu, managing a session-based cart, placing orders, and tracking order status. Orders are stored in a local SQLite database.

## Requirements

- Python 3.9 or newer
- Git

## Run locally

```bash
git clone https://github.com/YOUR-USERNAME/food_ordering_devops_1043.git
cd food_ordering_devops_1043
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

On Windows PowerShell, activate the environment with `.venv\\Scripts\\Activate.ps1` instead of the `source` command.

Open http://127.0.0.1:5000 in your browser. The SQLite database (`food_ordering.db`) is initialized locally when the app starts. It is intentionally excluded from Git.

## Configuration

Set `FLASK_SECRET_KEY` to a long, random value before using the app beyond local development. If it is not set, the app uses a development-only default. Do not commit secrets or `.env` files.

macOS/Linux:

```bash
export FLASK_SECRET_KEY="replace-with-a-random-secret"
python app.py
```

Windows PowerShell:

```powershell
$env:FLASK_SECRET_KEY = "replace-with-a-random-secret"
python app.py
```

The built-in server runs in Flask debug mode and is intended for local development only.