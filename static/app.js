(() => {
  const $ = (s) => document.querySelector(s);
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // nav + progress
  const nav = $("#nav"), prog = $("#progress");
  const sectionLinks = Array.from(nav.querySelectorAll('nav a[href^="#"]'));
  const sections = [
    { id: "home", link: nav.querySelector(".logo") },
    ...sectionLinks.map((link) => ({ id: link.hash.slice(1), link })),
  ].map((item) => ({ ...item, section: document.getElementById(item.id) }))
    .filter((item) => item.section);
  const updateActiveSection = () => {
    let active = sections[0];
    const marker = innerHeight * 0.35;
    for (const item of sections) {
      if (item.section.getBoundingClientRect().top <= marker) active = item;
    }
    if (scrollY + innerHeight >= document.documentElement.scrollHeight - 2) {
      active = sections[sections.length - 1];
    }
    for (const item of sections) {
      const isActive = item === active;
      item.link.classList.toggle("active", isActive);
      if (isActive) item.link.setAttribute("aria-current", "location");
      else item.link.removeAttribute("aria-current");
    }
  };
  addEventListener("scroll", () => {
    nav.classList.toggle("scrolled", scrollY > 30);
    const h = document.documentElement;
    prog.style.width = (scrollY / (h.scrollHeight - innerHeight)) * 100 + "%";
    updateActiveSection();
  }, { passive: true });
  addEventListener("resize", updateActiveSection);
  updateActiveSection();

  // cursor glow
  const glow = $("#cursorGlow");
  addEventListener("pointermove", (e) => { glow.style.left = e.clientX + "px"; glow.style.top = e.clientY + "px"; });

  // typed roles
  const typed = $("#typed");
  const roles = typed.dataset.roles.split("|");
  let r = 0, c = 0, del = false;
  (function tick() {
    const w = roles[r];
    typed.textContent = w.slice(0, c);
    if (!del && c === w.length) { del = true; return setTimeout(tick, 1400); }
    if (del && c === 0) { del = false; r = (r + 1) % roles.length; }
    c += del ? -1 : 1;
    setTimeout(tick, del ? 35 : 75);
  })();

  // interactive code showcase
  const codeExamples = [
    {
      file: "trainer.py",
      code: `class AITrainer:
    topics = ["Python", "Django", "AI/ML"]
    goal = "Build skills by building projects"

    def mentor(self, learner):
        return learner.build_and_learn()`,
    },
    {
      file: "ml_model.py",
      code: `import pandas as pd
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("training_data.csv")
model = RandomForestClassifier()
model.fit(data.features, data.target)
print("Model ready to evaluate")`,
    },
    {
      file: "genai_app.py",
      code: `from google import genai

client = genai.Client()
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Explain this Python concept simply",
)
print(response.text)`,
    },
    {
      file: "fastapi_app.py",
      code: `from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ready"}`,
    },
    {
      file: "data_analysis.py",
      code: `import pandas as pd

scores = pd.read_csv("student_scores.csv")
averages = scores.groupby("course")["score"].mean()
print(averages.sort_values(ascending=False))`,
    },
  ];
  const codeFilename = $("#codeFilename"), codeSnippet = $("#codeSnippet");
  const nextCode = $("#nextCode");
  const codeCard = nextCode.closest(".code");
  let activeExample = 0;
  let typingTimer, hoverTimer;
  const showNextExample = () => {
    activeExample = (activeExample + 1) % codeExamples.length;
    codeFilename.textContent = codeExamples[activeExample].file;
    const nextText = codeExamples[activeExample].code;
    clearTimeout(typingTimer);
    if (reduce) {
      codeSnippet.textContent = nextText;
      return;
    }
    codeSnippet.textContent = "";
    codeSnippet.classList.add("is-typing");
    let position = 0;
    const typeNext = () => {
      position = Math.min(position + 3, nextText.length);
      codeSnippet.textContent = nextText.slice(0, position);
      if (position < nextText.length) typingTimer = setTimeout(typeNext, 14);
      else codeSnippet.classList.remove("is-typing");
    };
    typeNext();
  };
  nextCode.addEventListener("click", () => {
    clearTimeout(hoverTimer);
    showNextExample();
  });
  codeCard.addEventListener("pointerenter", (event) => {
    if (event.pointerType === "mouse") hoverTimer = setTimeout(showNextExample, 450);
  });
  codeCard.addEventListener("pointerleave", () => clearTimeout(hoverTimer));

  // reveal, counters, language bars
  const countFrames = new WeakMap();
  const count = (el) => {
    const to = Number(el.dataset.to);
    const start = 0;
    const startedAt = performance.now();
    const duration = 850;
    const previousFrame = countFrames.get(el);
    if (previousFrame) cancelAnimationFrame(previousFrame);
    if (reduce) {
      el.textContent = to;
      return;
    }
    el.textContent = start;
    const step = () => {
      const progress = Math.min((performance.now() - startedAt) / duration, 1);
      const eased = 1 - (1 - progress) ** 3;
      el.textContent = Math.round(start + (to - start) * eased);
      if (progress < 1) countFrames.set(el, requestAnimationFrame(step));
      else {
        el.textContent = to;
        countFrames.delete(el);
      }
    };
    countFrames.set(el, requestAnimationFrame(step));
  };
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    e.target.classList.add("in");
    e.target.querySelectorAll(".count").forEach(count);
    e.target.querySelectorAll(".bar i").forEach((b) => (b.style.width = b.dataset.w + "%"));
    io.unobserve(e.target);
  }), { threshold: 0.15 });
  document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
  document.querySelectorAll(".stat").forEach((stat) => {
    const value = stat.querySelector(".count");
    ["pointerenter", "focus"].forEach((event) => stat.addEventListener(event, () => count(value)));
  });

  // 3D tilt
  document.querySelectorAll(".tilt").forEach((el) => {
    el.addEventListener("pointermove", (e) => {
      const b = el.getBoundingClientRect();
      const x = (e.clientX - b.left) / b.width - 0.5, y = (e.clientY - b.top) / b.height - 0.5;
      el.style.transform = `perspective(800px) rotateY(${x * 3}deg) rotateX(${-y * 3}deg)`;
    });
    el.addEventListener("pointerleave", () => (el.style.transform = ""));
  });

  // neural-network canvas
  const cv = $("#net"), ctx = cv.getContext("2d");
  let W, H, pts = [];
  const size = () => { W = cv.width = innerWidth; H = cv.height = innerHeight; };
  size(); addEventListener("resize", size);
  for (let i = 0; i < 70; i++) pts.push({ x: Math.random() * innerWidth, y: Math.random() * innerHeight, vx: (Math.random() - .5) * .5, vy: (Math.random() - .5) * .5 });
  (function draw() {
    ctx.clearRect(0, 0, W, H);
    for (const p of pts) {
      if (!reduce) { p.x += p.vx; p.y += p.vy; }
      if (p.x < 0 || p.x > W) p.vx *= -1;
      if (p.y < 0 || p.y > H) p.vy *= -1;
      ctx.fillStyle = "rgba(34,228,255,.8)"; ctx.beginPath(); ctx.arc(p.x, p.y, 1.8, 0, 7); ctx.fill();
    }
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
      const d = Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y);
      if (d < 130) { ctx.strokeStyle = `rgba(139,92,246,${1 - d / 130})`; ctx.beginPath(); ctx.moveTo(pts[i].x, pts[i].y); ctx.lineTo(pts[j].x, pts[j].y); ctx.stroke(); }
    }
    requestAnimationFrame(draw);
  })();

  // contact form -> FastAPI
  const form = $("#contactForm"), msg = $("#formMsg");
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    msg.textContent = "Sending…";
    try {
      const res = await fetch("/api/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(Object.fromEntries(new FormData(form))) });
      const j = await res.json();
      msg.textContent = typeof j.detail === "string" ? j.detail : "Please check your details and try again.";
      if (j.saved) form.reset();
    } catch { msg.textContent = "Network error. Please try again."; }
  });
})();
