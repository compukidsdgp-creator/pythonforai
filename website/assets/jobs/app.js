/* Skill to Job. Everything is worked out in this browser: no answer is stored or sent. The openings come from github.com/compukidsdgp-creator/skill-to-job, checked every night. */
"use strict";
const R = document.documentElement, M = document.getElementById("m"), $ = s => document.querySelector(s);
const esc = t => String(t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const two = (en, hi) => `<span class="en">${en}</span><span class="hi">${hi}</span>`, tw = a => two(esc(a[0]), esc(a[1])), L = a => a[R.dataset.l === "hi" ? 1 : 0];
const RAW = "https://raw.githubusercontent.com/compukidsdgp-creator/skill-to-job/main/", calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
const A = { edu: "", exp: "", skills: {}, langs: [], acts: [], ints: [], places: [], time: "" };
let D = null, AD = [], step = 0, stop = null;

/* ---- data */
async function read(name) {
  for (const u of name === "adzuna.json" ? ["https://raw.githubusercontent.com/compukidsdgp-creator/pythonforai/jobs-data/adzuna.json"] : [RAW + (name === "openings.json" ? "data/" : "") + name, "assets/jobs/" + name]) {
    try { const r = await fetch(u, { cache: "no-cache" }); if (r.ok) return await r.json(); } catch (e) { /* next address */ }
  }
  return null;
}
function unpack(d) {
  D = d;
  D.jobs = d.rows.filter(r => /^https:\/\//.test(r[3])).map(r => ({ t: r[0], co: d.companies[r[1]], c: r[2].map(i => d.cities[i]), u: r[3], d: r[4], l: r[5], y: r[6], s: d.sectors[r[7]], k: r[8].map(i => d.skills[i]) }));
  const all = {}; D.need = {};
  for (const j of D.jobs) { const a = all[j.s] = all[j.s] || { n: 0, k: {} }; a.n++; for (const k of j.k) if (counts(k, j.s)) a.k[k] = (a.k[k] || 0) + 1; }
  /* what a sector asks for: the share of its openings today, together with the basic skills of the sector */
  for (const s in W.sectors) {
    const a = all[s] || { n: 0, k: {} }, m = {};
    if (a.n >= 15) for (const k in a.k) if (W.skills[k] && a.k[k] / a.n >= .12) m[k] = a.k[k] / a.n;
    W.base[s].forEach((k, i) => m[k] = (m[k] || 0) + .5 - i * .05);
    D.need[s] = Object.entries(m).sort((x, y) => y[1] - x[1]).slice(0, 9);
  }
  D.count = Object.fromEntries(Object.entries(all).map(([s, a]) => [s, a.n]));
}

/* Adverts by Adzuna stay apart: with their label, never in our counts, and not at all if the list is older than three days */
function adverts(d) {
  if (!d || !d.rows || Date.now() - Date.parse(d.checked) > 3 * 864e5) return;
  AD = d.rows.filter(r => /^https:\/\/www\.adzuna\.in\//.test(r[3])).map(r => ({ t: r[0], co: r[1], c: r[2].map(i => d.cities[i]), u: r[3], d: r[4], l: r[5], y: r[6], s: d.sectors[r[7]], k: r[8].map(i => d.skills[i]) }));
}

/* ---- the matching: clear rules, the same answers always give the same result */
const TECH = ["software", "data", "cloud", "security", "hardware", "design"], PEOPLE = ["sales", "customer", "hr", "accounts", "finance", "gst", "marketing", "teaching", "social"];
/* words that stand in nearly every advert ("sales team", "recruiting") do not count as a skill of a technical job */
const counts = (k, s) => W.skills[k] && !(k === "hr" && s !== "hr") && !(TECH.includes(s) && PEOPLE.includes(k));
const LV = [0, .6, .85, 1], isSoft = k => W.soft.includes(k);
function profile(a) {
  const h = {};
  for (const k in a.skills) h[k] = LV[a.skills[k]];
  for (const x of a.acts) for (const k of W.acts[x][2]) h[k] = Math.max(h[k] || 0, .6);
  return h;
}
function allowed(j, a) {
  const e = +a.exp;
  if (e === 0) return j.l <= 1 || j.l === 2 && (j.y || 9) <= 1;
  if (e === 1) return j.l <= 2;
  if (e === 3) return j.l <= 2 || j.l === 3 && (j.y === null || j.y <= 3);
  return j.l >= 1;
}
const near = (j, a) => !a.places.length || !j.c.length || j.c.some(c => a.places.includes(c));
function rate(j, a, h) {
  const ask = j.k.filter(k => counts(k, j.s)), hard = ask.filter(k => !isSoft(k)), soft = ask.filter(isSoft);
  const have = ask.filter(k => h[k]), miss = hard.filter(k => !h[k]), full = hard.length + .35 * soft.length;
  const cover = hard.length ? (hard.reduce((s, k) => s + (h[k] || 0), 0) + .35 * soft.reduce((s, k) => s + (h[k] || 0), 0)) / full : .4 + .06 * Math.min(4, soft.filter(k => h[k]).length);
  const lang = j.k.filter(k => W.langs[k] && !a.langs.includes(k)), days = j.d ? (Date.now() - Date.parse(j.d)) / 864e5 : null;
  const score = 58 * cover + (a.ints.includes(j.s) ? 24 : a.ints.length ? 4 : 14) + (+a.exp === 0 ? [26, 7, 6, 0, 0] : +a.exp < 9 ? [6, 7, 10, 9, 0] : [0, 6, 4, 9, 10])[j.l] + (days === null ? 3 : days < 30 ? 8 : days < 90 ? 4 : -6) - 14 * lang.length;
  return { j, score, cover, have, miss, lang, days };
}
function analyse(a) {
  const h = profile(a), open = D.jobs.filter(j => allowed(j, a) && near(j, a)), byS = {};
  for (const j of open) byS[j.s] = (byS[j.s] || 0) + 1;
  const sectors = Object.keys(W.sectors).map(s => {
    const n = D.need[s], sum = n.slice(0, 5).reduce((x, y) => x + y[1], 0), fit = Math.min(1, n.reduce((x, [k, w]) => x + w * (h[k] || 0), 0) / sum);
    const wish = a.ints.includes(s) ? 1 : 0, score = Math.round(100 * Math.min(1, .64 * fit ** .8 + .28 * wish + .08 * Math.min(1, (byS[s] || 0) / 15)));
    return { s, fit, wish, score, n: byS[s] || 0, have: n.filter(([k]) => h[k]).map(x => x[0]), miss: n.filter(([k]) => !h[k]).map(x => x[0]) };
  }).sort((x, y) => y.score - x.score || y.n - x.n);
  const top = sectors.slice(0, 3).filter((x, i) => !i || x.score >= 15), good = new Set([...top.map(x => x.s), ...a.ints]);
  const seen = new Set(), rated = open.map(j => rate(j, a, h)).sort((x, y) => y.score - x.score), jobs = [], per = {};
  for (const r of rated) if (jobs.length < 12 && r.score >= 38 && (good.has(r.j.s) ? r.cover >= .3 : r.cover >= .6 && r.have.some(k => !isSoft(k))) && !seen.has(r.j.co + r.j.t) && seen.add(r.j.co + r.j.t) && (per[r.j.co] = (per[r.j.co] || 0) + 1) <= 3) jobs.push(r);
  /* one skill away: with this one skill more, how many openings become a good fit? */
  const gain = {}, asked = {}, hunt = open.filter(j => good.has(j.s)), wide = D.jobs.filter(j => good.has(j.s) && near(j, a));
  for (const j of hunt) { const c = rate(j, a, h).cover; if (c >= .6) continue; for (const k of j.k) if (counts(k, j.s) && !isSoft(k) && !h[k] && rate(j, a, { ...h, [k]: .85 }).cover >= .6) gain[k] = (gain[k] || 0) + 1; }
  for (const j of wide) for (const k of j.k) if (counts(k, j.s) && !h[k] && !isSoft(k)) asked[k] = (asked[k] || 0) + 1;
  const first = k => top.reduce((x, t, i) => x + (t.miss.includes(k) ? 3 - i : 0), 0);
  const basic = new Set([...good].flatMap(s => W.base[s] || [])), next = [...new Set([...Object.keys(asked), ...top.flatMap(t => t.miss.filter(k => !isSoft(k)))])].filter(k => basic.has(k)).map(k => ({ k, gain: gain[k] || 0, asked: asked[k] || 0, v: first(k) * 4 + (gain[k] || 0) * 2 + 20 * (asked[k] || 0) / (wide.length || 1) })).filter(x => first(x.k) || x.gain).sort((x, y) => y.v - x.v).slice(0, 5);
  /* beginners also get adverts by Adzuna, at most two of one company */
  const ads = [], co = {}, twice = new Set(jobs.map(q => q.j.co + q.j.t));
  if (+a.exp <= 1) for (const q of AD.filter(j => allowed(j, a) && near(j, a) && good.has(j.s)).map(j => rate(j, a, h)).sort((x, y) => y.score - x.score)) if (ads.length < 12 && q.score >= 34 && !twice.has(q.j.co + q.j.t) && (co[q.j.co] = (co[q.j.co] || 0) + 1) <= 2) { ads.push(q); twice.add(q.j.co + q.j.t); }
  return { h, open, sectors, top, jobs, ads, next, wide: wide.length };
}

/* ---- the skill map: the real calculation, drawn */
function map(cv, a, r, o = {}) {
  const x = cv.getContext("2d"), css = n => getComputedStyle(R).getPropertyValue(n).trim(), t0 = performance.now(), long = o.still ? 0 : 7600;
  const mine = [...Object.keys(a.skills), ...a.acts.flatMap(k => W.acts[k][2])].filter((k, i, l) => l.indexOf(k) === i).sort((p, q) => r.h[q] - r.h[p]).slice(0, 8);
  const secs = Object.keys(W.sectors).map(s => r.sectors.find(q => q.s === s)), best = new Set(r.top.map(q => q.s));
  const cos = {}; for (const j of (r.jobs.length ? r.jobs.map(q => q.j) : r.open.filter(j => best.has(j.s)))) if (best.has(j.s) || r.jobs.length) (cos[j.co] = cos[j.co] || new Set()).add(j.s); const names = Object.keys(cos).slice(0, 8);
  const ease = v => { v = Math.max(0, Math.min(1, v)); return v < .5 ? 4 * v * v * v : 1 - (-2 * v + 2) ** 3 / 2; };
  let on = true;
  (function draw(now) {
    if (!on || !cv.isConnected) return;
    const d = Math.min(2, devicePixelRatio || 1), w = cv.clientWidth, H = cv.clientHeight, t = long && !calm ? now - t0 : 1e9, slim = w < 560, fs = slim ? 12.5 : 15.5;
    if (cv.width !== Math.round(w * d) || cv.height !== Math.round(H * d)) { cv.width = Math.round(w * d); cv.height = Math.round(H * d); }
    x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, w, H); x.textBaseline = "middle"; x.lineCap = "round";
    const ink = css("--ink"), soft = css("--soft"), act = css("--act"), ok = css("--ok");
    const y = (i, n) => 24 + (H - 48) * (n === 1 ? .5 : i / (n - 1)), X = [slim ? w * .28 : w * .24, slim ? w * .42 : w * .5, slim ? w * .77 : w * .8];
    const cut = (s, px) => { while (x.measureText(s).width > px && s.length > 4) s = s.slice(0, -2).trimEnd() + "…"; return s; };
    const p1 = ease(t / 1300), p2 = ease((t - 1200) / 2000), fade = ease((t - 3500) / 1300), p3 = ease((t - 4800) / 1700);
    const line = (x0, y0, x1, y1, p, c, lw, al) => { if (p <= 0 || al <= .01) return; x.globalAlpha = al; x.strokeStyle = c; x.lineWidth = lw; x.beginPath(); x.moveTo(x0, y0); const m = (x0 + x1) / 2; for (let i = 1; i <= 24; i++) { const u = i / 24 * p, v = 1 - u; x.lineTo(v ** 3 * x0 + 3 * v * v * u * m + 3 * v * u * u * m + u ** 3 * x1, v ** 3 * y0 + 3 * v * v * u * y0 + 3 * v * u * u * y1 + u ** 3 * y1); } x.stroke(); x.globalAlpha = 1; };
    secs.forEach((q, i) => mine.forEach((k, n) => { const need = D.need[q.s].find(z => z[0] === k); if (need) line(X[0], y(n, mine.length), X[1], y(i, secs.length), Math.max(0, Math.min(1, p2 * 1.6 - n * .07)), best.has(q.s) ? act : soft, 1 + 3.2 * r.h[k] * Math.min(1, need[1]), best.has(q.s) ? .4 + .45 * fade : .34 * (1 - .82 * fade)); }));
    names.forEach((c, n) => secs.forEach((q, i) => { if (cos[c].has(q.s) && (best.has(q.s) || ![...cos[c]].some(z => best.has(z)))) line(X[1], y(i, secs.length), X[2], y(n, names.length), p3, ok, 2.4, .75); }));
    const dot = (px, py, rad, c, al) => { x.globalAlpha = al; x.fillStyle = c; x.beginPath(); x.arc(px, py, rad, 0, 7); x.fill(); x.globalAlpha = 1; };
    mine.forEach((k, n) => { const p = ease(p1 * 1.7 - n * .09), py = y(n, mine.length); dot(X[0], py, 4 + 5 * r.h[k] * p, act, p); x.globalAlpha = p; x.fillStyle = ink; x.font = `650 ${fs}px Inter,"Noto Sans Devanagari",sans-serif`; x.textAlign = "right"; x.fillText(cut(L(W.skills[k]).replace(/ \(.*/, ""), X[0] - 20), X[0] - 13, py); x.globalAlpha = 1; });
    secs.forEach((q, i) => { const b = best.has(q.s), py = y(i, secs.length), al = p1 * (b ? 1 : 1 - (slim || o.foot ? .84 : .62) * fade); dot(X[1], py, b ? 5 + 6 * fade : 4.5, b ? act : soft, al); const room = X[2] - X[1] - 26; x.globalAlpha = al; x.fillStyle = b ? ink : soft; x.font = `${b ? 750 : 500} ${(slim ? 11.5 : 14) + (b ? 1 * fade : 0)}px Inter,"Noto Sans Devanagari",sans-serif`; x.textAlign = "left"; const s = cut(slim ? L(W.sectors[q.s]).split(/,| and | और /)[0] : L(W.sectors[q.s]), room), tw = x.measureText(s).width; x.save(); x.globalAlpha = al * .8; x.fillStyle = css("--map"); x.fillRect(X[1] + 12, py - 9, tw + 6, 18); x.restore(); x.fillText(s, X[1] + 15, py); x.globalAlpha = 1; });
    names.forEach((c, n) => { const py = y(n, names.length); dot(X[2], py, 6, ok, p3); x.globalAlpha = p3; x.fillStyle = ink; x.font = `650 ${fs}px Inter,sans-serif`; x.textAlign = "left"; x.fillText(cut(c, w - X[2] - 20), X[2] + 13, py); x.globalAlpha = 1; });
    if (o.tick) o.tick(t); if (t < long && !calm) requestAnimationFrame(draw);
  })(performance.now());
  return () => { on = false; };
}

/* ---- pages */
const num = n => n.toLocaleString("en-IN"), when = () => { const d = new Date(D.checked); return [d.toLocaleString("en-IN", { day: "numeric", month: "long", hour: "numeric", minute: "2-digit", timeZone: "Asia/Kolkata" }), d.toLocaleString("hi-IN-u-nu-latn", { day: "numeric", month: "long", hour: "numeric", minute: "2-digit", timeZone: "Asia/Kolkata" })]; };
const EX = { edu: "college", exp: "0", skills: { excel: 2, sql: 1, customer: 2, writing: 1 }, langs: ["l_en", "l_hi"], acts: ["debate", "event"], ints: ["data", "support"], places: [], time: "10" };
function home() {
  const w = when();
  M.innerHTML = `<div class="w"><div class="hero"><div><h1>${two("Your skills already fit a job. Find out which one.", "आपके हुनर किसी काम के लायक़ हैं। जानिए, किस काम के।")}</h1><p class="lead">${two("Answer eight short questions. You get the sectors that fit you, real openings with the link of the employer, and the one skill to learn next.", "आठ छोटे सवालों के जवाब दीजिए। पाइए अपने लायक़ sectors, असली openings employer के link के साथ, और अगला सीखने लायक़ हुनर।")}</p><button class="btn" id="go">${two("Start, it takes 3 minutes", "शुरू कीजिए, 3 मिनट लगेंगे")}</button><p class="small" style="margin-top:18px">${two("Free. No login. Your answers never leave this device.", "Free। कोई login नहीं। आपके जवाब इसी device पर रहते हैं।")}</p></div>
  <div class="map"><canvas id="cv" role="img" aria-label="Example: skills connected to sectors and companies"></canvas><p>${two("An example, drawn from today's openings: a student with Excel, some SQL and good speech.", "एक उदाहरण, आज की openings से: Excel, थोड़ा SQL और अच्छी बातचीत वाला student।")}</p></div></div>
  <div class="how"><div><h3>${two(`${num(D.jobs.length)} openings at ${D.companies.length} companies`, `${D.companies.length} कंपनियों में ${num(D.jobs.length)} openings`)}</h3><p>${two(`Read from the companies' own career pages, last on ${w[0]}. The list grows every week.`, `कंपनियों के अपने career pages से, आख़िरी बार ${w[1]} को। सूची हर हफ़्ते बढ़ती है।`)}</p></div><div><h3>${two("You see why", "वजह भी दिखती है")}</h3><p>${two("Every match names what you have and what is missing. No hidden score.", "हर match में लिखा होता है कि आपके पास क्या है और क्या कमी है। कुछ छिपा नहीं।")}</p></div><div><h3>${two("Not only private jobs", "सिर्फ़ private नौकरी नहीं")}</h3><p>${two("Government exams, apprenticeships and internships stand in your report too, with official links.", "सरकारी परीक्षाएँ, apprenticeship और internship भी report में हैं, official links के साथ।")}</p></div></div></div>`;
  $("#go").onclick = () => { step = 0; quiz(); }; map($("#cv"), EX, analyse(EX), { still: true, foot: true });
}
const levels = n => `<span class="lv" aria-hidden="true">${[1, 2, 3].map(i => `<b class="${i <= n ? "f" : ""}"></b>`).join("")}</span>`;
const chip = (k, a, on, extra = "") => `<button class="chip" data-k="${esc(k)}" aria-pressed="${on}">${tw(a)}${extra}</button>`;
const STEPS = [
  { h: ["Where are you now?", "आप अभी कहाँ हैं?"], p: ["Choose one.", "एक चुनिए।"], one: "edu", o: () => W.edu },
  { h: ["How much job experience do you have?", "Job का कितना अनुभव है?"], p: ["Internships count too.", "Internship भी गिनिए।"], one: "exp", o: () => W.exp, skip: () => A.edu === "school" },
  { h: ["What can you do?", "आपको क्या आता है?"], p: ["Tap once for the basics, twice if you are comfortable, three times if you are strong. A fourth tap removes it.", "एक tap: बुनियादी, दो: आराम से, तीन: मज़बूत। चौथा tap हटा देता है।"], skills: 1 },
  { h: ["Which languages do you speak?", "कौन-सी भाषाएँ बोलते हैं?"], p: ["Some jobs need exactly your language.", "कुछ jobs को ठीक आपकी भाषा चाहिए।"], many: "langs", o: () => W.langs },
  { h: ["What have you done besides studies?", "पढ़ाई के अलावा क्या किया है?"], p: ["Employers read these as proof of soft skills.", "Employers इन्हें आपके गुणों का सबूत मानते हैं।"], many: "acts", o: () => W.acts, free: 1 },
  { h: ["What would you like to try?", "क्या करके देखना चाहेंगे?"], p: ["Choose up to three, or leave it open.", "तीन तक चुनिए, या खुला छोड़ दीजिए।"], many: "ints", max: 3, o: () => W.sectors, free: 1 },
  { h: ["Where do you want to work?", "कहाँ काम करना चाहते हैं?"], p: ["Choose nothing if the place does not matter.", "जगह से फ़र्क़ नहीं पड़ता, तो कुछ मत चुनिए।"], many: "places", free: 1, skip: () => A.edu === "school", o: () => Object.fromEntries(D.cities.map(c => [c, D.jobs.filter(j => j.c.includes(c)).length]).filter(x => x[1] || AD.some(j => j.c.includes(x[0]))).sort((x, y) => (y[0] === "Remote") - (x[0] === "Remote") || y[1] - x[1]).map(([c]) => [c, c === "Remote" ? ["From home", "घर से"] : [c, c]])) },
  { h: ["How much time can you give to learning?", "सीखने के लिए कितना समय है?"], p: ["Your 30-day plan uses this.", "आपका 30 दिन का plan इसी से बनेगा।"], one: "time", o: () => W.time }];
function quiz() {
  const s = STEPS[step], ok = () => s.free || (s.one ? A[s.one] !== "" : s.skills ? Object.keys(A.skills).length : A[s.many].length);
  const body = s.skills ? W.groups.map(([g, l]) => `<p class="grp">${tw(g)}</p><div class="chips">${l.map(k => chip(k, W.skills[k], !!A.skills[k], levels(A.skills[k] || 0))).join("")}</div>`).join("") : `<div class="chips">${Object.entries(s.o()).map(([k, a]) => chip(k, a, s.one ? A[s.one] === k : A[s.many].includes(k))).join("")}</div>`;
  M.innerHTML = `<div class="w" id="quiz"><div class="prog" role="progressbar" aria-valuemin="1" aria-valuemax="8" aria-valuenow="${step + 1}">${STEPS.map((_, i) => `<i class="${i <= step ? "on" : ""}"></i>`).join("")}</div><h2 class="q-h" tabindex="-1">${tw(s.h)}</h2><p class="q-p">${tw(s.p)}</p>${body}<div class="nav"><button class="btn q" id="bk">${two("Back", "पीछे")}</button><button class="btn" id="nx">${step === 7 ? two("Show my result", "मेरा result दिखाइए") : two("Next", "आगे")}</button></div></div>`;
  const nx = $("#nx"), go = d => { do step += d; while (STEPS[step] && STEPS[step].skip && STEPS[step].skip()); step < 0 ? home() : step > 7 ? run() : quiz(); scrollTo(0, 0); $("h2") && $("h2").focus({ preventScroll: true }); };
  nx.disabled = !ok(); nx.onclick = () => go(1); $("#bk").onclick = () => go(-1);
  M.querySelectorAll(".chip").forEach(b => b.onclick = () => {
    const k = b.dataset.k;
    if (s.skills) { const n = ((A.skills[k] || 0) + 1) % 4; n ? A.skills[k] = n : delete A.skills[k]; b.setAttribute("aria-pressed", !!n); b.setAttribute("aria-label", `${L(W.skills[k])}: ${n} / 3`); b.querySelectorAll(".lv b").forEach((e, i) => e.className = i < n ? "f" : ""); }
    else if (s.one) { A[s.one] = k; M.querySelectorAll(".chip").forEach(c => c.setAttribute("aria-pressed", c === b)); }
    else { const l = A[s.many], i = l.indexOf(k); if (i >= 0) l.splice(i, 1); else if (!s.max || l.length < s.max) l.push(k); b.setAttribute("aria-pressed", l.includes(k)); }
    nx.disabled = !ok();
  });
}
function run() {
  if (A.edu === "school") A.exp = "0";
  const r = analyse(A), school = A.edu === "school", n = D.jobs.length;
  M.innerHTML = `<div class="w" id="run"><p id="cap" role="status"></p><div class="map"><canvas id="cv" role="img" aria-label="Your skills, the sectors and the companies"></canvas></div><button class="btn q" id="sk">${two("Go to the report", "Report पर जाइए")}</button></div>`;
  let said = -1; const say = [[0, `These are your strengths`, `ये हैं आपकी ताक़तें`], [1250, `Comparing them with what ${num(n)} openings ask for`, `${num(n)} openings की माँग से तुलना`], [3500, `These stay: ${r.top.map(q => W.sectors[q.s][0]).join(", ")}`, `ये बचे: ${r.top.map(q => W.sectors[q.s][1]).join(", ")}`], [4900, school ? "Companies in these sectors" : r.open.length ? `${num(r.open.length)} openings allow your level and place` : "No opening for your level and place today, so we look at the way there", school ? "इन sectors की कंपनियाँ" : r.open.length ? `${num(r.open.length)} openings आपके level और जगह के लिए खुली हैं` : "आज आपके level और जगह की कोई opening नहीं, तो रास्ता देखते हैं"]];
  const tick = t => { const i = say.filter(s => t >= s[0]).length - 1; if (i !== said) { said = i; $("#cap").innerHTML = two(esc(say[i][1]), esc(say[i][2])); } };
  const end = () => { clearTimeout(tm); stop && stop(); stop = null; report(r); scrollTo(0, 0); }; stop = map($("#cv"), A, r, { tick }); const tm = setTimeout(end, calm ? 2500 : 9000); $("#sk").onclick = end;
  try { gtag("event", "skill_to_job_done"); } catch (e) { /* counting is blocked, fine */ }
}
const names = (l, n = 3) => { const f = i => l.slice(0, n).map(k => esc(W.skills[k][i])); return two(f(0).join(", "), f(1).join(", ")); };
const fresh = r => r.days === null ? "" : r.days > 90 ? two(` Posted ${Math.round(r.days / 30)} months ago, so ask first if it is still open.`, ` ${Math.round(r.days / 30)} महीने पुरानी, पहले पूछ लीजिए कि खुली है या नहीं।`) : r.days < 2 ? two(" Posted today or yesterday.", " आज या कल की।") : two(` Posted ${Math.round(r.days)} days ago.`, ` ${Math.round(r.days)} दिन पुरानी।`);
let CARDS = [];
function report(r) {
  const school = A.edu === "school", best = r.top[0], w = when(), strong = Object.keys(A.skills).sort((x, y) => A.skills[y] - A.skills[x]), hours = +A.time;
  const sec = (h, p, body, id = "") => `<section${id && ` id="${id}"`}><h2>${h}</h2>${p ? `<p class="small">${p}</p>` : "<br>"}${body}</section>`;
  const threeCards = r.top.map((q, i) => `<div class="card${i ? "" : " top"}"><h3>${tw(W.sectors[q.s])}</h3><div class="fit" role="img" aria-label="${q.score} / 100"><i style="width:${q.score}%"></i></div><b>${two(`Fit ${q.score} of 100`, `Fit 100 में ${q.score}`)}</b>${q.have.length ? `<p>${two("You bring", "आपके पास है")}: <span class="have">${names(q.have, 4)}</span></p>` : ""}${q.miss.length ? `<p>${two("Often asked and missing", "अक्सर माँगा जाता है, अभी नहीं है")}: <span class="gap">${names(q.miss)}</span></p>` : ""}${school ? "" : `<p class="small">${two(`${q.n} opening${q.n === 1 ? "" : "s"} for your level and place today`, `आज आपके level और जगह की ${q.n} openings`)}</p>`}</div>`).join("");
  const job = (q, by) => `<div class="job"><div><h3>${esc(q.j.t)}</h3><p>${esc(q.j.co)}, ${q.j.c.length ? esc(q.j.c.slice(0, 3).join(", ")) : two("India", "भारत")}. <b>${tw(W.levels[q.j.l])}</b>.${fresh(q)}</p><p class="why">${q.have.length ? `${two("You have", "आपके पास")}: <span class="have">${names(q.have, 4)}</span>. ` : ""}${q.miss.length ? `${two("Missing", "कमी")}: <span class="gap">${names(q.miss, 3)}</span>. ` : ""}${q.lang.length ? `${two("Also names", "यह भाषा भी")}: <span class="gap">${esc(q.lang.map(k => W.langs[k][0]).join(", "))}</span>.` : ""}</p></div><a class="btn" target="_blank" rel="noopener nofollow" href="${esc(q.j.u)}">${by ? two("See the advert", "विज्ञापन देखिए") : two("See it at the company", "कंपनी की site पर देखिए")}</a>${by ? `<a class="adz" href="https://www.adzuna.in" target="_blank" rel="noopener">by Adzuna</a>` : ""}</div>`;
  const few = r.jobs.length < 4, max = Math.max(1, ...r.next.map(q => q.asked));
  const nextBars = `<div class="bars">${r.next.map(q => `<div class="bar"><b>${tw(W.skills[q.k])}</b><div class="fit"><i style="width:${Math.max(3, 100 * q.asked / max)}%"></i></div><span class="small">${two(`${q.asked} of ${r.wide} openings`, `${r.wide} में से ${q.asked} openings`)}${q.gain ? two(`, ${q.gain} more fit you`, `, ${q.gain} और आपके लायक़`) : ""}</span></div>`).join("")}</div>`;
  const g = r.next.map(q => q.k), g1 = g[0] || best.miss[0] || "communication", g2 = g.find(k => k !== g1) || "project", task = k => two(esc(W.skills[k][2]), esc(W.skills[k][3]));
  const py = [g1, g2].includes("python"), learn = py ? `<p>${window.LEARN ? two('Start here: <a href="learn.html">Learn Python with ease</a>, free, with animations.', 'यहाँ से शुरू कीजिए: <a href="learn.html">Learn Python with ease</a>, free, animations के साथ।') : two("Our free Python lessons with animations start on this website on 4 January 2027.", "इसी website पर हमारे free Python lessons 4 जनवरी 2027 से शुरू हो रहे हैं।")}</p>` : "";
  const li = (t, h, b) => `<li><b class="t">${t}</b><div><h3>${h}</h3>${b}</div></li>`;
  const plan = `<ol class="plan">${li(two("Day 1 to 14", "दिन 1 से 14"), tw(W.skills[g1]), `<p>${task(g1)}</p>${learn}`)}${li(two("Day 15 to 21", "दिन 15 से 21"), tw(W.skills[g2]), `<p>${task(g2)}</p>`)}${li(two("Day 22 to 26", "दिन 22 से 26"), two("Show it", "दिखाइए"), `<p>${two(`Write one page: what the problem was, what you did, what came out. Put ${esc(W.skills[g1][0])} and your strongest skill, ${esc(strong[0] ? W.skills[strong[0]][0] : "communication")}, at the top of your CV with this proof.`, `एक पन्ना लिखिए: समस्या क्या थी, आपने क्या किया, क्या निकला। CV में सबसे ऊपर ${esc(W.skills[g1][1])} और अपना सबसे मज़बूत हुनर ${esc(strong[0] ? W.skills[strong[0]][1] : "बातचीत")} इसी सबूत के साथ रखिए।`)}</p>`)}${li(two("Day 27 to 30", "दिन 27 से 30"), school ? two("Talk to people", "लोगों से बात") : two("Apply", "Apply कीजिए"), `<p>${school ? two("Ask two people who work in this sector how their day looks and what they learnt after school.", "इस sector में काम करने वाले दो लोगों से पूछिए कि उनका दिन कैसा होता है और school के बाद उन्होंने क्या सीखा।") : two("Send five careful applications instead of fifty equal ones. Change the first three lines for each company.", "पचास एक-सी applications नहीं, पाँच सोची-समझी भेजिए। हर कंपनी के लिए पहली तीन lines बदलिए।")}</p>`)}</ol>`;
  const fits = c => (!c.for || c.for.includes(A.edu)) && (!c.s || c.s.some(s => r.top.some(q => q.s === s) || A.ints.includes(s)));
  const card = c => `<div><h3><a href="${esc(c.u)}" target="_blank" rel="noopener">${esc(c.n)}</a></h3><p>${two(esc(c.en), esc(c.hi))}</p></div>`;
  const start = CARDS.filter(c => c.k === "start" && fits(c)), exam = CARDS.filter(c => c.k === "exam" && fits(c)), emp = CARDS.filter(c => c.k === "emp" && c.s.some(s => r.top.some(q => q.s === s)));
  const act = A.acts.map(k => `<li><b>${tw(W.acts[k])}</b>: ${two(esc(W.acts[k][3]), esc(W.acts[k][4]))}</li>`).join("");
  M.innerHTML = `<div class="w" id="rep"><div class="sum"><h1>${two(`Look at ${esc(W.sectors[best.s][0])} first.`, `सबसे पहले ${esc(W.sectors[best.s][1])} देखिए।`)}</h1><p class="lead">${best.have.length ? two(`Your ${esc(best.have.slice(0, 2).map(k => W.skills[k][0]).join(" and "))} ${best.have.length > 1 ? "are" : "is"} asked for there again and again.`, `वहाँ ${esc(best.have.slice(0, 2).map(k => W.skills[k][1]).join(" और "))} बार-बार माँगे जाते हैं।`) : two("You named this sector as your wish. The plan below shows how to get in.", "यह sector आपकी पसंद है। नीचे का plan वहाँ पहुँचने का रास्ता दिखाता है।")} ${r.next[0] ? two(`The next step with the most effect is ${esc(W.skills[g1][0])}.`, `अगला सबसे असरदार क़दम है ${esc(W.skills[g1][1])}।`) : ""}</p>
  ${school ? "" : `<div class="facts"><div><b>${num(D.jobs.length)}</b><span>${two("openings compared", "openings से तुलना")}</span></div><div><b>${num(r.open.length)}</b><span>${two("for your level and place", "आपके level और जगह की")}</span></div><div><b>${r.jobs.length}</b><span>${two("chosen from them for you", "उनमें से आपके लिए चुनी गईं")}</span></div></div>`}</div>
  ${sec(two(r.top.length > 1 ? "Sectors that fit you" : "The sector that fits you", "आपके लायक़ sector"), two("The bar counts your skills against what today's openings ask for, your wishes, and how many openings there are.", "पट्टी में आपके हुनर, आज की openings की माँग, आपकी पसंद और openings की संख्या गिनी जाती है।"), `<div class="three">${threeCards}</div>`)}
  ${act ? sec(two("What your activities prove", "आपकी activities क्या साबित करती हैं"), two("Say these sentences in an interview, with one example each.", "Interview में ये बातें एक-एक उदाहरण के साथ कहिए।"), `<ul class="safe">${act}</ul>`) : ""}
  ${school ? "" : sec(few ? two("Openings for you: few today", "आपके लिए openings: आज कम हैं") : two("Openings you can apply for", "जहाँ आप apply कर सकते हैं"), few ? two(`Company career pages ask mostly for experienced people, and our list is still young. ${r.ads.length ? "So look at the adverts by Adzuna and the official routes below too." : "So for you the official routes below come first. Look again next week, the list grows."}`, `कंपनियों के career pages ज़्यादातर अनुभवी लोग ढूँढते हैं, और हमारी सूची अभी नई है। ${r.ads.length ? "इसलिए नीचे Adzuna के विज्ञापन और official रास्ते भी देखिए।" : "इसलिए आपके लिए नीचे के official रास्ते पहले आते हैं। अगले हफ़्ते फिर देखिए, सूची बढ़ रही है।"}`) : two(`From the companies' own pages, last checked on ${w[0]}. "Fits your answers" is not a promise: read the full text at the company.`, `कंपनियों के अपने pages से, आख़िरी जाँच ${w[1]}। यह कोई वादा नहीं है: पूरी जानकारी कंपनी की site पर पढ़िए।`), r.jobs.map(q => job(q)).join(""))}
  ${!school && r.ads.length ? sec(two("More for beginners, from Adzuna", "Beginners के लिए और, Adzuna से"), two("Adverts from many employers and placement agencies. We cannot check each of them, so please read \"Stay safe\" below first, and never pay for a job.", "कई employers और placement agencies के विज्ञापन। हम हर एक को जाँच नहीं सकते, इसलिए पहले नीचे \"सुरक्षित रहिए\" पढ़िए, और नौकरी के लिए कभी पैसे मत दीजिए।"), r.ads.map(q => job(q, true)).join("")) : ""}
  ${sec(school ? two("After Class 12: official routes", "Class 12 के बाद: official रास्ते") : two("Apprenticeships, internships and government exams", "Apprenticeship, internship और सरकारी परीक्षाएँ"), two("Official portals only. Dates, age limits and fees stand there, please read them on the portal itself.", "सिर्फ़ official portals। तारीख़, उम्र और fees वहीं लिखी हैं, कृपया portal पर ही पढ़िए।"), `<div class="off">${(school ? CARDS.filter(c => c.for && c.for.includes("c12")) : [...start, ...exam]).map(card).join("")}</div>`)}
  ${!school && emp.length ? sec(two("Large employers to check yourself", "बड़ी कंपनियाँ, जिन्हें ख़ुद देखिए"), two("We do not read these pages automatically. The links go to their official career pages.", "इन pages को हम अपने-आप नहीं पढ़ते। Links उनके official career pages पर जाते हैं।"), `<div class="emp">${emp.slice(0, 12).map(c => `<a href="${esc(c.u)}" target="_blank" rel="noopener">${esc(c.n)}</a>`).join("")}</div>`) : ""}
  ${r.next.length ? sec(two("One skill away", "बस एक हुनर दूर"), two(`How often the skills you do not have yet are asked for in your sectors${A.places.length ? " and places" : ""}, at every level of experience.`, `जो हुनर अभी आपके पास नहीं, वे आपके sectors${A.places.length ? " और जगहों" : ""} में कितनी बार माँगे जाते हैं, अनुभव के हर level पर।`), nextBars) : ""}
  ${sec(two("Your 30-day plan", "आपका 30 दिन का plan"), two(`Made for about ${hours}${hours === 20 ? " or more" : ""} hours a week. ${hours === 5 ? "With little time, do only the first skill and take the full month." : "Finish one thing before you start the next."}`, `हफ़्ते में क़रीब ${hours} घंटे के हिसाब से। ${hours === 5 ? "समय कम है, तो सिर्फ़ पहला हुनर लीजिए और पूरा महीना दीजिए।" : "एक चीज़ पूरी करके ही अगली शुरू कीजिए।"}`), plan)}
  ${sec(two("Stay safe", "सुरक्षित रहिए"), "", `<ul class="safe"><li>${two("A real employer never asks for money: not for the application, not for training, not for a laptop.", "असली employer कभी पैसे नहीं माँगता: न application के, न training के, न laptop के।")}</li><li>${two("Never send an OTP, a card number or bank password. Send Aadhaar or PAN copies only after a real offer, and only to the official address.", "OTP, card number या bank password कभी मत भेजिए। Aadhaar या PAN की copy असली offer के बाद ही, और सिर्फ़ official पते पर।")}</li><li>${two("Check that the mail comes from the company's own domain, and call the number on its website.", "देखिए कि mail कंपनी के अपने domain से आया है, और उसकी website वाले number पर बात कीजिए।")}</li><li>${two("Cheated? Call 1930 or report it on cybercrime.gov.in at once.", "धोखा हुआ? तुरंत 1930 पर call कीजिए या cybercrime.gov.in पर बताइए।")}</li></ul>`)}
  <section class="end"><button class="btn" id="pr">${two("Save as PDF or print", "PDF बनाइए या print कीजिए")}</button><button class="btn q" id="ch">${two("Change my answers", "जवाब बदलिए")}</button><button class="btn q" id="sh">${two("Tell a friend about this page", "दोस्त को यह page बताइए")}</button></section></div>`;
  $("#pr").onclick = () => print(); $("#ch").onclick = () => { step = 0; quiz(); scrollTo(0, 0); };
  $("#sh").onclick = async () => { const u = "https://pythonforai.in/skill-to-job.html"; try { if (navigator.share) await navigator.share({ title: "Skill to Job", text: L(["Find out which job your skills fit. Free, no login.", "जानिए आपके हुनर किस काम के लायक़ हैं। Free, बिना login।"]), url: u }); else open("https://wa.me/?text=" + encodeURIComponent(u), "_blank", "noopener"); } catch (e) { /* closed by the visitor */ } };
}

/* ---- language, light, start */
const face = () => { const h = R.dataset.l === "hi"; R.lang = h ? "hi" : "en"; $("#lng").textContent = h ? "English" : "हिन्दी"; $("#lng").lang = h ? "en" : "hi"; $("#th").textContent = R.dataset.theme === "dark" ? "Light" : "Dark"; };
const again = () => { face(); if ($("#cv") && $(".hero") && D) map($("#cv"), EX, analyse(EX), { still: true, foot: true }); };
$("#lng").onclick = () => { R.dataset.l = R.dataset.l === "hi" ? "en" : "hi"; try { localStorage.setItem("pfa-lang", R.dataset.l); } catch (e) { /* private window */ } again(); };
$("#th").onclick = () => { R.dataset.theme = R.dataset.theme === "dark" ? "light" : "dark"; try { localStorage.setItem("dm", R.dataset.theme); } catch (e) { /* private window */ } again(); };
addEventListener("resize", () => { if ($(".hero")) again(); });
face();
(async () => {
  M.innerHTML = `<div class="w" style="padding:80px 0"><p>${two("Loading today's openings …", "आज की openings आ रही हैं …")}</p></div>`;
  const [d, o, z] = await Promise.all([read("openings.json"), read("official.json"), read("adzuna.json")]);
  if (!d || !d.rows || !d.rows.length) { M.innerHTML = `<div class="w" style="padding:80px 0"><h2>${two("The openings could not be loaded", "Openings load नहीं हो पाईं")}</h2><p class="lead">${two("Check the internet connection and open the page again.", "Internet देखिए और page दोबारा खोलिए।")}</p></div>`; return; }
  CARDS = o ? o.cards : []; adverts(z); unpack(d); home(); if (document.fonts) document.fonts.ready.then(() => $(".hero") && again());
  fetch("learn.html", { method: "HEAD" }).then(x => { window.LEARN = x.ok; }).catch(() => { });
})();
