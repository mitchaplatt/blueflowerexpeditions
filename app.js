// Builds the page from videos.js. You shouldn't need to edit this file.
(function () {
  const site = window.SITE || (typeof SITE !== "undefined" ? SITE : {});
  const videos = (typeof VIDEOS !== "undefined" ? VIDEOS : []).map(normalize).filter(Boolean);
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Pull the 11-character video ID out of any YouTube link format.
  function parseId(url) {
    url = String(url || "").trim();
    if (/^[\w-]{11}$/.test(url)) return url;
    const m = url.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/|\/live\/)([\w-]{11})/);
    return m ? m[1] : null;
  }

  function normalize(v) {
    const id = parseId(v.url);
    if (!id) { console.warn("Couldn't read a YouTube ID from:", v.url); return null; }
    return {
      ...v,
      id,
      vertical: v.vertical ?? /\/shorts\//.test(v.url || ""),
      thumb: v.thumbnail || `https://i.ytimg.com/vi/${id}/hqdefault.jpg`,
      hiThumb: v.thumbnail || `https://i.ytimg.com/vi/${id}/maxresdefault.jpg`,
    };
  }

  function embedSrc(id, autoplay) {
    const p = new URLSearchParams({ rel: "0", modestbranding: "1", playsinline: "1", autoplay: autoplay ? "1" : "0" });
    return `https://www.youtube-nocookie.com/embed/${id}?${p}`;
  }
  function iframe(id, autoplay, title) {
    return `<iframe src="${embedSrc(id, autoplay)}" title="${esc(title)}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`;
  }

  function tile(v, hi) {
    const img = hi ? v.hiThumb : v.thumb;
    // maxresdefault doesn't exist for every upload; fall back to hqdefault.
    return `<div class="tile${v.vertical ? " vertical" : ""}" data-id="${v.id}" role="button" tabindex="0" aria-label="Play ${esc(v.title)}">
      <img src="${img}" alt="${esc(v.title)}" loading="lazy" onerror="if(!this.dataset.f){this.dataset.f=1;this.src='${v.thumb}'}">
      <span class="play"></span></div>`;
  }
  const sub = (v) => [v.place, v.year, v.category].filter(Boolean).map(esc).join(" · ");

  // ---- Site text ----
  const mail = (subj) => `mailto:${site.email}?subject=${encodeURIComponent(subj)}`;
  if (site.email) {
    $("email").textContent = site.email; $("email").href = mail("Hello");
    $("cta-list").href = mail("Add me to the trip list");
    $("cta-list-2").href = mail("Add me to the trip list");
    $("cta-resort").href = mail("Partnership");
  }
  $("links").innerHTML = [[site.instagramLabel || "Instagram", site.instagram], ["YouTube", site.youtube]]
    .filter(([, u]) => u).map(([n, u]) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(n)} ↗</a>`).join("");
  $("footer").textContent = `© ${new Date().getFullYear()} ${site.brand || ""}`;

  // ---- Hero (featured video, else the first one) ----
  const hero = videos.find((v) => v.featured) || videos[0];
  if (hero) {
    $("hero").innerHTML = tile({ ...hero, vertical: false }, true) +
      `<div class="hero-caption"><span><strong>${esc(hero.title)}</strong></span><span>${sub(hero)}</span></div>`;
    const t = $("hero").querySelector(".tile");
    const playInline = () => { t.outerHTML = iframe(hero.id, true, hero.title); };
    hero.vertical ? t.addEventListener("click", () => openModal(hero)) : t.addEventListener("click", playInline);
    t.addEventListener("keydown", (e) => { if (e.key === "Enter") t.click(); });
  }

  // ---- Grid ----
  const grid = $("grid");
  const rest = videos.filter((v) => v !== hero);
  if (!videos.length) {
    grid.innerHTML = `<div class="empty"><strong>Coming soon</strong>
      More films coming soon.</div>`;
  } else if (!rest.length) {
    grid.innerHTML = `<div class="empty"><strong>More films coming soon</strong>The latest is playing at the top of the page.</div>`;
  } else {
    grid.innerHTML = rest.map((v) => `<article class="card" data-cat="${esc(v.category)}">
      ${tile(v)}<div class="card-meta"><h3>${esc(v.title)}</h3><p>${sub(v)}</p></div></article>`).join("");
  }
  grid.querySelectorAll(".tile").forEach((t) => {
    const v = videos.find((x) => x.id === t.dataset.id);
    t.addEventListener("click", () => openModal(v));
    t.addEventListener("keydown", (e) => { if (e.key === "Enter") openModal(v); });
  });

  // ---- Category filters (only shown with 2+ categories) ----
  const cats = [...new Set(rest.map((v) => v.category).filter(Boolean))];
  if (cats.length > 1) {
    const f = $("filters");
    f.innerHTML = ["All", ...cats].map((c, i) => `<button class="${i ? "" : "active"}" data-c="${esc(c)}">${esc(c)}</button>`).join("");
    f.addEventListener("click", (e) => {
      const b = e.target.closest("button"); if (!b) return;
      f.querySelectorAll("button").forEach((x) => x.classList.toggle("active", x === b));
      grid.querySelectorAll(".card").forEach((card) => card.classList.toggle("hidden", b.dataset.c !== "All" && card.dataset.cat !== b.dataset.c));
    });
  }

  // ---- Modal player ----
  const modal = $("modal");
  function openModal(v) {
    const p = $("modal-player");
    p.className = "player" + (v.vertical ? " vertical" : "");
    p.innerHTML = iframe(v.id, true, v.title);
    $("modal-meta").innerHTML = `<h3>${esc(v.title)}</h3><p class="sub">${sub(v)}</p>${v.description ? `<p class="desc">${esc(v.description)}</p>` : ""}`;
    modal.classList.add("open"); modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }
  function closeModal() {
    modal.classList.remove("open"); modal.setAttribute("aria-hidden", "true");
    $("modal-player").innerHTML = ""; // stops playback
    document.body.style.overflow = "";
  }
  $("modal-close").addEventListener("click", closeModal);
  modal.addEventListener("click", (e) => { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeModal(); });

})();
