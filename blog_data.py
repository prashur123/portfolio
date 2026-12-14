"""Blog posts written for Prashu Rajpoot's portfolio. Edit freely."""

POSTS = [
    {
        "slug": "learn-python-in-90-days",
        "title": "How to Learn Python in 90 Days (Beginner Roadmap)",
        "date": "2026-12-01", "read": 6, "emoji": "🐍",
        "tags": ["Python", "Career Roadmap", "How to learn AI"],
        "excerpt": "A simple month-by-month plan I use with my students to go from zero to building real Python projects.",
        "body": """
<p>Most beginners quit Python because they study without building. In my classes I use a 90-day plan that keeps every week tied to something you can run.</p>
<h3>Month 1 - Foundations</h3>
<p>Variables, conditions, loops, functions, lists and dictionaries. Finish each topic with a tiny program: a calculator, a number-guessing game, a to-do list in the terminal.</p>
<h3>Month 2 - Real-world Python</h3>
<p>Learn OOP, file handling, error handling and modules. Start Git and GitHub now, not later - commit every project.</p>
<h3>Month 3 - Build and publish</h3>
<p>Pick one web project (an expense tracker is perfect), learn SQL basics and build it with Django or FastAPI. Deploy it and add it to your resume.</p>
<pre><code>def greet(name: str) -> str:
    return f"Hello, {name}! Keep building."

print(greet("Developer"))</code></pre>
<p><b>Rule of thumb:</b> 1 hour of reading = 2 hours of coding. Consistency beats intensity.</p>
""",
    },
    {
        "slug": "fastapi-vs-django",
        "title": "FastAPI vs Django: Which Should You Learn First?",
        "date": "2026-11-24", "read": 5, "emoji": "⚡",
        "tags": ["FastAPI", "Django", "Python", "Web Development"],
        "excerpt": "Both are excellent. Here is how to choose based on the kind of project and job you want.",
        "body": """
<p>I teach both, and students always ask which to start with. The honest answer: it depends on what you want to build.</p>
<h3>Choose Django when...</h3>
<p>You want a full website quickly: authentication, admin panel, ORM and templates are all built in. It is great for learning full-stack architecture - my Event Management System project is built this way.</p>
<h3>Choose FastAPI when...</h3>
<p>You are building APIs, AI/ML back-ends or microservices. It is async, fast, and generates interactive docs automatically from type hints.</p>
<pre><code>from fastapi import FastAPI
app = FastAPI()

@app.get("/hello/{name}")
async def hello(name: str):
    return {"message": f"Hello {name}"}</code></pre>
<p><b>My advice:</b> learn Django first for structure, then add FastAPI for AI-powered APIs. This very portfolio runs on FastAPI.</p>
""",
    },
    {
        "slug": "prompt-engineering-basics",
        "title": "Prompt Engineering Basics: Get Better Answers from Gemini",
        "date": "2026-11-15", "read": 5, "emoji": "✨",
        "tags": ["Prompt Engineering", "Generative AI", "AI Tools", "GenAI"],
        "excerpt": "Five habits that turn vague prompts into useful results - the same ones I teach in my workshops.",
        "body": """
<p>AI tools are only as good as the instructions you give them. These five habits work with Google Gemini and most other assistants.</p>
<ul>
<li><b>Give a role:</b> "You are a Python trainer for beginners."</li>
<li><b>Be specific about the task:</b> what, for whom, and how long.</li>
<li><b>Show an example</b> of the format you want.</li>
<li><b>Set constraints:</b> word limit, tone, language level.</li>
<li><b>Iterate:</b> ask for improvements instead of starting over.</li>
</ul>
<pre><code>You are a Python trainer.
Create 5 beginner quiz questions on loops,
each with 4 options and the correct answer marked.
Keep the language simple.</code></pre>
<p>I use this exact method to prepare lesson plans, coding exercises and quizzes for my students.</p>
""",
    },
    {
        "slug": "ai-assisted-debugging",
        "title": "AI-Assisted Debugging: Fix Bugs Faster Without Becoming Dependent",
        "date": "2026-11-06", "read": 4, "emoji": "🐞",
        "tags": ["AI Tools", "Python", "AI Skills", "Debugging"],
        "excerpt": "How to use AI as a debugging partner while still learning to read errors yourself.",
        "body": """
<p>AI can explain an error in seconds - but if you paste every error blindly, you stop learning. Here is the balanced approach I teach.</p>
<h3>The 3-step method</h3>
<p><b>1. Read the traceback yourself</b> and guess the cause first. <b>2. Ask AI</b> with the full error, the relevant code and what you expected. <b>3. Verify</b> the fix and explain it back in your own words.</p>
<p>Students who follow this build debugging intuition much faster than those who just copy answers.</p>
""",
    },
    {
        "slug": "rag-explained-simply",
        "title": "RAG Explained Simply: How AI Chatbots Use Your Documents",
        "date": "2026-10-28", "read": 6, "emoji": "📚",
        "tags": ["RAG", "LLM", "Generative AI", "Vector Database", "AI Architecture"],
        "excerpt": "Retrieval-Augmented Generation without the jargon: the idea, the pipeline and when to use it.",
        "body": """
<p>An LLM only knows what it was trained on. RAG lets it answer using <i>your</i> documents - notes, PDFs, a college syllabus - without retraining.</p>
<h3>The pipeline</h3>
<p><b>1. Split</b> documents into chunks. <b>2. Embed</b> each chunk into numbers (vectors). <b>3. Store</b> them in a vector database. <b>4. Retrieve</b> the chunks closest to the user's question. <b>5. Generate</b> an answer by giving those chunks to the LLM along with the question.</p>
<p>This reduces made-up answers because the model is grounded in real text. Good first project: a chatbot that answers questions from your course notes.</p>
""",
    },
    {
        "slug": "git-github-for-students",
        "title": "Git & GitHub for Students: The 10 Commands You Really Need",
        "date": "2026-10-18", "read": 4, "emoji": "🌿",
        "tags": ["Git", "GitHub", "Developer Tools", "Career Roadmap"],
        "excerpt": "Skip the confusion. These commands cover 95% of daily work and impress recruiters.",
        "body": """
<pre><code>git init
git clone &lt;url&gt;
git status
git add .
git commit -m "message"
git branch feature-x
git checkout feature-x
git merge feature-x
git pull
git push origin main</code></pre>
<p>In my Git/GitHub workshops, students create a repository, make a branch, open a pull request and resolve a merge conflict in one session. A green GitHub contribution graph is a real signal to employers.</p>
""",
    },
    {
        "slug": "ai-career-india-2027",
        "title": "AI Careers in India: Roles, Skills and Where to Start",
        "date": "2026-10-09", "read": 7, "emoji": "🚀",
        "tags": ["AI Career", "AI jobs for freshers", "AI career in India", "Career Roadmap"],
        "excerpt": "From Python developer to AI engineer - the roles available to freshers and the skills each one needs.",
        "body": """
<p>You do not need a PhD to start an AI career. Here are entry paths I see for students I mentor:</p>
<ul>
<li><b>Python / Backend Developer</b> - Python, Django or FastAPI, SQL, Git.</li>
<li><b>AI Application Developer</b> - APIs of LLMs, prompt engineering, RAG, FastAPI.</li>
<li><b>Data Analyst</b> - SQL, Excel, Python, dashboards.</li>
<li><b>ML Engineer (later step)</b> - statistics, scikit-learn, deep learning basics.</li>
</ul>
<p>Start with strong Python and one deployed project. Add AI skills on top - employers want people who can build, not only people who can talk about models.</p>
""",
    },
    {
        "slug": "build-expense-tracker-django",
        "title": "Build a Daily Expense Tracker with Django (Project Walkthrough)",
        "date": "2026-09-30", "read": 6, "emoji": "💸",
        "tags": ["Django", "Projects", "MySQL", "Python"],
        "excerpt": "The architecture behind my Daily Expenses Management System, step by step.",
        "body": """
<p>This is one of my favourite beginner-to-intermediate projects because it covers authentication, relational design and a live dashboard.</p>
<h3>Plan</h3>
<p><b>Models:</b> User, Category, Expense, Budget. <b>Auth:</b> Django's built-in sign-up/login so every user sees only their data. <b>Database:</b> MySQL with foreign keys for fast history queries. <b>Frontend:</b> JavaScript charts that update as you add expenses.</p>
<pre><code>class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    spent_on = models.DateField()</code></pre>
<p>Add monthly budget alerts and export to CSV, and you have a resume-ready project.</p>
""",
    },
]


def all_tags():
    seen = {}
    for p in POSTS:
        for t in p["tags"]:
            seen[t] = seen.get(t, 0) + 1
    return sorted(seen)


def get_post(slug):
    return next((p for p in POSTS if p["slug"] == slug), None)
