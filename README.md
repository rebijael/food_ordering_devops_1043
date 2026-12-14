# food_ordering_devops_1043

This repository contains a DevOps workflow diagram and a standalone Flask food-ordering application.

## Contents

- `diagrams/devops workflow.drawio.png`: project workflow diagram.
- `food_ordering_app/`: Flask app source, templates, and static assets.

## Run the application

Requirements: Python 3.9 or newer and Git.

```bash
git clone https://github.com/rebijael/food_ordering_devops_1043.git
cd food_ordering_devops_1043/food_ordering_app
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

On Windows PowerShell, activate the environment with `.venv\\Scripts\\Activate.ps1` instead of the `source` command. Then open http://127.0.0.1:5000.

The app initializes a local SQLite database at startup. The database and virtual environments are excluded from Git.

## Configuration

Set `FLASK_SECRET_KEY` to a long, random value before using the app beyond local development. The app otherwise uses a development-only default. Do not commit secrets or `.env` files.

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
