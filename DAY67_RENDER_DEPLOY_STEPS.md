# Day 67 - Deploy Python App on Render (Free)

Use this guide in your YouTube video to show end-to-end cloud deployment.

## 1) Push Project to GitHub
1. Create a new GitHub repository.
2. Upload all files from this folder.
3. Confirm these files exist in GitHub:
   - `app.py`
   - `requirements.txt`
   - `render.yaml`
   - `Procfile`
   - `runtime.txt`

## 2) Create Render Account
1. Go to https://render.com
2. Sign in with GitHub.
3. Authorize Render to access your repository.

## 3) Deploy Using Blueprint (`render.yaml`) - Recommended
1. In Render dashboard, click **New +**.
2. Select **Blueprint**.
3. Choose your GitHub repository.
4. Render will detect `render.yaml` automatically.
5. Click **Apply** / **Create**.

Render will run:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

## 4) Watch Build Logs
- Wait for install + deploy to complete.
- If deployment succeeds, Render gives a public URL like:
  - `https://day67-python-render-app.onrender.com`

## 5) Verify Production
Open these URLs:
- `/` should return app JSON
- `/health` should return `{ "ok": true }`

Example:
- `https://your-app-url.onrender.com/health`

## 6) Set Environment Variables (Optional but Good Practice)
In Render service settings:
- `APP_ENV=production`

`PORT` is injected automatically by Render.

## 7) Auto Deploy on Every Push
- Keep **Auto Deploy** enabled.
- Any new push to GitHub triggers a new deployment.

## 8) Troubleshooting Tips
- Build failed: check `requirements.txt` formatting and package versions.
- App crash: verify start command is `gunicorn app:app`.
- Wrong port: ensure app reads `PORT` from environment.


## 9) Production Checklist
- [x] Uses Gunicorn
- [x] Health endpoint exists
- [x] Uses environment variable based port
- [x] Render config included
- [x] Runtime pinned (`python-3.12.2`)
