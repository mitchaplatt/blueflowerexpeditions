// Blue Flower Expeditions site behavior. Content lives in /videos.js (contact info and films).
(function () {
  document.documentElement.classList.remove("no-js");
  const site = (typeof SITE !== "undefined" ? SITE : {});
  const videos = (typeof VIDEOS !== "undefined" ? VIDEOS : []).map(normalize).filter(Boolean);
  const one = (s, r) => (r || document).querySelector(s);
  const all = (s, r) => Array.from((r || document).querySelectorAll(s));
  const esc = (s) => String(s || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // ---- nav ----
  const toggle = one(".nav-toggle"), nav = one(".nav");
  if (toggle && nav) {
    const setOpen = (open) => {
      nav.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    };
    toggle.addEventListener("click", () => setOpen(!nav.classList.contains("open")));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.classList.contains("open")) { setOpen(false); toggle.focus(); } });
    all(".nav a").forEach((a) => a.addEventListener("click", () => setOpen(false)));
  }

  // ---- email links: <a data-mail="Subject line"> ----
  const mail = (subj) => "mailto:" + site.email + (subj ? "?subject=" + encodeURIComponent(subj) : "");
  all("[data-mail]").forEach((a) => { if (site.email) a.href = mail(a.dataset.mail); });
  all("[data-email-text]").forEach((a) => { if (site.email) { a.textContent = site.email; a.href = mail(a.dataset.emailText || "Hello"); } });
  all("[data-social]").forEach((el) => {
    el.innerHTML = [[site.instagramLabel || "Instagram", site.instagram], ["YouTube", site.youtube], ["Community", site.community]]
      .filter((p) => p[1]).map((p) => `<a href="${esc(p[1])}" target="_blank" rel="noopener">${esc(p[0])} ↗</a>`).join("");
  });
  all("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));


  // ---- Skool group links: <a data-community> ----
  all("[data-community]").forEach((a) => { if (site.community) { a.href = site.community; a.target = "_blank"; a.rel = "noopener"; } });

  // ---- email signup: posts to the Kit form in SITE.signupForm ----
  all("[data-signup]").forEach((form) => {
    const input = form.querySelector('input[type="email"]'), btn = form.querySelector("button"), msg = form.querySelector(".signup-msg");
    const say = (t, bad) => { msg.textContent = t; form.classList.toggle("error", !!bad); };
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = input.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { say("Please enter a valid email address.", true); input.focus(); return; }
      if (!site.signupForm) {
        window.location.href = "mailto:" + site.email + "?subject=" + encodeURIComponent("Add me to the trip list") + "&body=" + encodeURIComponent("Please add " + email + " to the trip list.");
        return;
      }
      const url = "https://app.kit.com/forms/" + encodeURIComponent(site.signupForm) + "/subscriptions";
      btn.disabled = true; say("Adding you...");
      fetch(url, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then((r) => r.json())
        .then((d) => {
          if (d && (d.status === "success" || d.status === "quarantined")) {
            form.classList.add("done"); input.value = "";
            say("You're on the list. Check your inbox to confirm.");
          } else { btn.disabled = false; say("That didn't go through. Please try again.", true); }
        })
        .catch(() => { form.action = url; form.method = "post"; form.submit(); });
    });
  });

  // ---- inquiry form: builds an email from the answers (nothing is stored) ----
  all("[data-inquiry]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const lines = [];
      const seen = {};
      data.forEach((v, k) => { if (!String(v).trim()) return; seen[k] = seen[k] ? seen[k] + ", " + v : String(v); });
      Object.keys(seen).forEach((k) => lines.push(k + ": " + seen[k]));
      const subject = "Trip inquiry" + (seen["Name"] ? " from " + seen["Name"] : "");
      if (!site.email) { alert("Email isn't set up yet. Please try again soon."); return; }
      window.location.href = "mailto:" + site.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\r\n") + "\r\n\r\n");
    });
  });

  // ---- reveal on scroll ----
  const els = all(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
    els.forEach((el) => io.observe(el));
  } else els.forEach((el) => el.classList.add("in"));

  // ---- videos ----
  function parseId(url) {
    url = String(url || "").trim();
    if (/^[\w-]{11}$/.test(url)) return url;
    const m = url.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/|\/live\/)([\w-]{11})/);
    return m ? m[1] : null;
  }
  function normalize(v) {
    const id = parseId(v.url);
    if (!id) { console.warn("Couldn't read a YouTube ID from:", v.url); return null; }
    return Object.assign({}, v, { id, vertical: v.vertical != null ? v.vertical : /\/shorts\//.test(v.url || ""),
      thumb: v.thumbnail || `https://i.ytimg.com/vi/${id}/hqdefault.jpg`,
      hiThumb: v.thumbnail || `https://i.ytimg.com/vi/${id}/maxresdefault.jpg` });
  }
  const embedSrc = (id, autoplay) => `https://www.youtube-nocookie.com/embed/${id}?` + new URLSearchParams({ rel: "0", modestbranding: "1", playsinline: "1", autoplay: autoplay ? "1" : "0" });
  const iframe = (id, autoplay, title) => `<iframe src="${embedSrc(id, autoplay)}" title="${esc(title)}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`;
  const tile = (v, hi) => `<div class="tile${v.vertical ? " vertical" : ""}" data-id="${v.id}" role="button" tabindex="0" aria-label="Play ${esc(v.title)}">
      <img src="${hi ? v.hiThumb : v.thumb}" alt="" loading="lazy" onerror="if(!this.dataset.f){this.dataset.f=1;this.src='${v.thumb}'}"><span class="play" aria-hidden="true"></span></div>`;
  const sub = (v) => [v.place, v.year, v.category].filter(Boolean).map(esc).join(" · ");
  const featured = videos.find((v) => v.featured) || videos[0];
  const onActivate = (el, fn) => {
    el.addEventListener("click", fn);
    el.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fn(); } });
  };

  // Featured film: <div data-feature-film></div>
  all("[data-feature-film]").forEach((box) => {
    if (!featured) { box.innerHTML = `<div class="empty"><strong>Films coming soon</strong></div>`; return; }
    box.innerHTML = `<div class="frame">${tile(Object.assign({}, featured, { vertical: false }), true)}</div>
      <div class="film-caption"><strong>${esc(featured.title)}</strong><span>${sub(featured)}</span></div>`;
    const t = one(".tile", box);
    onActivate(t, () => {
      if (featured.vertical) return openModal(featured);
      t.outerHTML = iframe(featured.id, true, featured.title);
      const f = one("iframe", box); if (f) f.focus();
    });
  });

  // Film grid: <div data-film-grid data-include-featured="true"></div> plus optional <div data-film-filters></div>
  all("[data-film-grid]").forEach((grid) => {
    const list = grid.dataset.includeFeatured === "true" ? videos : videos.filter((v) => v !== featured);
    const limit = parseInt(grid.dataset.limit || "0", 10);
    const shown = limit ? list.slice(0, limit) : list;
    if (!shown.length) {
      all("[data-more-films]").forEach((h) => (h.hidden = true));
      grid.innerHTML = `<div class="empty" style="grid-column:1/-1"><strong>More films are on the way</strong>New work is added here as it's edited.</div>`;
      return;
    }
    grid.innerHTML = shown.map((v) => `<article class="card-film" data-cat="${esc(v.category)}">${tile(v)}<h3>${esc(v.title)}</h3><p>${sub(v)}</p></article>`).join("");
    all(".tile", grid).forEach((t) => {
      const v = videos.find((x) => x.id === t.dataset.id);
      onActivate(t, () => openModal(v));
    });
    const f = grid.previousElementSibling && grid.previousElementSibling.matches("[data-film-filters]") ? grid.previousElementSibling : null;
    const cats = Array.from(new Set(shown.map((v) => v.category).filter(Boolean)));
    if (f && cats.length > 1) {
      f.innerHTML = ["All"].concat(cats).map((c, i) => `<button type="button" class="${i ? "" : "active"}" aria-pressed="${i ? "false" : "true"}" data-c="${esc(c)}">${esc(c)}</button>`).join("");
      f.addEventListener("click", (e) => {
        const b = e.target.closest("button"); if (!b) return;
        all("button", f).forEach((x) => { x.classList.toggle("active", x === b); x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        all(".card-film", grid).forEach((c) => c.classList.toggle("hidden", b.dataset.c !== "All" && c.dataset.cat !== b.dataset.c));
      });
    }
  });

  // ---- modal ----
  const modal = one("#modal");
  let lastFocus = null;
  function openModal(v) {
    if (!modal || !v) return;
    lastFocus = document.activeElement;
    const p = one("#modal-player");
    p.className = "player" + (v.vertical ? " vertical" : "");
    p.innerHTML = iframe(v.id, true, v.title);
    one("#modal-meta").innerHTML = `<h3>${esc(v.title)}</h3><p class="sub">${sub(v)}</p>${v.description ? `<p class="desc">${esc(v.description)}</p>` : ""}`;
    modal.classList.add("open"); modal.setAttribute("aria-hidden", "false");
    all("body > header, body > main, body > footer").forEach((el) => el.setAttribute("inert", ""));
    document.body.style.overflow = "hidden";
    one("#modal-close").focus();
  }
  function closeModal() {
    if (!modal || !modal.classList.contains("open")) return;
    modal.classList.remove("open"); modal.setAttribute("aria-hidden", "true");
    all("body > header, body > main, body > footer").forEach((el) => el.removeAttribute("inert"));
    one("#modal-player").innerHTML = "";
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }
  if (modal) {
    one("#modal-close").addEventListener("click", closeModal);
    modal.addEventListener("click", (e) => { if (e.target === modal) closeModal(); });
    document.addEventListener("keydown", (e) => {
      if (!modal.classList.contains("open")) return;
      if (e.key === "Escape") return closeModal();
      if (e.key === "Tab") {
        const f = all("button, iframe", modal);
        const first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }
})();
