(() => {
  const $ = (s) => document.querySelector(s);
  const nav = $("#nav"), prog = $("#progress");
  addEventListener("scroll", () => {
    nav.classList.toggle("scrolled", scrollY > 30);
    const h = document.documentElement;
    prog.style.width = (scrollY / Math.max(1, h.scrollHeight - innerHeight)) * 100 + "%";
  }, { passive: true });

  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: 0.1 });
  document.querySelectorAll(".reveal").forEach((el) => io.observe(el));

  // 3D tilt
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.querySelectorAll(".tilt").forEach((el) => {
      el.addEventListener("pointermove", (e) => {
        const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.transform = `perspective(800px) rotateY(${x * 6}deg) rotateX(${-y * 6}deg) translateY(-4px)`;
      });
      el.addEventListener("pointerleave", () => (el.style.transform = ""));
    });
  }

  // filter + search
  const cards = [...document.querySelectorAll(".post-card[data-tags]")];
  if (!cards.length) return;
  let tag = "All", q = "";
  const apply = () => {
    let n = 0;
    cards.forEach((c) => {
      const ok = (tag === "All" || c.dataset.tags.split("|").includes(tag)) && c.dataset.text.includes(q);
      c.classList.toggle("hide", !ok); if (ok) n++;
    });
    $("#noResults").hidden = n > 0;
  };
  $("#tagRow").addEventListener("click", (e) => {
    const b = e.target.closest(".tag"); if (!b) return;
    document.querySelectorAll(".tag").forEach((t) => t.classList.toggle("active", t === b));
    tag = b.dataset.tag; apply();
  });
  $("#blogSearch").addEventListener("input", (e) => { q = e.target.value.trim().toLowerCase(); apply(); });
})();
