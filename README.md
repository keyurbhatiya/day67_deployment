# Day 67 - Deploy Python Apps to the Cloud (Free)

This is a simple **production-ready Flask app** for your YouTube Day 67 episode.

## Project Goal
Build a small Python app and deploy it free on Render.

## Features
- Flask web app with JSON response
- Health endpoint (`/health`) for production checks
- Gunicorn server for deployment
- Render-ready config with `render.yaml`
- Basic security headers

## Project Structure
- `app.py` - Flask application
- `requirements.txt` - Python dependencies
- `render.yaml` - Render blueprint deployment config
- `Procfile` - Process start command
- `runtime.txt` - Python runtime version
- `.env.example` - Sample environment variables
- `DAY67_RENDER_DEPLOY_STEPS.md` - Full deployment guide

## Run Locally
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open:
- `http://127.0.0.1:5000/`
- `http://127.0.0.1:5000/health`

## Production Start Command
```bash
gunicorn app:app
```

## Environment Variables
- `APP_ENV` (example: `production`)
- `PORT` (provided automatically by Render)

## Deploy
Follow: `DAY67_RENDER_DEPLOY_STEPS.md`
