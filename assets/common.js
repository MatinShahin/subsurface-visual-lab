/* =====================================================================
   Subsurface Visual Lab — shared runtime (no dependencies, works offline)
   Developed by Matin Shahin · MIT License
   ===================================================================== */
(function (global) {
  "use strict";
  const SVL = {};
  SVL.version = "1.1";
  SVL.author = "Matin Shahin";
  SVL.org = "";

  /* ---------------- theme: dark (main) and light ----------------
     Stage scenes and charts are drawn once in the dark palette; in light mode every colour handed to a
     canvas is mapped to its light-theme counterpart (lightness inverted for surfaces/text, data hues
     darkened for contrast). One mechanism keeps all 16 tools consistent. */
  const THEME_KEY = "svl-theme";
  SVL.theme = (function () {
    let t = null;
    try { t = new URLSearchParams(location.search).get("theme"); } catch (e) {}
    if (!t && global.SVL_ASSETS && global.SVL_ASSETS.theme) t = global.SVL_ASSETS.theme;
    if (!t) { try { t = localStorage.getItem(THEME_KEY); } catch (e) {} }
    return t === "light" ? "light" : "dark";
  })();
  SVL.light = SVL.theme === "light";
  document.documentElement.setAttribute("data-theme", SVL.theme);
  /* exact pairs: validated categorical palette (light: CVD ΔE ≥ 10 adjacent on #f8fafd) and status colours */
  const LMAP = { "#13a6c4": "#0f86a8", "#cf800a": "#b8600a", "#25a476": "#13906a", "#9575e8": "#7356e0", "#e0559a": "#c93a80",
    "#2fd08a": "#13875a", "#f5b53d": "#b26a00", "#ff5d6c": "#d12f45", "#19d3f5": "#0a8fb5", "#7c3aed": "#6d28d9" };
  function parseColor(c) {
    c = c.trim().toLowerCase();
    if (c[0] === "#") {
      let h = c.slice(1); if (h.length === 3 || h.length === 4) h = h.split("").map(x => x + x).join("");
      if (h.length !== 6 && h.length !== 8) return null;
      return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16), h.length === 8 ? parseInt(h.slice(6, 8), 16) / 255 : 1, h.length === 8];
    }
    const m = c.match(/^rgba?\(([^)]+)\)$/); if (!m) { if (c === "white") return [255, 255, 255, 1]; if (c === "black") return [0, 0, 0, 1]; return null; }
    const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); if (p.length < 3) return null;
    return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1, true];
  }
  function rgb2hsl(r, g, b) { r /= 255; g /= 255; b /= 255; const mx = Math.max(r, g, b), mn = Math.min(r, g, b); let h = 0, s = 0; const l = (mx + mn) / 2; if (mx !== mn) { const d = mx - mn; s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h /= 6; } return [h, s, l]; }
  function hsl2rgb(h, s, l) { const f = (p, q, t) => { if (t < 0) t += 1; if (t > 1) t -= 1; return t < 1 / 6 ? p + (q - p) * 6 * t : t < 1 / 2 ? q : t < 2 / 3 ? p + (q - p) * (2 / 3 - t) * 6 : p; }; if (!s) return [l, l, l].map(v => Math.round(v * 255)); const q = l < 0.5 ? l * (1 + s) : l + s - l * s, p = 2 * l - q; return [f(p, q, h + 1 / 3), f(p, q, h), f(p, q, h - 1 / 3)].map(v => Math.round(v * 255)); }
  const _lc = new Map();
  SVL.toLight = function (c) {
    if (typeof c !== "string") return c;
    let v = _lc.get(c); if (v !== undefined) return v;
    v = c; const key = c.trim().toLowerCase();
    if (LMAP[key]) v = LMAP[key];
    else {
      const p = parseColor(key);
      if (p) {
        let [h, s, l] = rgb2hsl(p[0], p[1], p[2]);
        if (l < 0.38 || l > 0.86 || s < 0.28 || (l > 0.78 && s < 0.6)) { if (l < 0.2) s *= 0.6; l = 0.965 - 0.84 * l; }   // surfaces, rock, text: invert lightness
        else l = Math.min(l, 0.5);                                                                                          // fluids, accents: keep hue, darken for contrast
        const [r, g, b] = hsl2rgb(h, s, l);
        v = p[4] ? `rgba(${r},${g},${b},${+p[3].toFixed(3)})` : "#" + [r, g, b].map(x => x.toString(16).padStart(2, "0")).join("");
      }
    }
    _lc.set(c, v); return v;
  };
  (function patchCanvas() {
    if (typeof CanvasRenderingContext2D === "undefined") return;
    const P = CanvasRenderingContext2D.prototype;
    ["fillStyle", "strokeStyle", "shadowColor"].forEach(k => {
      const d = Object.getOwnPropertyDescriptor(P, k); if (!d || !d.set) return;
      Object.defineProperty(P, k, { configurable: true, enumerable: d.enumerable, get() { return d.get.call(this); }, set(v) { d.set.call(this, SVL.light && typeof v === "string" ? SVL.toLight(v) : v); } });
    });
    if (typeof CanvasGradient !== "undefined") { const acs = CanvasGradient.prototype.addColorStop; CanvasGradient.prototype.addColorStop = function (o, c) { return acs.call(this, o, SVL.light ? SVL.toLight(c) : c); }; }
  })();
  /* inline colours in the DOM (legend swatches, tooltip chips…) follow the same mapping */
  const COLRX = /#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)/g;
  function remapEl(el) {
    if (!el.getAttribute || el.closest && el.closest("header.svl-header, .svl-footer")) return;
    const cur = el.getAttribute("style"); if (!cur) return;
    if (el.__svlM === cur) return;                 // already mapped by us
    if (!SVL.light) { if (el.__svlO !== undefined && el.__svlM === cur) el.setAttribute("style", el.__svlO); return; }
    if (!COLRX.test(cur)) { COLRX.lastIndex = 0; return; } COLRX.lastIndex = 0;
    const m = cur.replace(COLRX, x => SVL.toLight(x)); el.__svlO = cur; el.__svlM = m; if (m !== cur) el.setAttribute("style", m);
  }
  function remapTree(root) { if (!root || !root.querySelectorAll) return; if (root.hasAttribute && root.hasAttribute("style")) remapEl(root); root.querySelectorAll("[style]").forEach(remapEl); }
  function restoreTree() { document.querySelectorAll("[style]").forEach(el => { if (el.__svlO !== undefined && el.getAttribute("style") === el.__svlM) el.setAttribute("style", el.__svlO); el.__svlO = el.__svlM = undefined; }); }
  SVL._redraws = [];
  SVL.setTheme = function (t, quiet) {
    t = t === "light" ? "light" : "dark"; SVL.theme = t; SVL.light = t === "light";
    document.documentElement.setAttribute("data-theme", t);
    try { localStorage.setItem(THEME_KEY, t); } catch (e) {}
    if (SVL.light) remapTree(document.body); else restoreTree();
    document.querySelectorAll(".svl-theme").forEach(b => { b.textContent = SVL.light ? "☾" : "☀"; b.title = SVL.light ? "Switch to dark theme (main)" : "Switch to light theme"; b.setAttribute("aria-label", b.title); });
    SVL._redraws.forEach(f => { try { f(); } catch (e) {} });
    window.dispatchEvent(new Event("svl-theme"));
    if (!quiet && global.SVL_ASSETS && global.SVL_ASSETS.embedded) { try { parent.postMessage({ svl: "theme", v: t }, "*"); } catch (e) {} }
  };
  document.addEventListener("DOMContentLoaded", () => {
    if (SVL.light) remapTree(document.body);
    document.querySelectorAll("header.svl-header").forEach(h => {
      if (h.querySelector(".svl-theme")) return;
      const b = SVL.el("button", { class: "svl-theme", type: "button" }, SVL.light ? "☾" : "☀");
      b.title = SVL.light ? "Switch to dark theme (main)" : "Switch to light theme"; b.setAttribute("aria-label", b.title);
      b.onclick = () => SVL.setTheme(SVL.light ? "dark" : "light");
      const nav = h.querySelector(".svl-nav"); nav ? h.insertBefore(b, nav) : h.appendChild(b);
    });
  });
  window.addEventListener("message", e => { const d = e.data || {}; if (d.svl === "set-theme") SVL.setTheme(d.v, true); });

  /* ---------------- math helpers ---------------- */
  SVL.clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  SVL.lerp = (a, b, t) => a + (b - a) * t;
  SVL.linspace = (a, b, n) => Array.from({ length: n }, (_, i) => a + (b - a) * i / (n - 1));
  SVL.fmt = function (v, d) {
    if (v === null || v === undefined || !isFinite(v)) return "—";
    if (d === undefined) {
      const a = Math.abs(v);
      d = a >= 1000 ? 0 : a >= 100 ? 1 : a >= 10 ? 1 : a >= 1 ? 2 : 3;
    }
    return v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  };
  /* seeded RNG (mulberry32) so runs are reproducible */
  SVL.rng = function (seed) {
    let a = seed >>> 0;
    const r = function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    r.normal = function () { let u = 0, v = 0; while (u === 0) u = r(); while (v === 0) v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
    return r;
  };
  /* Exponential integral E1(x) — Abramowitz & Stegun 5.1.53 / 5.1.56 */
  SVL.E1 = function (x) {
    if (x <= 0) return Infinity;
    if (x < 1) {
      return -0.57721566 - Math.log(x) + 0.99999193 * x - 0.24991055 * x * x + 0.05519968 * x ** 3 - 0.00976004 * x ** 4 + 0.00107857 * x ** 5;
    }
    const n = x * x + 2.334733 * x + 0.250621, d = x * x + 3.330657 * x + 1.681534;
    return (n / d) * Math.exp(-x) / x;
  };
  /* real roots of a cubic x^3 + a x^2 + b x + c */
  SVL.cubicRoots = function (a, b, c) {
    const q = (a * a - 3 * b) / 9, r = (2 * a ** 3 - 9 * a * b + 27 * c) / 54;
    if (r * r < q ** 3) {
      const t = Math.acos(SVL.clamp(r / Math.sqrt(q ** 3), -1, 1));
      const s = -2 * Math.sqrt(q);
      return [s * Math.cos(t / 3) - a / 3, s * Math.cos((t + 2 * Math.PI) / 3) - a / 3, s * Math.cos((t - 2 * Math.PI) / 3) - a / 3];
    }
    const A = -Math.sign(r) * Math.cbrt(Math.abs(r) + Math.sqrt(r * r - q ** 3));
    const B = A === 0 ? 0 : q / A;
    return [A + B - a / 3];
  };

  /* ---------------- Peng–Robinson EOS (pure component) ---------------- */
  SVL.components = {
    CO2: { Tc: 304.13, Pc: 7.3773e6, w: 0.2239, M: 0.04401, name: "CO₂" },
    CH4: { Tc: 190.56, Pc: 4.599e6, w: 0.0115, M: 0.016043, name: "CH₄" },
    H2:  { Tc: 33.19,  Pc: 1.313e6, w: -0.219, M: 0.002016, name: "H₂" },
    N2:  { Tc: 126.19, Pc: 3.3958e6, w: 0.0372, M: 0.028014, name: "N₂" }
  };
  /** returns {Z, rho [kg/m3], phase} at T [K], P [Pa] */
  SVL.PR = function (comp, T, P) {
    const c = typeof comp === "string" ? SVL.components[comp] : comp;
    const R = 8.314462618;
    const k = 0.37464 + 1.54226 * c.w - 0.26992 * c.w * c.w;
    const alpha = (1 + k * (1 - Math.sqrt(T / c.Tc))) ** 2;
    const a = 0.45724 * R * R * c.Tc * c.Tc / c.Pc * alpha;
    const b = 0.0778 * R * c.Tc / c.Pc;
    const A = a * P / (R * T) ** 2, B = b * P / (R * T);
    const roots = SVL.cubicRoots(-(1 - B), A - 3 * B * B - 2 * B, -(A * B - B * B - B ** 3)).filter(z => z > B);
    const lnphi = z => z - 1 - Math.log(z - B) - A / (2 * Math.SQRT2 * B) * Math.log((z + (1 + Math.SQRT2) * B) / (z + (1 - Math.SQRT2) * B));
    let Z = roots[0];
    if (roots.length > 1) { const zs = [Math.min(...roots), Math.max(...roots)]; Z = lnphi(zs[0]) < lnphi(zs[1]) ? zs[0] : zs[1]; }
    const rho = P * c.M / (Z * R * T);
    let phase = "gas";
    if (T > c.Tc && P > c.Pc) phase = "supercritical"; else if (T < c.Tc && Z < 0.3) phase = "liquid"; else if (T > c.Tc) phase = "gas (T>Tc)";
    return { Z, rho, phase };
  };

  /* ---------------- DOM helpers ---------------- */
  SVL.$ = (s, el) => (el || document).querySelector(s);
  SVL.el = function (tag, attrs, html) {
    const e = document.createElement(tag);
    if (attrs) for (const k in attrs) { if (k === "class") e.className = attrs[k]; else if (k === "style") e.style.cssText = attrs[k]; else e.setAttribute(k, attrs[k]); }
    if (html !== undefined) e.innerHTML = html;
    return e;
  };

  /* full-screen live dashboard: hides inputs/header/notes and lays the animation + every plot on one screen */
  SVL.present = function (on) {
    document.body.classList.toggle("present", on);
    document.querySelectorAll(".fsbtn").forEach(x => x.textContent = on ? "✕ Exit full screen" : "⤢ Full screen");
    try { if (on && document.documentElement.requestFullscreen && !document.fullscreenElement) document.documentElement.requestFullscreen().catch(() => {}); if (!on && document.fullscreenElement) document.exitFullscreen().catch(() => {}); } catch (e) {}
    if (on) { fitPresent(); setTimeout(fitPresent, 120); setTimeout(fitPresent, 450); }
    else { clearPresent(); }
    setTimeout(() => window.dispatchEvent(new Event("resize")), 60);
  };
  /* size the stage and every plot so the whole dashboard fits the screen with no scrolling */
  const PH = (el, px) => { if (el.__p0 === undefined) el.__p0 = el.style.height; el.style.setProperty("height", Math.floor(px) + "px", "important"); };
  const presentMoved = [];
  function clearPresent() { presentMoved.reverse().forEach(m => { m.next && m.next.parentNode === m.home ? m.home.insertBefore(m.card, m.next) : m.home.appendChild(m.card); }); presentMoved.length = 0; const mn = document.querySelector("main.svl-main"); if (mn) { mn.style.zoom = ""; mn.style.height = ""; mn.querySelectorAll(":scope > .stack").forEach(c => { if (c.__pz) { c.style.zoom = ""; c.__pz = 0; } [...c.children].forEach(x => { if (x.__pg) { x.style.flexGrow = ""; x.__pg = 0; } }); }); } document.querySelectorAll(".svl-main .chart, .svl-main .stage").forEach(el => { if (el.__ph) { el.style.removeProperty("height"); if (el.__p0) el.style.height = el.__p0; el.__p0 = undefined; el.__ph = 0; } }); if (SVL.balance) setTimeout(SVL.balance, 120); }
  const contentH = col => { const k = [...col.children].filter(c => c.offsetParent !== null); if (!k.length) return 0; const l = k[k.length - 1]; return l.offsetTop + l.offsetHeight - k[0].offsetTop; };
  function fitPresent() {
    if (!document.body.classList.contains("present")) return;
    const main = document.querySelector("main.svl-main"); if (!main) return;
    main.style.zoom = ""; main.style.height = "";
    main.querySelectorAll(":scope > .stack").forEach(c => { c.style.zoom = ""; [...c.children].forEach(x => { if (x.__pg) x.style.flexGrow = ""; }); });
    fitCols(main);
    // keep the animation big: result cards below it move beside the plots when that leaves the animation more room
    const stCol = main.querySelector(":scope > .stack .stage") && main.querySelector(":scope > .stack .stage").closest(".stack");
    const other = stCol && [...main.querySelectorAll(":scope > .stack")].find(c => c !== stCol);
    for (let k = 0; stCol && other && k < 3; k++) {
      const stg = stCol.querySelector(".stage"); if (stg.offsetHeight > stCol.clientHeight * 0.55) break;
      const cards = [...stCol.children].filter(c => c.classList.contains("card") && !c.querySelector(".stage") && c.offsetParent !== null); if (!cards.length) break;
      const c = cards[cards.length - 1], before = stg.offsetHeight;
      presentMoved.push({ card: c, home: stCol, next: c.nextElementSibling }); other.appendChild(c); fitCols(main);
      const minChart = Math.min(...[...other.querySelectorAll(".chart")].filter(x => x.offsetParent !== null).map(x => x.offsetHeight), 999);
      if (stg.offsetHeight < before + 40 || minChart < 120 || contentH(other) > other.clientHeight * 1.25) { const m = presentMoved.pop(); m.next && m.next.parentNode === m.home ? m.home.insertBefore(m.card, m.next) : m.home.appendChild(m.card); fitCols(main); break; }
    }
    // short screens: scale the whole dashboard down just enough that nothing is cut off
    const r = Math.max(...[...main.querySelectorAll(":scope > .stack")].map(c => contentH(c) / Math.max(1, c.clientHeight)));
    if (r > 1.005) { const z = Math.max(0.62, 1 / r - 0.01); main.style.zoom = z; main.style.height = ((window.innerHeight - 20) / z) + "px"; fitCols(main); }
    // a column of numbers and tables with room to spare is enlarged to fill its height (easier to read on a big screen)
    else main.querySelectorAll(":scope > .stack").forEach(col => {
      if (col.querySelector(".stage") || [...col.querySelectorAll(".chart")].some(c => c.offsetParent !== null)) return;
      const ch = contentH(col), H = col.clientHeight; if (ch < H - 40) { const z = Math.min(1.35, (H - 4) / ch); col.style.zoom = z; col.__pz = 1; }
      const k = [...col.children].filter(c => c.offsetParent !== null); const last = k[k.length - 1];
      if (last && contentH(col) < col.clientHeight - 30) { last.style.flexGrow = "1"; last.__pg = 1; }
    });
  }
  function fitCols(main) {
    main.querySelectorAll(":scope > .stack").forEach(col => {
      const vis = el => el.offsetParent !== null;
      const st = [...col.querySelectorAll(".stage")].filter(vis)[0];
      const twin = st && st.parentElement.classList.contains("two") ? [...st.parentElement.querySelectorAll(".chart")] : [];
      const charts = [...col.querySelectorAll(".chart")].filter(c => vis(c) && !twin.includes(c) && !c.closest(".stage"));
      const probeC = 100, probeS = 220;
      charts.forEach(c => { PH(c, probeC); c.__ph = 1; }); if (st) { PH(st, probeS); st.__ph = 1; }
      twin.forEach(c => { PH(c, probeS); c.__ph = 1; });
      const fixed = contentH(col) - probeC * charts.length - (st ? probeS : 0);
      const avail = col.clientHeight - fixed - 2, n = charts.length;
      let sh = 0, ch = 0;
      if (st) {
        if (!n) sh = avail;
        else { ch = SVL.clamp(avail * 0.42 / n, 150, 240); sh = avail - n * ch; if (sh < 280) { sh = Math.max(250, avail * 0.5); ch = Math.max(140, (avail - sh) / n); } }
        PH(st, Math.max(240, sh)); twin.forEach(c => PH(c, Math.max(240, sh)));
      } else if (n) ch = SVL.clamp(avail / n, 105, 460);
      charts.forEach(c => PH(c, ch));
    });
  }
  SVL.fitPresent = fitPresent;
  window.addEventListener("resize", () => { if (document.body.classList.contains("present")) { clearTimeout(fitPresent.t); fitPresent.t = setTimeout(fitPresent, 80); } });
  document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement && document.body.classList.contains("present")) SVL.present(false); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && document.body.classList.contains("present")) SVL.present(false); });
  /* small notice, deduplicated */
  const _toasts = {};
  SVL.toast = function (msg, ms) {
    const now = Date.now(); if (_toasts[msg] && now - _toasts[msg] < 8000) return; _toasts[msg] = now;
    let box = document.getElementById("svl-toasts"); if (!box) { box = SVL.el("div", { id: "svl-toasts", role: "status", "aria-live": "polite" }); document.body.appendChild(box); }
    const t = SVL.el("div", { class: "svl-toast" }, "ⓘ " + msg); box.appendChild(t); setTimeout(() => { t.style.opacity = "0"; setTimeout(() => t.remove(), 400); }, ms || 4200);
  };
  SVL.DEV = { name: "Matin Shahin", roles: ["Founder, Chairman & CTO", "Principal Applied AI Research Scientist", "AI Entrepreneur", "Co-founder & Research Director · Geoenergy Engineering Research Lab"] };
  /** Inject branded header/footer, move the inputs card into a left control panel. opts: {title, sub, domain, root} */
  SVL.chrome = function (opts) {
    const root = opts.root || "..";
    const A = global.SVL_ASSETS || {};
    const logo = A.logo || (root + "/assets/logo-dark.png"), logoL = A.logoLight || (root + "/assets/logo-light.png"), mark = A.mark || (root + "/assets/logo-mark.png"), hub = A.hub || (root + "/index.html"), photo = A.photo || (root + "/assets/matin-shahin.jpg");
    document.title = opts.title + " · Subsurface Visual Lab";
    document.head.appendChild(SVL.el("link", { rel: "icon", href: mark }));
    const h = SVL.el("header", { class: "svl-header" },
      `<a class="svl-brand" href="${hub}" title="Subsurface Visual Lab"><img class="lg-dark" src="${logo}" alt="Subsurface Visual Lab logo"><img class="lg-light" src="${logoL}" alt="Subsurface Visual Lab logo"></a>
       <div class="svl-titles"><h1>${opts.title}</h1><div class="sub">${opts.sub || ""}</div></div>
       ${opts.domain ? `<span class="svl-domain">${opts.domain}</span>` : ""}
       <a class="svl-dev" href="${hub}#founder" title="${SVL.DEV.name}: ${SVL.DEV.roles.join(" · ")}"><img src="${photo}" alt="${SVL.DEV.name}"><span><b>${SVL.DEV.name}</b><small>Founder · Chairman · CTO</small></span></a>
       ${A.noHub ? "" : `<a class="svl-nav" href="${hub}">All tools</a>`}`);
    document.body.prepend(h);
    if (A.noHub) h.querySelectorAll("a.svl-brand, a.svl-dev").forEach(a => a.removeAttribute("href"));
    if (A.embedded) h.querySelectorAll("a.svl-brand, a.svl-nav, a.svl-dev").forEach(a => a.addEventListener("click", e => { e.preventDefault(); try { parent.postMessage({ svl: a.classList.contains("svl-dev") ? "founder" : "home" }, "*"); } catch (err) {} }));
    // layout: inputs first (left control panel), then visuals and results
    const main = document.querySelector("main.svl-main");
    const inp = document.querySelector("#ctl, #prms"); const card = inp && inp.closest(".card");
    if (main && card) {
      const shell = SVL.el("div", { class: "svl-shell" }); main.parentNode.insertBefore(shell, main);
      const side = SVL.el("aside", { class: "svl-side", "aria-label": "Inputs" }); shell.appendChild(side); shell.appendChild(main);
      side.appendChild(card); card.classList.add("inputs-card");
      const hd = card.querySelector(".hd");
      if (hd) {
        const tools = SVL.el("div", { class: "hd-tools" });
        const rst = SVL.el("button", { class: "btn small", type: "button", title: "Restore all default inputs" }, "↺ Reset");
        rst.onclick = () => { if (A.embedded) { try { parent.postMessage({ svl: "reload" }, "*"); } catch (e) {} } else location.reload(); };
        const tg = SVL.el("button", { class: "btn small only-mobile", type: "button", "aria-expanded": "true" }, "Hide");
        tg.onclick = () => { const c = card.classList.toggle("collapsed"); tg.textContent = c ? "Show" : "Hide"; tg.setAttribute("aria-expanded", String(!c)); };
        tools.appendChild(rst); tools.appendChild(tg);
        const extra = hd.querySelector(":scope > div, :scope > span");
        if (extra) { const bd = card.querySelector(".bd"); const row = SVL.el("div", { class: "ctl hd-extra" }); row.appendChild(extra); if (bd) bd.prepend(row); }
        hd.appendChild(tools);
        const t2 = hd.querySelector("h2"); if (t2 && /^inputs$/i.test(t2.textContent.trim())) t2.textContent = "Inputs";
      }
    }
    // accordion fieldsets (click legend, or anywhere on a closed group)
    document.addEventListener("click", e => { if (!e.target.closest) return; const lg = e.target.closest("legend.grp"); const fc = !lg && e.target.closest("fieldset.closed"); const fs = lg ? lg.parentElement : fc; if (fs) { fs.classList.toggle("closed"); setTimeout(fitSide, 30); } });
    // control panel: fit to screen at load by folding lower groups; sticky only when it fits, otherwise scrolls with the page
    const fitSide = (auto) => {
      const side = document.querySelector(".svl-side"); if (!side) return;
      const wide = window.innerWidth > 900, avail = window.innerHeight - 92;
      side.querySelectorAll("fieldset").forEach(f => { const lg = f.querySelector("legend.grp"); if (lg && !lg.querySelector(".cnt")) { const n = f.querySelectorAll(".ctl").length; lg.insertAdjacentHTML("beforeend", `<span class="cnt">· ${n} input${n === 1 ? "" : "s"}</span>`); } });
      if (auto && wide) { const fsets = [...side.querySelectorAll("fieldset")]; for (let i = fsets.length - 1; i >= 1 && side.getBoundingClientRect().height > avail; i--) fsets[i].classList.add("closed"); }
      side.classList.toggle("static", !wide || side.getBoundingClientRect().height > avail);
    };
    SVL.fitSide = fitSide;
    window.addEventListener("load", () => setTimeout(() => fitSide(true), 250)); setTimeout(() => fitSide(true), 700);
    window.addEventListener("resize", () => fitSide(false));
    // full-screen buttons on every stage
    setTimeout(() => document.querySelectorAll(".stage").forEach(st => {
      const c = st.closest(".card"); if (!c) return;
      c.classList.add("has-stage");
      // put the play controls (and a time scrubber right before them) ABOVE the visual, so button and picture are seen together
      const tr = c.querySelector(".transport");
      if (tr && (st.compareDocumentPosition(tr) & Node.DOCUMENT_POSITION_FOLLOWING)) {
        const bar = SVL.el("div", { class: "tbar" });
        const prev = tr.previousElementSibling;
        if (prev && prev.classList.contains("ctl")) bar.appendChild(prev);
        bar.appendChild(tr); tr.classList.remove("sticky");
        let anchor = st; while (anchor.parentElement && anchor.parentElement !== c) anchor = anchor.parentElement;
        c.insertBefore(bar, anchor);
        // drop now-empty wrappers left behind
        c.querySelectorAll(".bd").forEach(b => { if (!b.children.length && !b.textContent.trim()) b.remove(); });
      }
      // visible running state on Play
      const bp = c.querySelector("#bPlay"), pz = c.querySelector("#bPause");
      if (bp && pz) { bp.addEventListener("click", () => { bp.classList.add("running"); pz.classList.remove("is-paused"); }); pz.addEventListener("click", () => { bp.classList.remove("running"); }); }
      // pressing any control brings the whole visual into view
      c.querySelectorAll(".transport button").forEach(b => b.addEventListener("click", () => {
        const r = c.getBoundingClientRect(), vh = window.innerHeight;
        if (r.top < 60 || r.top + Math.min(r.height, vh - 70) > vh) c.scrollIntoView({ behavior: "smooth", block: "start" });
      }));
      const b = SVL.el("button", { class: "btn small fsbtn", type: "button", title: "Full-screen live dashboard: animation and all its plots together (Esc to exit)" }, "⤢ Full screen");
      b.onclick = () => SVL.present(!document.body.classList.contains("present"));
      st.appendChild(b);
    }), 0);
    // balance the two result columns so no empty holes appear beside shorter content
    // columns are measured by their content (the grid stretches the column boxes themselves)
    const bottomOf = col => { let b = col.getBoundingClientRect().top; [...col.children].forEach(c => { if (c.offsetParent !== null) b = Math.max(b, c.getBoundingClientRect().bottom); }); return b; };
    const balance = () => {
      const main = document.querySelector("main.svl-main"); if (!main || document.body.classList.contains("present")) return;
      const stack = main.querySelector(":scope > section.stack"), aside = main.querySelector(":scope > aside.stack");
      const meth = main.querySelector(":scope > .card.full-method, :scope > section.card, :scope > .stack > .card.moved-method");
      const st = stack && stack.querySelector(".stage");
      const twins = st && st.parentElement.classList.contains("two") ? [...st.parentElement.querySelectorAll(".chart")] : [];
      const setH = (c, h) => { if (c.__h0 === undefined) c.__h0 = c.style.height; c.style.height = h + "px"; c.classList.add("bal"); };
      const setStage = h => { st.style.maxHeight = "none"; st.style.height = h + "px"; twins.forEach(c => setH(c, h)); };
      const reset = () => {
        if (st) { st.style.height = ""; st.style.maxHeight = ""; }
        main.querySelectorAll(".chart.bal, .grow.bal").forEach(c => { c.style.height = c.__h0 || ""; c.classList.remove("bal"); });
        if (meth && meth.classList.contains("moved-method")) { main.appendChild(meth); meth.classList.remove("moved-method"); meth.style.gridColumn = "1/-1"; }
        (balance.moved || []).reverse().forEach(m => { if (m.next && m.next.parentNode === m.home) m.home.insertBefore(m.card, m.next); else m.home.appendChild(m.card); }); balance.moved = [];
      };
      const move = (card, from, to) => { balance.moved.push({ card, home: from, next: card.nextElementSibling }); to.appendChild(card); };
      const diff = () => bottomOf(aside) - bottomOf(stack);
      // steps after an optional card move; returns the remaining difference in column height
      const finish = () => {
        let gap = diff();
        // 1) a taller animation (up to nearly one screen)
        if (gap > 24 && st) { const cur = st.getBoundingClientRect().height, cap = Math.max(cur, window.innerHeight - 70); const grow = Math.min(gap, cap - cur); if (grow > 10) setStage(cur + grow); gap = diff(); }
        // 2) the method notes go under the shorter column
        if (meth && meth.querySelector("details.theory")) {
          const mh = meth.getBoundingClientRect().height;
          if (Math.abs(gap) > mh * 0.5) { meth.style.gridColumn = "auto"; meth.classList.add("moved-method"); (gap > 0 ? stack : aside).appendChild(meth); gap = diff(); }
        }
        // 3) plots absorb what is left: shorter plots in the taller column, taller plots in the shorter one
        const fitCharts = (col, delta) => {
          const cs = [...col.querySelectorAll(".chart, .grow")].filter(c => c.offsetParent !== null && !c.closest(".stage") && !c.closest(".two")); if (!cs.length) return;
          const per = delta / cs.length;
          cs.forEach(c => { const h = c.getBoundingClientRect().height, nh = SVL.clamp(h + per, 190, 420); if (Math.abs(nh - h) > 2) setH(c, nh); });
        };
        if (gap > 24) { fitCharts(aside, -gap); gap = diff(); }
        if (gap > 24) { fitCharts(stack, gap); gap = diff(); }
        if (gap < -24) { fitCharts(aside, -gap); gap = diff(); }
        if (gap < -24) { fitCharts(stack, gap); gap = diff(); }
        // 4) a tall animation gives back a little height if its column is still the longer one
        if (gap < -24 && st) { const cur = st.getBoundingClientRect().height, cut = Math.min(-gap, cur - 380); if (cut > 10) { setStage(cur - cut); gap = diff(); } }
        return gap;
      };
      reset();
      if (!stack || !aside || main.classList.contains("wide") || getComputedStyle(main).gridTemplateColumns.split(" ").length < 2) return;
      // try the layout as authored, then with one result card switched to the other column; keep the most even
      let bestG = Math.abs(finish()), bestCard = null;
      if (bestG > 60) {
        reset(); const g0 = diff();
        const from = g0 < 0 ? stack : aside, to = g0 < 0 ? aside : stack;
        const cands = [...from.children].filter(c => c.classList.contains("card") && !c.querySelector(".stage") && c !== meth && c.offsetParent !== null);
        const others = [...to.children].filter(c => c.classList.contains("card") && !c.querySelector(".stage") && c !== meth && c.offsetParent !== null);
        let bestSwap = null;
        cands.forEach(c => {
          reset(); move(c, from, to); let g = Math.abs(finish()); if (g < bestG - 40) { bestG = g; bestCard = c; bestSwap = null; }
          others.forEach(d => { reset(); move(c, from, to); move(d, to, from); g = Math.abs(finish()); if (g < bestG - 40) { bestG = g; bestCard = c; bestSwap = d; } });
        });
        reset(); if (bestCard) { move(bestCard, from, to); if (bestSwap) move(bestSwap, to, from); } finish();
      }
    };
    SVL.balance = balance;
    let bt = null; const sched = () => { clearTimeout(bt); bt = setTimeout(balance, 180); };
    window.addEventListener("resize", sched); window.addEventListener("load", () => setTimeout(balance, 400)); setTimeout(balance, 900);
    // re-balance whenever a result card changes size (new warnings, tables, modes…)
    if (window.ResizeObserver) { const ro = new ResizeObserver(() => { if (!document.body.classList.contains("present")) sched(); }); setTimeout(() => document.querySelectorAll("main.svl-main > .stack > .card, main.svl-main > .card").forEach(c => ro.observe(c)), 1000); }
    document.addEventListener("click", e => { if (e.target.closest && e.target.closest("details.theory > summary, .seg button, legend.grp")) setTimeout(balance, 60); });
    const f = SVL.el("footer", { class: "svl-footer" },
      `<div class="dev-card"><img src="${photo}" alt="${SVL.DEV.name}"><div><b>Developed by ${SVL.DEV.name}</b>${SVL.DEV.roles.map(r => `<span>${r}</span>`).join("")}</div></div>
       <span class="sp"></span>
       <div class="foot-right"><img class="lg-dark" src="${logo}" alt="Subsurface Visual Lab logo"><img class="lg-light" src="${logoL}" alt="Subsurface Visual Lab logo"><div><b>Subsurface Visual Lab</b> v${SVL.version}<br>Open source (MIT). Screening-level, educational models: not a substitute for a calibrated simulator or engineering sign-off.<br><span class="mono grad-text" style="font-weight:600">© ${new Date().getFullYear()} Matin Shahin</span></div></div>`);
    document.body.appendChild(f);
  };

  /** Slider. returns {get, set, input}. opts:{label,min,max,step,value,unit,fmt,onInput} */
  SVL.slider = function (parent, o) {
    const wrap = SVL.el("div", { class: "ctl" });
    const id = "s" + Math.random().toString(36).slice(2, 8);
    const show = v => (o.fmt ? o.fmt(v) : SVL.fmt(v, o.dec)) + (o.unit ? " " + o.unit : "");
    wrap.innerHTML = `<label for="${id}"><span>${o.label}</span><b></b></label><input id="${id}" type="range" min="${o.min}" max="${o.max}" step="${o.step}" value="${o.value}">`;
    const inp = wrap.querySelector("input"), b = wrap.querySelector("b");
    const upd = () => { b.textContent = show(+inp.value); inp.style.setProperty("--v", (100*(inp.value-o.min)/(o.max-o.min)) + "%"); };
    inp.addEventListener("input", () => { upd(); o.onInput && o.onInput(+inp.value); });
    b.title = "Click to type an exact value"; b.tabIndex = 0;
    const edit = () => {
      if (b.querySelector("input")) return;
      const e = SVL.el("input", { class: "numedit", type: "text", inputmode: "decimal", value: String(+inp.value), "aria-label": o.label });
      b.textContent = ""; b.appendChild(e); e.focus(); e.select();
      const done = ok => { if (ok) { let v = parseFloat(String(e.value).replace(",", ".")); if (isFinite(v)) { v = Math.min(+o.max, Math.max(+o.min, v)); inp.value = v; inp.dispatchEvent(new Event("input", { bubbles: true })); } } upd(); };
      e.addEventListener("keydown", ev => { if (ev.key === "Enter") done(true); if (ev.key === "Escape") done(false); });
      e.addEventListener("blur", () => done(true));
    };
    b.addEventListener("click", edit); b.addEventListener("keydown", ev => { if (ev.key === "Enter") edit(); });
    upd(); parent.appendChild(wrap);
    return { get: () => +inp.value, set: v => { inp.value = v; upd(); }, input: inp };
  };
  /** Segmented control */
  SVL.seg = function (parent, o) {
    const s = SVL.el("div", { class: "seg", role: "group" });
    let val = o.value;
    o.options.forEach(op => {
      const v = typeof op === "string" ? op : op.value, l = typeof op === "string" ? op : op.label;
      const b = SVL.el("button", { type: "button", "data-v": v }, l);
      if (v === val) b.classList.add("on");
      b.onclick = () => { val = v; s.querySelectorAll("button").forEach(x => x.classList.toggle("on", x === b)); o.onChange && o.onChange(v); };
      s.appendChild(b);
    });
    parent.appendChild(s);
    return { get: () => val, el: s };
  };
  /** KPI grid: items [{k, v, u, cls}] */
  SVL.kpis = function (parent, items) {
    parent.classList.add("kpis");
    parent.innerHTML = items.map(i => `<div class="kpi ${i.cls || ""}"><div class="k">${i.k}</div><div class="v">${i.v}<span class="u">${i.u || ""}</span></div></div>`).join("");
  };

  /** Hi-DPI canvas that redraws on resize. returns {ctx, w, h, redraw} */
  SVL.canvas = function (canvas, draw) {
    const st = { ctx: canvas.getContext("2d"), w: 0, h: 0 };
    const fit = () => {
      const r = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
      st.w = Math.max(10, r.width); st.h = Math.max(10, r.height);
      canvas.width = Math.round(st.w * dpr); canvas.height = Math.round(st.h * dpr);
      st.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw && draw(st);
    };
    st.redraw = () => draw && draw(st);
    SVL._redraws.push(st.redraw);
    new ResizeObserver(fit).observe(canvas);
    fit();
    return st;
  };

  /** rAF loop with play / pause */
  SVL.loop = function (step) {
    let on = false, last = 0;
    const f = t => { if (!on) return; const dt = Math.min(0.05, (t - last) / 1000 || 0.016); last = t; step(dt); requestAnimationFrame(f); };
    return { play() { if (!on) { on = true; last = performance.now(); requestAnimationFrame(f); } }, pause() { on = false; }, get running() { return on; } };
  };

  /* ---------------- Charts ---------------- */
  function niceTicks(min, max, n) {
    if (!(max > min)) { max = min + 1; }
    const span = max - min, step0 = span / Math.max(1, n), mag = Math.pow(10, Math.floor(Math.log10(step0)));
    const err = step0 / mag, step = (err >= 7.5 ? 10 : err >= 3.5 ? 5 : err >= 1.5 ? 2 : 1) * mag;
    const out = []; for (let v = Math.ceil(min / step - 1e-9) * step; v <= max + step * 1e-6; v += step) out.push(+v.toFixed(12));
    return out;
  }
  SVL.niceTicks = niceTicks;
  const COLORS = ["#13a6c4", "#cf800a", "#25a476", "#9575e8", "#e0559a"];
  const TH = { grid: "rgba(140,170,255,.09)", axis: "rgba(169,181,214,.45)", tick: "#7d8ab0", text: "#a9b5d6", ink: "#dfe7ff", ring: "#0b1226", cross: "rgba(200,215,255,.45)" };
  SVL.TH = TH;
  SVL.COLORS = COLORS;

  /**
   * Line / band / bar chart with crosshair tooltip and CSV export.
   * opts: {xLabel,yLabel,xMin,xMax,yMin,yMax,yInvert,hoverAxis:'x'|'y',
   *        series:[{name,color,data:[[x,y]],dash,width,type:'line'|'bars'|'area',barW, label:true}],
   *        vlines:[{x,label,color,dash}], hlines:[{y,label,color,dash}], bands:[{x0,x1,y0,y1,color,label}],
   *        points:[{x,y,label,color,r}], xFmt, yFmt, legend:true}
   */
  SVL.Chart = function (container, opts) {
    container.classList.add("chart");
    const cv = SVL.el("canvas"); container.appendChild(cv);
    const tip = SVL.el("div", { class: "tip" }); container.appendChild(tip);
    const csvBtn = SVL.el("button", { class: "btn small csv", title: "Download the plotted data as CSV" }, "CSV"); container.appendChild(csvBtn);
    let o = Object.assign({ series: [], legend: true, hoverAxis: "x" }, opts);
    let hover = null, geo = null;
    const self = {};
    const st = SVL.canvas(cv, draw);
    function extent() {
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
      o.series.forEach(s => s.data.forEach(p => { if (isFinite(p[0]) && isFinite(p[1])) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); } }));
      if (!isFinite(x0)) { x0 = 0; x1 = 1; y0 = 0; y1 = 1; }
      if (o.xMin !== undefined) x0 = o.xMin; if (o.xMax !== undefined) x1 = o.xMax;
      if (o.yMin !== undefined) y0 = o.yMin; if (o.yMax !== undefined) y1 = o.yMax;
      if (o.yMax === undefined && o.yMin === undefined && y1 > y0) { const pad = (y1 - y0) * 0.06; y1 += pad; if (y0 > 0 && y0 - pad < 0) y0 = 0; else y0 -= pad; }
      if (y1 === y0) y1 = y0 + 1; if (x1 === x0) x1 = x0 + 1;
      return { x0, x1, y0, y1 };
    }
    function draw(s) {
      const ctx = s.ctx, W = s.w, H = s.h;
      ctx.clearRect(0, 0, W, H);
      const legendH = o.legend && o.series.filter(q => q.name).length > 1 ? 18 : 0;
      const L = 56, R = 14, T = 14 + legendH, B = 40;
      const e = extent();
      const X = x => L + (x - e.x0) / (e.x1 - e.x0) * (W - L - R);
      const Y = y => o.yInvert ? T + (y - e.y0) / (e.y1 - e.y0) * (H - T - B) : H - B - (y - e.y0) / (e.y1 - e.y0) * (H - T - B);
      geo = { X, Y, e, L, R, T, B, W, H };
      const xt0 = niceTicks(e.x0, e.x1, Math.max(3, Math.floor((W - L) / 80))), yt0 = niceTicks(Math.min(e.y0, e.y1), Math.max(e.y0, e.y1), Math.max(3, Math.floor((H - T - B) / 40)));
      const decOf = t => { const st = t.length > 1 ? Math.abs(t[1] - t[0]) : 1; return st >= 1 ? 0 : Math.min(4, Math.ceil(-Math.log10(st) - 1e-9)); };
      const xd = decOf(xt0), yd = decOf(yt0);
      const xf = o.xFmt || (v => SVL.fmt(v, xd)), yf = o.yFmt || (v => SVL.fmt(v, yd));
      ctx.font = "11px system-ui, sans-serif"; ctx.lineWidth = 1;
      // bands
      (o.bands || []).forEach(b => {
        ctx.fillStyle = b.color || "rgba(0,0,0,.06)";
        const xa = X(b.x0 ?? e.x0), xb = X(b.x1 ?? e.x1), ya = Y(b.y0 ?? e.y0), yb = Y(b.y1 ?? e.y1);
        ctx.fillRect(Math.min(xa, xb), Math.min(ya, yb), Math.abs(xb - xa), Math.abs(yb - ya));
        if (b.label) { ctx.fillStyle = TH.text; SVL.fillRich(ctx, b.label, Math.min(xa, xb) + 4, Math.min(ya, yb) + 12); }
      });
      // grid + ticks
      ctx.strokeStyle = TH.grid; ctx.fillStyle = TH.tick;
      const xt = niceTicks(e.x0, e.x1, Math.max(3, Math.floor((W - L) / 80)));
      const yt = niceTicks(Math.min(e.y0, e.y1), Math.max(e.y0, e.y1), Math.max(3, Math.floor((H - T - B) / 40)));
      ctx.textAlign = "center"; ctx.textBaseline = "top";
      xt.forEach(v => { if (v < e.x0 - 1e-9 || v > e.x1 + 1e-9) return; const x = X(v); ctx.beginPath(); ctx.moveTo(x, T); ctx.lineTo(x, H - B); ctx.stroke(); SVL.fillRich(ctx, xf(v), x, H - B + 5); });
      ctx.textAlign = "right"; ctx.textBaseline = "middle";
      yt.forEach(v => { const y = Y(v); if (y < T - 1 || y > H - B + 1) return; ctx.beginPath(); ctx.moveTo(L, y); ctx.lineTo(W - R, y); ctx.stroke(); SVL.fillRich(ctx, yf(v), L - 6, y); });
      ctx.strokeStyle = TH.axis; ctx.beginPath(); ctx.moveTo(L, T); ctx.lineTo(L, H - B); ctx.lineTo(W - R, H - B); ctx.stroke();
      ctx.fillStyle = TH.text; ctx.textAlign = "center"; ctx.textBaseline = "bottom";
      if (o.xLabel) SVL.fillRich(ctx, o.xLabel, L + (W - L - R) / 2, H - 4);
      if (o.yLabel) { ctx.save(); ctx.translate(12, T + (H - T - B) / 2); ctx.rotate(-Math.PI / 2); ctx.textBaseline = "middle"; SVL.fillRich(ctx, o.yLabel, 0, 0); ctx.restore(); }
      // clip plot
      ctx.save(); ctx.beginPath(); ctx.rect(L, T - 2, W - L - R, H - T - B + 4); ctx.clip();
      o.series.forEach((sr, i) => {
        const col = sr.color || COLORS[i % COLORS.length];
        if (sr.type === "bars") {
          ctx.fillStyle = col;
          sr.data.forEach(p => { const bw = Math.max(1, Math.abs(X(p[0] + (sr.barW || 1) / 2) - X(p[0] - (sr.barW || 1) / 2)) - 2); const x = X(p[0]) - bw / 2, y = Y(p[1]), y0 = Y(Math.max(e.y0, 0)); ctx.fillRect(x, Math.min(y, y0), bw, Math.abs(y0 - y)); });
          return;
        }
        if (sr.type === "area") {
          ctx.fillStyle = sr.fill || col + "33"; ctx.beginPath();
          sr.data.forEach((p, j) => j ? ctx.lineTo(X(p[0]), Y(p[1])) : ctx.moveTo(X(p[0]), Y(p[1])));
          const lastp = sr.data[sr.data.length - 1], first = sr.data[0];
          if (lastp) { ctx.lineTo(X(lastp[0]), Y(sr.base ?? Math.max(e.y0, 0))); ctx.lineTo(X(first[0]), Y(sr.base ?? Math.max(e.y0, 0))); ctx.fill(); }
        }
        ctx.strokeStyle = col; ctx.lineWidth = sr.width || 2; ctx.setLineDash(sr.dash || []); ctx.lineJoin = "round"; ctx.shadowColor = col; ctx.shadowBlur = (sr.width || 2) > 1 ? 8 : 0;
        ctx.beginPath(); let pen = false;
        sr.data.forEach(p => { if (!isFinite(p[1]) || !isFinite(p[0])) { pen = false; return; } const x = X(p[0]), y = Y(p[1]); pen ? ctx.lineTo(x, y) : ctx.moveTo(x, y); pen = true; });
        ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0;
      });
      (o.vlines || []).forEach(v => { ctx.strokeStyle = v.color || TH.text; ctx.setLineDash(v.dash || [4, 4]); ctx.lineWidth = 1.2; const x = X(v.x); ctx.beginPath(); ctx.moveTo(x, T); ctx.lineTo(x, H - B); ctx.stroke(); ctx.setLineDash([]); if (v.label) { ctx.fillStyle = TH.ink; ctx.textAlign = x > W - 90 ? "right" : "left"; ctx.textBaseline = "top"; SVL.fillRich(ctx, v.label, x + (x > W - 90 ? -4 : 4), T + 2); } });
      (o.hlines || []).forEach(v => { ctx.strokeStyle = v.color || TH.text; ctx.setLineDash(v.dash || [4, 4]); ctx.lineWidth = 1.2; const y = Y(v.y); ctx.beginPath(); ctx.moveTo(L, y); ctx.lineTo(W - R, y); ctx.stroke(); ctx.setLineDash([]); if (v.label) { ctx.fillStyle = TH.ink; ctx.textAlign = "right"; ctx.textBaseline = "bottom"; SVL.fillRich(ctx, v.label, W - R - 4, y - 2); } });
      (o.points || []).forEach(p => { const x = X(p.x), y = Y(p.y); ctx.fillStyle = p.color || "#ffffff"; ctx.strokeStyle = TH.ring; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, p.r || 5, 0, 7); ctx.fill(); ctx.stroke(); if (p.label) { ctx.fillStyle = TH.ink; ctx.font = "bold 11px system-ui"; ctx.textAlign = "left"; ctx.textBaseline = "bottom"; SVL.fillRich(ctx, p.label, x + 7, y - 4); ctx.font = "11px system-ui"; } });
      ctx.restore();
      // direct end-labels for named line series (<=4)
      const named = o.series.filter(q => q.name && q.type !== "bars");
      if (o.directLabels && named.length <= 4) {
        ctx.font = "11px system-ui"; ctx.textAlign = "right"; ctx.textBaseline = "bottom";
        named.forEach(sr => { const p = sr.data[sr.data.length - 1]; if (!p || sr.data.length < 2) return; const x = Math.min(X(p[0]), W - R) - 2, tw = SVL.measureRich(ctx, sr.name); if (x - tw < L + 4) return; ctx.fillStyle = TH.ink; SVL.fillRich(ctx, sr.name, x, Y(p[1]) - 3); });
      }
      // legend
      if (legendH) {
        let x = L; ctx.textAlign = "left"; ctx.textBaseline = "middle"; ctx.font = "12px system-ui";
        o.series.forEach((sr, i) => {
          if (!sr.name) return; const col = sr.color || COLORS[i % COLORS.length];
          ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = sr.width || 2; ctx.setLineDash(sr.dash || []);
          if (sr.type === "bars") ctx.fillRect(x, 5, 14, 10); else { ctx.beginPath(); ctx.moveTo(x, 10); ctx.lineTo(x + 16, 10); ctx.stroke(); }
          ctx.setLineDash([]); ctx.fillStyle = TH.text; SVL.fillRich(ctx, sr.name, x + 20, 10); x += 30 + SVL.measureRich(ctx, sr.name);
        });
      }
      // hover crosshair
      if (hover) {
        const hx = hover.x, hy = hover.y;
        if (hx >= L && hx <= W - R && hy >= T && hy <= H - B) {
          ctx.strokeStyle = TH.cross; ctx.lineWidth = 1; ctx.setLineDash([3, 3]); ctx.beginPath();
          if (o.hoverAxis === "y") { ctx.moveTo(L, hy); ctx.lineTo(W - R, hy); } else { ctx.moveTo(hx, T); ctx.lineTo(hx, H - B); }
          ctx.stroke(); ctx.setLineDash([]);
          const rows = [];
          const inv = o.hoverAxis === "y" ? (o.yInvert ? e.y0 + (hy - T) / (H - T - B) * (e.y1 - e.y0) : e.y0 + (H - B - hy) / (H - T - B) * (e.y1 - e.y0)) : e.x0 + (hx - L) / (W - L - R) * (e.x1 - e.x0);
          o.series.forEach((sr, i) => {
            if (!sr.data.length || sr.noHover) return; let best = null, bd = Infinity;
            const ax = o.hoverAxis === "y" ? 1 : 0;
            sr.data.forEach(p => { const d = Math.abs(p[ax] - inv); if (d < bd && isFinite(p[1])) { bd = d; best = p; } });
            if (best) { const col = sr.color || COLORS[i % COLORS.length]; ctx.fillStyle = col; ctx.strokeStyle = TH.ring; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(X(best[0]), Y(best[1]), 4.5, 0, 7); ctx.fill(); ctx.stroke(); rows.push({ n: sr.name || "value", p: best, col }); }
          });
          if (rows.length) {
            const head = o.hoverAxis === "y" ? `${o.yLabel || "y"}: ${yf(rows[0].p[1])}` : `${o.xLabel || "x"}: ${xf(rows[0].p[0])}`;
            tip.innerHTML = `<div style="color:#8e9bc2;margin-bottom:2px">${head}</div>` + rows.map(r => `<div><span style="display:inline-block;width:9px;height:9px;background:${r.col};margin-right:5px"></span>${r.n}: <b>${o.hoverAxis === "y" ? xf(r.p[0]) : yf(r.p[1])}</b></div>`).join("");
            tip.style.display = "block";
            const tw = tip.offsetWidth; tip.style.left = (hx + 14 + tw > W ? hx - tw - 14 : hx + 14) + "px"; tip.style.top = Math.max(4, Math.min(H - tip.offsetHeight - 4, hy - 20)) + "px";
          } else tip.style.display = "none";
        } else tip.style.display = "none";
      } else tip.style.display = "none";
    }
    const mv = ev => { const r = cv.getBoundingClientRect(); const pt = ev.touches ? ev.touches[0] : ev; hover = { x: pt.clientX - r.left, y: pt.clientY - r.top }; st.redraw(); };
    cv.addEventListener("mousemove", mv); cv.addEventListener("touchstart", mv, { passive: true }); cv.addEventListener("touchmove", mv, { passive: true });
    cv.addEventListener("mouseleave", () => { hover = null; st.redraw(); });
    csvBtn.onclick = () => {
      let out = "series," + (o.xLabel || "x") + "," + (o.yLabel || "y") + "\n";
      o.series.forEach((sr, i) => sr.data.forEach(p => { out += `"${sr.name || "series" + (i + 1)}",${p[0]},${p[1]}\n`; }));
      const a = SVL.el("a", { href: URL.createObjectURL(new Blob([out], { type: "text/csv" })), download: (o.file || "chart-data") + ".csv" }); document.body.appendChild(a); a.click(); a.remove();
    };
    self.set = function (patch) { Object.assign(o, patch); st.redraw(); return self; };
    self.opts = () => o;
    self.redraw = () => st.redraw();
    return self;
  };

  /* ---------------- drawing helpers ---------------- */
  SVL.hatch = function (ctx, x, y, w, h, color, gap, angle) {
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ctx.strokeStyle = color; ctx.lineWidth = 1;
    gap = gap || 8; const d = w + h;
    for (let i = -d; i < d; i += gap) { ctx.beginPath(); if (angle === 135) { ctx.moveTo(x + i, y + h); ctx.lineTo(x + i + h, y); } else { ctx.moveTo(x + i, y); ctx.lineTo(x + i + h, y + h); } ctx.stroke(); }
    ctx.restore();
  };
  /** deterministic speckle texture for rock layers */
  SVL.speckle = function (ctx, x, y, w, h, color, density, seed) {
    const r = SVL.rng(seed || 7); ctx.fillStyle = color; const n = Math.floor(w * h * (density || 0.004));
    for (let i = 0; i < n; i++) ctx.fillRect(x + r() * w, y + r() * h, 1.4, 1.4);
  };
  SVL.label = function (ctx, txt, x, y, o) {
    o = o || {}; ctx.font = (o.bold ? "bold " : "") + (o.size || 12) + "px " + (o.serif ? "\"JetBrains Mono\", ui-monospace, Consolas, monospace" : "Inter, \"Segoe UI\", system-ui, sans-serif");
    ctx.textAlign = o.align || "left"; ctx.textBaseline = o.base || "middle";
    let col = o.color || "#e8eeff";
    if (o.bg) { const pw = SVL.measureRich(ctx, txt) + 12, ph = (o.size || 12) + 9; let bx = x - (o.align === "center" ? pw / 2 : o.align === "right" ? pw - 6 : 6);
      ctx.fillStyle = o.bg; SVL.rrect(ctx, bx, y - ph / 2, pw, ph, 6); ctx.fill();
      if (o.border) { ctx.strokeStyle = o.borderColor || "rgba(160,190,255,.55)"; ctx.lineWidth = 1; SVL.rrect(ctx, bx, y - ph / 2, pw, ph, 6); ctx.stroke(); }
      if (!o.color) col = SVL.lum(o.bg) > 0.55 ? "#07101f" : "#e8eeff"; }
    ctx.fillStyle = col; SVL.fillRich(ctx, txt, x, y);
  };

  SVL.rrect = function (ctx, x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); };
  /** approximate relative luminance of a CSS colour string (#rgb, #rrggbb, rgb(), rgba()) */
  SVL.lum = function (c) {
    let r = 0, g = 0, b = 0;
    if (c[0] === "#") { if (c.length === 4) { r = parseInt(c[1] + c[1], 16); g = parseInt(c[2] + c[2], 16); b = parseInt(c[3] + c[3], 16); } else { r = parseInt(c.slice(1, 3), 16); g = parseInt(c.slice(3, 5), 16); b = parseInt(c.slice(5, 7), 16); } }
    else { const m = c.match(/[\d.]+/g) || [0, 0, 0]; r = +m[0]; g = +m[1]; b = +m[2]; }
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255;
  };
  /** soft glow helper for luminous fluids */
  SVL.glow = function (ctx, color, blur) { ctx.shadowColor = color; ctx.shadowBlur = blur || 12; };
  SVL.noGlow = function (ctx) { ctx.shadowBlur = 0; };
  /* Deep-Earth scene palette shared by all stage drawings */
  SVL.GEO = {
    sky: "#0a1a2e", ground: "#12324a",
    over: ["#141b30", "#171f37", "#1a233d", "#1d2743"], speck: "rgba(160,180,230,.10)",
    sand: "#4a3a22", sandSpeck: "rgba(255,210,140,.28)", shale: "#262c3d", shaleHatch: "rgba(150,165,210,.28)",
    basement: "#10141f", salt: "#2a3047", saltLine: "rgba(200,210,255,.08)",
    gas: "#e9f6ff", water: "#3b82f6", oil: "#8a5a2b", cond: "#f59e0b", foam: "#a78bfa", co2: "#22d3ee", h2: "#7dd3fc", brine: "#2563eb",
    steel: "#7b8db8", steelDark: "#3a4766", ink: "#e8eeff", ink2: "#a9b5d6", accent: "#19d3f5", violet: "#7c3aed"
  };
  /* ---------- subscripts: "x_f" or "x_{abc}" render as x with a subscript, never with an underscore ---------- */
  /* rich text: "x_f", "x_{abc}" → subscript; "σ^0.25", "x^(2/3)", "e^{-x}" → superscript */
  SVL.parseSub = function (s) {
    const out = []; let i = 0, buf = "";
    const flush = () => { if (buf) { out.push({ t: buf }); buf = ""; } };
    while (i < s.length) {
      const c = s[i];
      if ((c === "_" || c === "^") && i > 0 && i + 1 < s.length && !/\s/.test(s[i + 1])) {
        let j = i + 1, tok = "";
        if (s[j] === "{") { const k = s.indexOf("}", j); tok = s.slice(j + 1, k < 0 ? s.length : k); j = k < 0 ? s.length : k + 1; }
        else if (s[j] === "(" && c === "^") { let d = 0, k = j; for (; k < s.length; k++) { if (s[k] === "(") d++; else if (s[k] === ")") { d--; if (d === 0) break; } } tok = s.slice(j + 1, k); j = k + 1; }
        else if (c === "^") { const m = s.slice(j).match(/^[−\-]?[0-9.]+|^[A-Za-zα-ωΑ-Ω′]/); tok = m ? m[0] : ""; j += tok.length; }
        else { const m = s.slice(j).match(/^[^\s\/()=:·<>\[\]_^,;]+/); tok = m ? m[0] : ""; j += tok.length; }
        if (tok) { flush(); out.push({ t: tok, sub: c === "_", sup: c === "^" }); i = j; continue; }
      }
      buf += c; i++;
    }
    flush(); return out;
  };
  function subFont(font) { const m = font.match(/(\d+(?:\.\d+)?)px/); const px = m ? +m[1] : 12; return { px, f: m ? font.replace(m[0], (px * 0.74).toFixed(1) + "px") : font }; }
  SVL.measureRich = function (ctx, s) {
    s = String(s); if (s.indexOf("_") < 0 && s.indexOf("^") < 0) return ctx.measureText(s).width;
    const font = ctx.font, sf = subFont(font); let W = 0;
    SVL.parseSub(s).forEach(g => { ctx.font = (g.sub || g.sup) ? sf.f : font; W += ctx.measureText(g.t).width; }); ctx.font = font; return W;
  };
  SVL.fillRich = function (ctx, s, x, y) {
    s = String(s); if (s.indexOf("_") < 0 && s.indexOf("^") < 0) { ctx.fillText(s, x, y); return; }
    const font = ctx.font, sf = subFont(font), segs = SVL.parseSub(s); let W = 0;
    segs.forEach(g => { ctx.font = (g.sub || g.sup) ? sf.f : font; g.w = ctx.measureText(g.t).width; W += g.w; });
    const al = ctx.textAlign; let x0 = al === "center" ? x - W / 2 : (al === "right" || al === "end") ? x - W : x;
    ctx.textAlign = "left";
    segs.forEach(g => { ctx.font = (g.sub || g.sup) ? sf.f : font; ctx.fillText(g.t, x0, y + (g.sub ? sf.px * 0.28 : g.sup ? -sf.px * 0.36 : 0)); x0 += g.w; });
    ctx.font = font; ctx.textAlign = al;
  };
  /* DOM: turn every visible "a_b" into a<sub>b</sub> (also for text added later) */
  function subify(root) {
    if (!root) return;
    if (root.nodeType === 3) root = root.parentNode;
    if (!root || !root.ownerDocument && root !== document) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: n => (/[_^]/.test(n.nodeValue) && n.parentNode && !n.parentNode.closest("script,style,textarea")) ? 1 : 3 });
    const list = []; while (w.nextNode()) list.push(w.currentNode);
    list.forEach(n => { const segs = SVL.parseSub(n.nodeValue); if (!segs.some(g => g.sub || g.sup)) return; const frag = document.createDocumentFragment(); segs.forEach(g => { if (g.sub || g.sup) { const e = document.createElement(g.sup ? "sup" : "sub"); e.textContent = g.t; frag.appendChild(e); } else frag.appendChild(document.createTextNode(g.t)); }); if (n.parentNode) n.parentNode.replaceChild(frag, n); });
  }
  SVL.subify = subify;
  new MutationObserver(ms => ms.forEach(m => {
    if (m.type === "attributes") { if (SVL.light) remapEl(m.target); return; }
    if (m.type === "characterData") { if (/[_^]/.test(m.target.nodeValue)) subify(m.target.parentNode); }
    else m.addedNodes.forEach(n => { if (n.nodeType === 1 || (n.nodeType === 3 && /[_^]/.test(n.nodeValue))) subify(n.nodeType === 1 ? n : n.parentNode); if (SVL.light && n.nodeType === 1) remapTree(n); });
  })).observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ["style"] });
  document.addEventListener("DOMContentLoaded", () => { subify(document.body); document.querySelectorAll("details.theory[open]").forEach(d => d.open = false); });

  /* keep the gradient fill of every range input in sync (also when set from code) */
  function syncRanges() { document.querySelectorAll('input[type=range]').forEach(r => { const mn = +r.min || 0, mx = +r.max || 100; r.style.setProperty('--v', (100 * ((+r.value) - mn) / ((mx - mn) || 1)) + '%'); }); }
  document.addEventListener('input', e => { if (e.target && e.target.type === 'range') syncRanges(); });
  setInterval(syncRanges, 250);
  global.SVL = SVL;
})(window);
