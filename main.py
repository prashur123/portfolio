import json
import logging
import os
import smtplib
import ssl
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, EmailStr, Field
from starlette.concurrency import run_in_threadpool

import data
import blog_data

BASE_DIR = Path(__file__).resolve().parent
MESSAGES_FILE = BASE_DIR / "messages.jsonl"
logger = logging.getLogger(__name__)

app = FastAPI(title="Prashu Rajpoot – AI Trainer Portfolio")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


class ContactMessage(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: EmailStr
    message: str = Field(min_length=5, max_length=2000)


def send_contact_notification(msg: ContactMessage, submitted_at: str) -> None:
    host = os.getenv("CONTACT_SMTP_HOST")
    username = os.getenv("CONTACT_SMTP_USERNAME")
    password = os.getenv("CONTACT_SMTP_PASSWORD")
    recipient = os.getenv("CONTACT_NOTIFICATION_TO") or data.PROFILE["email"]
    missing = [
        setting
        for setting, value in (
            ("CONTACT_SMTP_HOST", host),
            ("CONTACT_SMTP_USERNAME", username),
            ("CONTACT_SMTP_PASSWORD", password),
        )
        if not value
    ]
    if missing:
        raise RuntimeError(
            "Email notifications are missing required settings: "
            + ", ".join(missing)
        )

    try:
        port = int(os.getenv("CONTACT_SMTP_PORT", "587"))
    except ValueError as exc:
        raise RuntimeError("CONTACT_SMTP_PORT must be a valid port number.") from exc
    if not 1 <= port <= 65535:
        raise RuntimeError("CONTACT_SMTP_PORT must be between 1 and 65535.")

    email = EmailMessage()
    email["Subject"] = "New portfolio contact message"
    email["From"] = username
    email["To"] = recipient
    email["Reply-To"] = str(msg.email)
    email.set_content(
        f"Name: {msg.name}\n"
        f"Email: {msg.email}\n"
        f"Received: {submitted_at}\n\n"
        f"{msg.message}\n"
    )

    with smtplib.SMTP(host, port, timeout=10) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        smtp.login(username, password)
        smtp.send_message(email)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "p": data.PROFILE,
            "stats": data.STATS,
            "skills": data.SKILLS,
            "ai_focus": data.AI_FOCUS,
            "experience": data.EXPERIENCE,
            "projects": data.PROJECTS,
            "education": data.EDUCATION,
            "languages": data.LANGUAGES,
            "year": datetime.now().year,
        },
    )


@app.get("/python-course", response_class=HTMLResponse)
async def python_course(request: Request):
    return templates.TemplateResponse(
        request,
        "python_course.html",
        {"p": data.PROFILE, "year": datetime.now().year, "nav_active": "course"},
    )


@app.get("/data-analytics-course", response_class=HTMLResponse)
async def data_analytics_course(request: Request):
    return templates.TemplateResponse(
        request,
        "data_analytics_course.html",
        {"p": data.PROFILE, "year": datetime.now().year, "nav_active": "course"},
    )


@app.get("/full-stack-python-course", response_class=HTMLResponse)
async def full_stack_python_course(request: Request):
    return templates.TemplateResponse(
        request,
        "full_stack_python_course.html",
        {"p": data.PROFILE, "year": datetime.now().year, "nav_active": "course"},
    )


@app.get("/blog", response_class=HTMLResponse)
async def blog(request: Request):
    posts = sorted(blog_data.POSTS, key=lambda p: p["date"], reverse=True)
    return templates.TemplateResponse(
        request, "blog.html",
        {"p": data.PROFILE, "posts": posts, "tags": blog_data.all_tags(), "year": datetime.now().year},
    )


@app.get("/blog/{slug}", response_class=HTMLResponse)
async def blog_post(request: Request, slug: str):
    post = blog_data.get_post(slug)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    others = [x for x in blog_data.POSTS if x["slug"] != slug][:3]
    return templates.TemplateResponse(
        request, "post.html",
        {"p": data.PROFILE, "post": post, "others": others, "year": datetime.now().year},
    )


@app.get("/api/blog")
async def api_blog():
    return [{k: v for k, v in x.items() if k != "body"} for x in blog_data.POSTS]


@app.get("/api/profile")
async def api_profile():
    return {
        "profile": data.PROFILE,
        "stats": data.STATS,
        "skills": data.SKILLS,
        "experience": data.EXPERIENCE,
        "projects": data.PROJECTS,
        "education": data.EDUCATION,
    }


@app.post("/api/contact")
async def api_contact(msg: ContactMessage):
    record = {"at": datetime.now(timezone.utc).isoformat(), **msg.model_dump()}
    with MESSAGES_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    try:
        await run_in_threadpool(send_contact_notification, msg, record["at"])
    except (OSError, RuntimeError, ValueError, smtplib.SMTPException):
        logger.exception("Contact message saved, but email notification failed.")
        return JSONResponse(
            status_code=503,
            content={
                "ok": False,
                "saved": True,
                "notified": False,
                "detail": (
                    "Your message was saved, but I couldn't send an email alert. "
                    "Please contact me directly by email or phone while notifications "
                    "are being configured."
                ),
            },
        )

    return {
        "ok": True,
        "saved": True,
        "notified": True,
        "detail": "Thanks! Your message has been received and I have been notified.",
    }
