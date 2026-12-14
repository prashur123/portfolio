# Prashu Rajpoot – AI Trainer Portfolio

Python + FastAPI + Jinja2 portfolio built from the resume.

## Run
    python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python -m uvicorn main:app --reload
Open http://127.0.0.1:8000

## Customize
- Content (resume info): `data.py`
- Photo: replace `static/photo.jpg`
- Colors: CSS variables at the top of `static/style.css`
- Contact form messages are saved to `messages.jsonl`
- Blog posts: `blog_data.py` (add a dict to POSTS; tags create the filter chips automatically)
- Study materials: `/python-course`, `/data-analytics-course`, and `/full-stack-python-course`
- JSON API: `/api/profile`, `/api/blog`, `/docs` (Swagger)

## Before publishing
- `.gitignore` excludes local environments, environment files, and `messages.jsonl`, which contains contact-form submissions. Keep submitted messages private.
- `data.py` contains profile details that are displayed on the site and returned by `/api/profile`. Remove any details you do not want public before deploying.

## Deploy on Render
- Root Directory: `portfolio` if your repository contains this folder; leave blank if `portfolio` is the repository root.
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
