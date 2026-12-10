"""
Sanjay V - Personal Portfolio Website
------------------------------------
A beginner-friendly, single-file FastAPI portfolio.

Install:
    pip install fastapi uvicorn

Run:
    uvicorn main:app --reload

Open:
    http://127.0.0.1:8000

Contact messages are saved to portfolio.db (SQLite) in the same folder.
"""

from datetime import datetime
import sqlite3
from pathlib import Path

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Sanjay V | Portfolio")

DB_PATH = Path(__file__).with_name("portfolio.db")


def init_db():
    """Create the contact-message table if it does not already exist."""
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


init_db()


# Edit these details to update your portfolio.
PROFILE = {
    "name": "Sanjay V",
    "role": "Aspiring Cloud Engineer | AWS & Linux",
    "location": "Bengaluru, India",
    "email": "your.email@example.com",
    "linkedin": "https://www.linkedin.com/in/your-profile/",
    "github": "https://github.com/your-username",
    "summary": (
        "Engineering graduate with hands-on practice in AWS cloud services, "
        "Linux system administration, networking, and technical troubleshooting. "
        "Interested in entry-level Cloud Support and Cloud Engineer opportunities."
    ),
}

SKILLS = [
    "AWS: EC2, S3, IAM, EBS, VPC, RDS, Lambda, API Gateway, DynamoDB",
    "AWS Networking: Subnets, Route Tables, Internet Gateway, NAT Gateway, "
    "Security Groups, NACL, VPC Peering, Transit Gateway",
    "AWS Operations: CloudWatch, CloudTrail, SNS, ALB, Auto Scaling, EFS",
    "Linux: Users, Groups, Permissions, ACL, SSH, SCP, Cron, LVM, Swap",
    "Servers: Apache, FTP, NFS, Process and Disk Troubleshooting",
    "Other: Basic Networking, Bash, Python, MySQL, FastAPI, HTML, CSS",
]

PROJECTS = [
    {
        "name": "Student Management System",
        "description": (
            "A serverless AWS project using API Gateway, Lambda, DynamoDB, "
            "S3, and SNS to manage student information and notifications."
        ),
        "technologies": "AWS, Python, Lambda, API Gateway, DynamoDB, S3, SNS",
    },
    {
        "name": "A2Z Restaurant - Online Food Ordering System",
        "description": (
            "A team-based final-year project with food ordering, manager login, "
            "PDF bills, SMS notifications, and UPI, cash, and card payment options."
        ),
        "technologies": "Python, FastAPI, MySQL, HTML, CSS, JavaScript",
    },
]


def page_template(content: str) -> str:
    """Wrap page content in a responsive HTML layout."""
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{PROFILE['name']} | Portfolio</title>
        <style>
            * {{ box-sizing: border-box; }}
            body {{
                margin: 0; font-family: Arial, sans-serif; line-height: 1.6;
                color: #e8eef7; background: #101827;
            }}
            header {{
                padding: 18px 8%; display: flex; justify-content: space-between;
                align-items: center; flex-wrap: wrap; background: #172338;
            }}
            header a, footer a {{ color: #70c7ff; text-decoration: none; margin-right: 14px; }}
            main {{ max-width: 1000px; margin: 35px auto; padding: 0 22px; }}
            section {{
                background: #1b2a40; padding: 25px; margin: 20px 0;
                border-radius: 12px; border: 1px solid #2d405d;
            }}
            h1, h2 {{ color: #70c7ff; }}
            .hero {{ padding: 45px 25px; }}
            .button {{
                display: inline-block; background: #168bd2; color: white;
                padding: 10px 17px; border-radius: 7px; text-decoration: none;
                margin: 8px 8px 0 0;
            }}
            .project {{ border-left: 3px solid #70c7ff; padding-left: 16px; margin: 22px 0; }}
            input, textarea {{
                width: 100%; padding: 12px; margin: 7px 0 14px;
                border: 1px solid #60738e; border-radius: 6px;
                background: #101827; color: white;
            }}
            button {{
                border: 0; cursor: pointer; background: #168bd2; color: white;
                padding: 12px 20px; border-radius: 7px;
            }}
            footer {{ text-align: center; padding: 25px; color: #aab8ca; }}
            @media (max-width: 600px) {{
                header {{ gap: 12px; }}
                header nav {{ line-height: 2; }}
            }}
        </style>
    </head>
    <body>
        <header>
            <strong>{PROFILE['name']}</strong>
            <nav>
                <a href="/">Home</a>
                <a href="/#about">About</a>
                <a href="/#skills">Skills</a>
                <a href="/#projects">Projects</a>
                <a href="/#contact">Contact</a>
            </nav>
        </header>
        <main>{content}</main>
        <footer>
            <p>{PROFILE['name']} · {PROFILE['location']}</p>
            <a href="{PROFILE['linkedin']}" target="_blank" rel="noopener">LinkedIn</a>
            <a href="{PROFILE['github']}" target="_blank" rel="noopener">GitHub</a>
        </footer>
    </body>
    </html>
    """


@app.get("/", response_class=HTMLResponse)
def home():
    skills_html = "".join(f"<li>{skill}</li>" for skill in SKILLS)

    projects_html = ""
    for project in PROJECTS:
        projects_html += f"""
        <div class="project">
            <h3>{project['name']}</h3>
            <p>{project['description']}</p>
            <p><strong>Technologies:</strong> {project['technologies']}</p>
        </div>
        """

    content = f"""
    <section class="hero">
        <p>{PROFILE['location']}</p>
        <h1>Hello, I'm {PROFILE['name']}</h1>
        <h2>{PROFILE['role']}</h2>
        <p>{PROFILE['summary']}</p>
        <a class="button" href="#projects">View My Projects</a>
        <a class="button" href="#contact">Contact Me</a>
    </section>

    <section id="about">
        <h2>About Me</h2>
        <p>{PROFILE['summary']}</p>
        <p>I am continuously improving my practical cloud and Linux skills
        through hands-on labs and projects.</p>
    </section>

    <section id="skills">
        <h2>Technical Skills</h2>
        <ul>{skills_html}</ul>
    </section>

    <section id="projects">
        <h2>My Projects</h2>
        {projects_html}
    </section>

    <section id="contact">
        <h2>Contact Me</h2>
        <p>Email: <a href="mailto:{PROFILE['email']}">{PROFILE['email']}</a></p>
        <form action="/contact" method="post">
            <label>Your name</label>
            <input type="text" name="name" required maxlength="100">
            <label>Your email</label>
            <input type="email" name="email" required maxlength="200">
            <label>Your message</label>
            <textarea name="message" rows="5" required maxlength="3000"></textarea>
            <button type="submit">Send Message</button>
        </form>
    </section>
    """
    return page_template(content)


@app.post("/contact")
def save_contact(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...),
):
    """Save a visitor's contact form message to SQLite."""
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            """
            INSERT INTO contact_messages (name, email, message, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                name.strip(),
                email.strip(),
                message.strip(),
                datetime.now().isoformat(timespec="seconds"),
            ),
        )

    return RedirectResponse(url="/?message=sent#contact", status_code=303)


@app.get("/api/profile")
def get_profile():
    """Return portfolio profile information as JSON."""
    return {
        "profile": PROFILE,
        "skills": SKILLS,
        "projects": PROJECTS,
    }


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Portfolio application is running"}
