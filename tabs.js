/* Shared bottom tab bar (Today · Practice · Listen · Lab) and episode-release helpers.
   Used by index.html, story.html and diagrams.html on their home screens. */
(function(){
  const css = `
  .tabbar{position:fixed;left:0;right:0;bottom:0;z-index:5;background:var(--card);border-top:1px solid var(--line);
    padding:4px 8px calc(4px + env(safe-area-inset-bottom))}
  .tabbar .in{max-width:640px;margin:0 auto;display:flex}
  .tabbar a{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;padding:6px 0;text-decoration:none;
    color:var(--muted);font-size:.72rem;font-weight:600;position:relative;border-radius:10px}
  .tabbar a svg{width:24px;height:24px;fill:currentColor}
  .tabbar a.on{color:var(--accent)}
  .tabbar a .dot{position:absolute;top:4px;left:calc(50% + 8px);width:9px;height:9px;border-radius:50%;background:#e11d48;
    border:2px solid var(--card)}
  body.has-tabs main{padding-bottom:96px}`;
  const ICONS = {
    today:'<svg viewBox="0 0 24 24"><path d="M7 2v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-2V2h-2v2H9V2H7zm-2 7h14v11H5V9zm2 2v3h3v-3H7z"/></svg>',
    practice:'<svg viewBox="0 0 24 24"><path d="M9 11.2 6.8 9 5.4 10.4 9 14l9-9-1.4-1.4L9 11.2zM19 19H5V5h8V3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-8h-2v8z"/></svg>',
    listen:'<svg viewBox="0 0 24 24"><path d="M12 3a9 9 0 0 0-9 9v7a2 2 0 0 0 2 2h3v-8H5v-1a7 7 0 0 1 14 0v1h-3v8h3a2 2 0 0 0 2-2v-7a9 9 0 0 0-9-9z"/></svg>',
    lab:'<svg viewBox="0 0 24 24"><path d="M9 2v2h1v5.2L4.6 18.4A2.4 2.4 0 0 0 6.7 22h10.6a2.4 2.4 0 0 0 2.1-3.6L14 9.2V4h1V2H9zm3 2v5.7l2.1 3.3H9.9L12 9.7V4z"/></svg>'
  };
  const TABS = [["today","./#today","Today"],["practice","./#practice","Practice"],["listen","story.html","Listen"],["lab","diagrams.html","Lab"]];

  const ls = {
    get(k, d){ try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch(e){ return d; } },
    set(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  };
  // ?preview=1 shows episodes before their unlock time (for checking); ?preview=0 turns it off
  const qp = new URLSearchParams(location.search).get("preview");
  if (qp != null) ls.set("apq-preview", qp === "1");

  const API = {
    released(item){ return !item.release || ls.get("apq-preview", false) || Date.parse(item.release) <= Date.now(); },
    seen(){ return ls.get("apq-seen-eps", []); },
    markSeen(id){ const s = API.seen(); if (!s.includes(id)) { s.push(id); ls.set("apq-seen-eps", s); } },
    unlockLabel(iso){
      const d = new Date(iso), now = new Date();
      const day = d.toDateString() === now.toDateString() ? "today"
        : d.toDateString() === new Date(now.getTime() + 864e5).toDateString() ? "tomorrow"
        : d.toLocaleDateString("en-US", {weekday:"short"});
      return `${day} at ${d.toLocaleTimeString("en-US", {hour:"numeric", minute:"2-digit"}).replace(":00","")}`;
    },
    async episodes(){
      try { return await fetch("stories/index.json").then(r => r.json()); } catch(e){ return []; }
    },
    async mount(active){
      if (!document.getElementById("tabcss")) {
        const st = document.createElement("style"); st.id = "tabcss"; st.textContent = css; document.head.appendChild(st);
      }
      API.unmount();
      const nav = document.createElement("nav"); nav.className = "tabbar"; nav.id = "tabbar";
      nav.innerHTML = `<div class="in">${TABS.map(([id, href, label]) =>
        `<a href="${href}" class="${id === active ? "on" : ""}" data-tab="${id}">${ICONS[id]}<span>${label}</span></a>`).join("")}</div>`;
      document.body.appendChild(nav); document.body.classList.add("has-tabs");
      // same-page tabs on index.html switch by hash
      nav.querySelectorAll('a[href^="./#"]').forEach(a => a.addEventListener("click", e => {
        if (/index\.html$|\/$/.test(location.pathname)) { e.preventDefault(); location.hash = a.getAttribute("href").slice(2); }
      }));
      // new-episode dot on Listen
      const eps = await API.episodes(), seen = API.seen();
      const fresh = eps.some(e => (e.group === "prebrief" || e.group === "review") && API.released(e) && !seen.includes(e.id));
      if (fresh && active !== "listen" && document.getElementById("tabbar") === nav) {
        const d = document.createElement("i"); d.className = "dot"; d.setAttribute("aria-label", "New episode");
        nav.querySelector('[data-tab="listen"]').appendChild(d);
      }
    },
    unmount(){ const n = document.getElementById("tabbar"); if (n) n.remove(); document.body.classList.remove("has-tabs"); }
  };
  window.APTabs = API;
})();
