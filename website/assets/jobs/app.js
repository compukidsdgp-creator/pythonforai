/* Skill to Job. Everything is worked out in this browser: no answer is stored or sent. The openings come from github.com/compukidsdgp-creator/skill-to-job, checked every night. */
"use strict";
const R = document.documentElement, M = document.getElementById("m"), $ = s => document.querySelector(s);
const esc = t => String(t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const two = (en, hi) => `<span class="en">${en}</span><span class="hi">${hi}</span>`, tw = a => two(esc(a[0]), esc(a[1])), L = a => a[R.dataset.l === "hi" ? 1 : 0];
const RAW = "https://raw.githubusercontent.com/compukidsdgp-creator/skill-to-job/main/", calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
const EMPTY = () => ({ edu: "", exp: "", skills: {}, own: {}, langs: [], acts: [], ints: [], places: [], time: "", done: false, far: 0 });
/* the answers live in this tab only and are gone when it is closed, because many students share a phone or a school computer */
let A = EMPTY(); try { A = { ...A, ...JSON.parse(sessionStorage.getItem("pfa-stj") || "{}") }; } catch (e) { /* private window */ }
const keep = () => { try { sessionStorage.setItem("pfa-stj", JSON.stringify(A)); } catch (e) { /* private window */ } };
let D = null, AD = [], LES = [], GUIDES = [], step = 0, stop = null;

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
  D.ask = {}; for (const j of D.jobs) for (const k of j.k) if (counts(k, j.s)) D.ask[k] = (D.ask[k] || 0) + 1;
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
/* the visitor's own words count when they stand in the title of the job */
const ownIn = (j, a) => Object.keys(a.own || {}).filter(w => new RegExp("(^|[^\\p{L}\\p{N}])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "($|[^\\p{L}\\p{N}])", "iu").test(j.t));
function rate(j, a, h) {
  const ask = j.k.filter(k => counts(k, j.s)), hard = ask.filter(k => !isSoft(k)), soft = ask.filter(isSoft);
  const have = ask.filter(k => h[k]), miss = hard.filter(k => !h[k]), full = hard.length + .35 * soft.length;
  const cover = hard.length ? (hard.reduce((s, k) => s + (h[k] || 0), 0) + .35 * soft.reduce((s, k) => s + (h[k] || 0), 0)) / full : .4 + .06 * Math.min(4, soft.filter(k => h[k]).length);
  const lang = j.k.filter(k => W.langs[k] && !a.langs.includes(k)), days = j.d ? (Date.now() - Date.parse(j.d)) / 864e5 : null;
  const score = 58 * cover + (a.ints.includes(j.s) ? 24 : a.ints.length ? 4 : 14) + (+a.exp === 0 ? [26, 7, 6, 0, 0] : +a.exp < 9 ? [6, 7, 10, 9, 0] : [0, 6, 4, 9, 10])[j.l] + (days === null ? 3 : days < 30 ? 8 : days < 90 ? 4 : -6) - 14 * lang.length, mine = ownIn(j, a);
  return { j, score: score + 12 * mine.length, cover, have, miss, lang, days, mine };
}
/* how well every sector fits, for any set of skills: the animation calls it once for each skill that is added */
function sectorsOf(h, a, byS) {
  return Object.keys(W.sectors).map(s => {
    const n = D.need[s], add = l => l.reduce((x, y) => x + y[1], 0), fit = Math.min(1, n.reduce((x, [k, w]) => x + w * (h[k] || 0), 0) / add(n.slice(0, 5)));
    const wish = a.ints.includes(s) ? 1 : 0, score = Math.round(100 * Math.min(1, .64 * fit ** .8 + .28 * wish + .08 * Math.min(1, (byS[s] || 0) / 15)) * (byS[s] || wish || a.edu === "school" ? 1 : .6));
    return { s, fit, wish, score, n: byS[s] || 0, part: Math.round(100 * add(n.filter(([k]) => h[k])) / add(n)), have: n.filter(([k]) => h[k]).map(x => x[0]), miss: n.filter(([k]) => !h[k]).map(x => x[0]) };
  }).sort((x, y) => y.score - x.score || y.n - x.n);
}
function analyse(a) {
  const h = profile(a), open = D.jobs.filter(j => allowed(j, a) && near(j, a)), byS = {};
  for (const j of open) byS[j.s] = (byS[j.s] || 0) + 1;
  const sectors = sectorsOf(h, a, byS);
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
  return { h, open, byS, sectors, top, jobs, ads, next, wide: wide.length };
}

/* ---- the skill map: the real calculation, one skill after the other */
function film(cv, a, r, ui) {
  const x = cv.getContext("2d"), css = n => getComputedStyle(R).getPropertyValue(n).trim(), school = a.edu === "school";
  const acts = a.acts.flatMap(k => W.acts[k][2]), mine = [...new Set([...Object.keys(a.skills).sort((p, q) => a.skills[q] - a.skills[p]).slice(0, 6), ...acts])].slice(0, 8);
  const gaps = r.next.slice(0, 2), secs = Object.keys(W.sectors), best = r.top.map(q => q.s), nm = (k, i) => W.skills[k][i].replace(/ \(.*/, "");
  const cos = {}; if (!school) for (const q of r.jobs) if (best.includes(q.j.s)) (cos[q.j.co] = cos[q.j.co] || new Set()).add(q.j.s);
  const names = Object.keys(cos).slice(0, 7);
  /* the scores after 0, 1, 2 ... skills */
  const h = {}, runs = [sectorsOf({}, a, r.byS)];
  for (const k of mine) { h[k] = r.h[k]; runs.push(sectorsOf(h, a, r.byS)); }
  const score = (i, s) => (i >= mine.length ? r.sectors : runs[i]).find(q => q.s === s).score, one = mine.length > 6 ? .8 : 1;
  const t1 = .5, t2 = t1 + one * mine.length, t3 = t2 + 1.5, t4 = t3 + (names.length ? 2 : .8), end = t4 + (gaps.length ? 2.2 * gaps.length : .6);
  const io = v => { v = Math.max(0, Math.min(1, v)); return v < .5 ? 4 * v * v * v : 1 - (-2 * v + 2) ** 3 / 2; };
  const said = p => {
    if (p < t2 && mine.length) {
      const i = Math.max(0, Math.min(mine.length - 1, Math.floor((p - t1) / one))), k = mine[i], w = l => (i ? nm(mine[i - 1], l) + " + " : "") + nm(k, l);
      const up = secs.map(s => [s, score(i + 1, s) - score(i, s), score(i + 1, s)]).filter(q => q[1] > 0).sort((p, q) => best.includes(q[0]) - best.includes(p[0]) || q[1] - p[1] || q[2] - p[2])[0];
      return up ? [`${w(0)}: ${W.sectors[up[0]][0]} rises to ${up[2]}`, `${w(1)}: ${W.sectors[up[0]][1]} अब ${up[2]}`] : [`${w(0)}: useful in many sectors`, `${w(1)}: कई sectors में काम का`];
    }
    if (p < t3) return [`${best.length > 1 ? "These fit you best" : "This fits you best"}: ${best.map(s => W.sectors[s][0]).join("; ")}`, `आपके लिए सबसे अच्छे: ${best.map(s => W.sectors[s][1]).join("; ")}`];
    if (p < t4) return school ? ["Now you know the direction", "अब दिशा साफ़ है"] : r.open.length ? [`${num(r.open.length)} openings allow your level and place`, `${num(r.open.length)} openings आपके level और जगह के लिए खुली हैं`] : ["No opening for your level and place today, so we look at the way there", "आज आपके level और जगह की कोई opening नहीं, तो रास्ता देखते हैं"];
    const g = gaps[Math.min(gaps.length - 1, Math.floor((p - t4) / 2.2))]; if (!g) return ["Your report is ready", "आपकी report तैयार है"];
    return g.gain && !school ? [`With ${nm(g.k, 0)}, ${g.gain} more opening${g.gain > 1 ? "s" : ""} would fit you`, `${nm(g.k, 1)} के साथ ${g.gain} और openings आपके लायक़`] : g.asked >= .05 * r.wide && g.asked > 1 ? [`Your next skill: ${nm(g.k, 0)}, asked in ${g.asked} of ${r.wide} openings of your sectors`, `अगला हुनर: ${nm(g.k, 1)}, आपके sectors की ${r.wide} में से ${g.asked} openings में`] : [`Your next skill: ${nm(g.k, 0)}`, `अगला हुनर: ${nm(g.k, 1)}`];
  };
  let pos = ui && !calm ? 0 : end, on = !!(ui && !calm), speed = 1, last = 0, dead = false, told = "";
  function draw(clock) {
    const d = Math.min(2, devicePixelRatio || 1), w = cv.clientWidth, H = cv.clientHeight, slim = w < 660, fs = slim ? 12.5 : 15.5, li = R.dataset.l === "hi" ? 1 : 0; if (!w || !H) return;
    if (cv.width !== Math.round(w * d) || cv.height !== Math.round(H * d)) { cv.width = Math.round(w * d); cv.height = Math.round(H * d); }
    x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, w, H); x.textBaseline = "middle"; x.lineCap = "round";
    const ink = css("--ink"), soft = css("--soft"), act = css("--act"), ok = css("--ok"), blue = css("--new"), back = css("--map"), F = 'Inter,"Noto Sans Devanagari",sans-serif', left = [...mine, ...gaps.map(g => g.k)];
    const y = (i, n) => 24 + (H - 48) * (n === 1 ? .5 : i / (n - 1)), X = [slim ? w * .29 : w * .25, slim ? w * .43 : w * .5, slim ? w * .78 : w * .8];
    const fit = (t, px) => { while (x.measureText(t).width > px && t.length > 4) t = t.slice(0, -2).trimEnd() + "…"; return t; };
    const p = i => io((pos - t1 - i * one) / (one * .8)), f2 = io((pos - t2) / 1.2), p3 = io((pos - t3) / 1.4), g4 = i => io((pos - t4 - i * 2.2) / .9);
    const line = (x0, y0, x1, y1, q, c, lw, al, dash) => {
      if (q <= 0 || al <= .01) return;
      x.globalAlpha = al; x.strokeStyle = c; x.lineWidth = lw; x.setLineDash(dash || []); x.beginPath(); x.moveTo(x0, y0); const m = (x0 + x1) / 2;
      for (let i = 1; i <= 26; i++) { const u = i / 26 * q, v = 1 - u; x.lineTo(v ** 3 * x0 + 3 * v * v * u * m + 3 * v * u * u * m + u ** 3 * x1, v ** 3 * y0 + 3 * v * v * u * y0 + 3 * v * u * u * y1 + u ** 3 * y1); }
      x.stroke(); x.setLineDash([]); x.globalAlpha = 1;
    };
    const dot = (px, py, rad, c, al) => { x.globalAlpha = al; x.fillStyle = c; x.beginPath(); x.arc(px, py, rad, 0, 7); x.fill(); x.globalAlpha = 1; };
    const text = (t, px, py, c, al, weight, size, side) => { x.globalAlpha = al; x.fillStyle = c; x.font = `${weight} ${size}px ${F}`; x.textAlign = side; x.fillText(t, px, py); x.globalAlpha = 1; };
    secs.forEach((s, i) => mine.forEach((k, n) => { const need = D.need[s].find(z => z[0] === k), b = best.includes(s); if (need) line(X[0], y(n, left.length), X[1], y(i, secs.length), p(n), b ? act : soft, 1 + 4.2 * r.h[k] * Math.min(1, need[1]), b ? .5 + .4 * f2 : .3 * (1 - .8 * f2), !a.skills[k] ? [2, 7] : null); }));
    names.forEach((c, n) => secs.forEach((s, i) => { if (cos[c].has(s)) line(X[1], y(i, secs.length), X[2], y(n, names.length), p3, ok, 2.4, .8); }));
    gaps.forEach((g, n) => {
      const beat = on ? .7 + .3 * Math.sin((clock || 0) / 230) : 1, py = y(mine.length + n, left.length);
      best.forEach(s => { if (D.need[s].some(z => z[0] === g.k)) line(X[0], py, X[1], y(secs.indexOf(s), secs.length), g4(n), blue, 2.6, .85 * beat, [9, 8]); });
      dot(X[0], py, 7 + 5 * g4(n) * beat, blue, .18 + .82 * g4(n));
    });
    left.forEach((k, n) => {
      const gap = n >= mine.length, q = gap ? g4(n - mine.length) : p(n), py = y(n, left.length); x.font = `650 ${fs}px ${F}`;
      if (!gap) dot(X[0], py, 4 + 6 * r.h[k] * q, act, .4 + .6 * q);
      text(fit(nm(k, li), X[0] - 18), X[0] - 15, py, gap ? blue : ink, gap ? .25 + .75 * q : .5 + .5 * q, 650, fs, "right");
    });
    const now = Math.max(0, Math.min(mine.length, (pos - t1) / one)), i0 = Math.floor(now), u = io((now - i0) / .8);
    secs.forEach((s, i) => {
      const b = best.includes(s), py = y(i, secs.length), al = b ? 1 : 1 - (slim ? .8 : .62) * f2, sc = score(i0, s) + (score(Math.min(mine.length, i0 + 1), s) - score(i0, s)) * u, rad = 3.5 + sc / 100 * (slim ? 11 : 14) + (b ? 3 * f2 : 0);
      dot(X[1], py, rad, b ? act : soft, al); if (b && f2 > .5) text(String(Math.round(sc)), X[1], py + .5, css("--onact"), 1, 800, slim ? 10 : 11.5, "center");
      const size = (slim ? 11.5 : 14) + (b ? f2 : 0); x.font = `${b ? 750 : 500} ${size}px ${F}`;
      const t = fit(slim ? W.sectors[s][li].split(/,| and | और /)[0] : W.sectors[s][li], X[2] - X[1] - 40), tw = x.measureText(t).width; x.globalAlpha = al * .8; x.fillStyle = back; x.fillRect(X[1] + rad + 4, py - 9, tw + 8, 18);
      text(t, X[1] + rad + 8, py, b ? ink : soft, al, b ? 750 : 500, size, "left");
    });
    names.forEach((c, n) => { const py = y(n, names.length); dot(X[2], py, 6, ok, p3); x.font = `650 ${fs}px ${F}`; text(fit(c, w - X[2] - 20), X[2] + 13, py, ink, p3, 650, fs, "left"); });
    if (ui) { const t = said(Math.max(t1, Math.min(end, pos))), key = t[0]; if (key !== told) { told = key; ui.say(t); } ui.bar(pos / end); }
  }
  const loop = c => { if (dead || !cv.isConnected) return; if (on) { pos = Math.min(end, pos + Math.max(0, Math.min(.1, (c - last) / 1000)) * speed); if (pos >= end) { on = false; ui.state(false, true); } } last = c; draw(c); if (on) requestAnimationFrame(loop); };
  const go = () => { last = performance.now(); requestAnimationFrame(loop); };
  draw(); if (ui) { ui.state(on, !on); if (on) go(); }
  return { draw, stop: () => { dead = true; }, toggle: () => { if (!on && pos >= end) pos = 0; on = !on; ui.state(on, false); if (on) go(); }, again: () => { pos = 0; const was = on; on = true; ui.state(true, false); if (!was) go(); }, speed: v => { speed = v; } };
}

/* ---- pages */
const num = n => n.toLocaleString("en-IN");
const ago = () => { const m = Math.max(1, Math.round((Date.now() - Date.parse(D.checked)) / 6e4)), h = Math.round(m / 60), d = Math.round(h / 24); return m < 60 ? [`${m} minute${m > 1 ? "s" : ""} ago`, `${m} मिनट पहले`] : h < 48 ? [`${h} hour${h > 1 ? "s" : ""} ago`, `${h} घंटे पहले`] : [`${d} days ago`, `${d} दिन पहले`]; };
const EX = { edu: "college", exp: "0", own: {}, skills: { excel: 2, sql: 1, customer: 2, writing: 1 }, langs: ["l_en", "l_hi"], acts: ["debate", "event"], ints: ["data", "support"], places: [], time: "10" };
function home() {
  M.innerHTML = `<div class="w"><div class="hero"><div><h1>${two("Your skills already fit a job. Find out which one.", "आपके हुनर किसी काम के लायक़ हैं। जानिए, किस काम के।")}</h1><p class="lead">${two("Answer eight short questions. You get the sectors that fit you, real openings with the link of the employer, and the one skill to learn next.", "आठ छोटे सवालों के जवाब दीजिए। पाइए अपने लायक़ sectors, असली openings employer के link के साथ, और अगला सीखने लायक़ हुनर।")}</p><button class="btn" id="go">${two("Start, it takes 3 minutes", "शुरू कीजिए, 3 मिनट लगेंगे")}</button>${A.done ? ` <button class="btn q" id="lr">${two("My last result", "मेरा पिछला result")}</button>` : ""}<p class="small" style="margin-top:18px">${two("Free. No login. Your answers never leave this device.", "Free। कोई login नहीं। आपके जवाब इसी device पर रहते हैं।")}</p></div>
  <div class="map"><canvas id="cv" role="img" aria-label="Example: skills connected to sectors and companies"></canvas><p>${two("An example, drawn from today's openings: a student with Excel, some SQL and good speech.", "एक उदाहरण, आज की openings से: Excel, थोड़ा SQL और अच्छी बातचीत वाला student।")}</p></div></div>
  <div class="how"><div><h3>${two(`${num(D.jobs.length)} openings at ${D.companies.length} companies`, `${D.companies.length} कंपनियों में ${num(D.jobs.length)} openings`)}</h3><p>${two(`Read from the companies' own career pages, last checked ${ago()[0]} and again every night. The list grows every week.`, `कंपनियों के अपने career pages से, आख़िरी जाँच ${ago()[1]}, और हर रात फिर। सूची हर हफ़्ते बढ़ती है।`)}</p></div><div><h3>${two("You see why", "वजह भी दिखती है")}</h3><p>${two("Every match names what you have and what is missing. No hidden score.", "हर match में लिखा होता है कि आपके पास क्या है और क्या कमी है। कुछ छिपा नहीं।")}</p></div><div><h3>${two("Not only private jobs", "सिर्फ़ private नौकरी नहीं")}</h3><p>${two("Government exams, apprenticeships and internships stand in your report too, with official links.", "सरकारी परीक्षाएँ, apprenticeship और internship भी report में हैं, official links के साथ।")}</p></div></div></div>`;
  $("#go").onclick = () => { step = 0; quiz(); }; if ($("#lr")) $("#lr").onclick = () => { report(analyse(A)); scrollTo(0, 0); }; film($("#cv"), EX, analyse(EX));
}
const chip = (k, a, on) => `<button class="chip" data-k="${esc(k)}" aria-pressed="${on}">${tw(a)}</button>`;
const STEPS = [
  { h: ["Where are you now?", "आप अभी कहाँ हैं?"], p: ["Choose one.", "एक चुनिए।"], one: "edu", o: () => W.edu },
  { h: ["How much job experience do you have?", "Job का कितना अनुभव है?"], p: ["Internships count too.", "Internship भी गिनिए।"], one: "exp", o: () => W.exp, skip: () => A.edu === "school" },
  { h: ["What can you do?", "आपको क्या आता है?"], p: ["Tap a skill, then choose how well you know it. Honest answers give a better result.", "हुनर पर tap कीजिए, फिर चुनिए कितना आता है। सच्चे जवाब से result बेहतर होगा।"], skills: 1 },
  { h: ["Which languages do you speak?", "कौन-सी भाषाएँ बोलते हैं?"], p: ["Some jobs need exactly your language.", "कुछ jobs को ठीक आपकी भाषा चाहिए।"], many: "langs", o: () => W.langs, why: ["If a job names a language that you do not speak, it goes down in your list, and we say so.", "किसी job में ऐसी भाषा लिखी हो जो आप नहीं बोलते, तो वह सूची में नीचे जाती है, और हम बता देते हैं।"] },
  { h: ["What have you done besides studies?", "पढ़ाई के अलावा क्या किया है?"], p: ["Employers read these as proof of soft skills.", "Employers इन्हें आपके गुणों का सबूत मानते हैं।"], many: "acts", o: () => W.acts, free: 1, why: ["A team captain has shown leadership, a debater clear speech. We count such activities as communication, teamwork, leadership, planning or problem solving, and give you a sentence for the interview.", "Team captain ने leadership दिखाई है, debate करने वाले ने साफ़ बोलना। हम activities को communication, teamwork, leadership, planning या problem solving गिनते हैं, और interview के लिए एक वाक्य देते हैं।"] },
  { h: ["What would you like to try?", "क्या करके देखना चाहेंगे?"], p: ["Choose up to three, or leave it open.", "तीन तक चुनिए, या खुला छोड़ दीजिए।"], many: "ints", max: 3, o: () => W.sectors, free: 1 },
  { h: ["Where do you want to work?", "कहाँ काम करना चाहते हैं?"], p: ["Choose nothing if the place does not matter.", "जगह से फ़र्क़ नहीं पड़ता, तो कुछ मत चुनिए।"], many: "places", free: 1, skip: () => A.edu === "school", o: () => Object.fromEntries(D.cities.map(c => [c, D.jobs.filter(j => j.c.includes(c)).length]).filter(x => x[1] || AD.some(j => j.c.includes(x[0]))).sort((x, y) => (y[0] === "Remote") - (x[0] === "Remote") || y[1] - x[1]).map(([c]) => [c, c === "Remote" ? ["From home", "घर से"] : [c, c]])) },
  { h: ["How much time can you give to learning?", "सीखने के लिए कितना समय है?"], p: ["Your 30-day plan uses this.", "आपका 30 दिन का plan इसी से बनेगा।"], one: "time", o: () => W.time, why: ["With 5 hours a week your plan has one skill, with 20 hours more lessons and a third skill. It does not change your fit.", "हफ़्ते में 5 घंटे हों तो plan में एक हुनर रहता है, 20 घंटे हों तो ज़्यादा lessons और तीसरा हुनर भी। इससे आपका fit नहीं बदलता।"] }];
const LEVEL = [["None", "नहीं"], ["Basic", "बुनियादी"], ["Comfortable", "आराम से"], ["Strong", "मज़बूत"]];
/* one skill: a chip while it is not chosen, a card with four levels when it is */
function skill(k, n, mine) {
  const nm = mine ? esc(k) : tw(W.skills[k]);
  if (!n) return `<button class="chip" data-add="${esc(k)}">${nm}</button>`;
  const note = mine ? two("We look for this word in the job titles.", "हम यह शब्द job titles में ढूँढते हैं।") : D.ask[k] ? two(`${num(D.ask[k])} openings ask for it today`, `आज ${num(D.ask[k])} openings यह माँगती हैं`) : two("Rarely named in today's openings", "आज की openings में कम लिखा है");
  return `<fieldset class="sk" data-sk="${esc(k)}"${mine ? " data-own" : ""}><legend>${nm}</legend><div class="seg">${LEVEL.map((l, i) => `<label><input type="radio" name="s-${esc(k)}" value="${i}"${i === n ? " checked" : ""}><span>${tw(l)}</span></label>`).join("")}</div><small>${note}</small></fieldset>`;
}
const OFTEN = ["excel", "typing", "office", "python", "sql", "accounts", "gst", "writing", "customer", "sales", "design", "git"], short = (k, i) => esc(W.skills[k][i].replace(/ \(.*/, ""));
function skillsBody() {
  const own = Object.keys(A.own), group = ([g, l]) => {
    const rest = l.filter(k => !OFTEN.includes(k)); if (!rest.length) return "";
    return `<details class="gr"${rest.some(k => A.skills[k]) ? " open" : ""} data-g="${esc(g[0])}"><summary>${tw(g)} <span>${two(rest.slice(0, 3).map(k => short(k, 0)).join(", "), rest.slice(0, 3).map(k => short(k, 1)).join(", "))}${rest.length > 3 ? " …" : ""}</span></summary><div class="chips">${rest.map(k => skill(k, A.skills[k])).join("")}</div></details>`;
  };
  return `<p class="grp">${two("Often asked", "अक्सर माँगे जाते हैं")}</p><div class="chips">${OFTEN.map(k => skill(k, A.skills[k])).join("")}</div>${W.groups.map(group).join("")}${own.length ? `<div class="chips" style="margin-top:14px">${own.map(k => skill(k, A.own[k], true)).join("")}</div>` : ""}
  <form class="add" id="ad"><label for="nw">${two("Another skill", "कोई और हुनर")}</label><div><input id="nw" maxlength="28" autocomplete="off" list="sl"><button class="btn q">${two("Add", "जोड़िए")}</button></div><datalist id="sl">${Object.keys(W.skills).filter(k => !W.soft.includes(k)).map(k => `<option value="${esc(L(W.skills[k]))}">`).join("")}</datalist><p class="small" id="am" role="status"></p></form>`;
}
/* "MS Excel", "tally" or "photoshop" become a skill that we know; everything else stays the visitor's own word */
const ALSO = { "ms excel": "excel", "microsoft excel": "excel", spreadsheet: "excel", tally: "accounts", bookkeeping: "accounts", powerpoint: "office", "ms office": "office", "ms word": "office", word: "office", "data entry": "typing", typing: "typing", photoshop: "design", figma: "design", canva: "design", coreldraw: "design", html: "web", css: "web", "c++": "cpp", c: "cpp", "node.js": "javascript", js: "javascript", typescript: "javascript", android: "mobile", flutter: "mobile", kotlin: "mobile", aws: "cloud", azure: "cloud", github: "git", "power bi": "bi", tableau: "bi", seo: "marketing", "google ads": "marketing", instagram: "social", "machine learning": "ml", ai: "ml", chatgpt: "ml", autocad: "cad", solidworks: "cad", arduino: "electronics", tuition: "teaching", teaching: "teaching", recruitment: "hr", "english writing": "writing", "content writing": "writing", gst: "gst", mysql: "sql", networking: "network" };
const known = t => { const q = t.toLowerCase(); return ALSO[q] || Object.keys(W.skills).find(k => W.skills[k].slice(0, 2).some(n => n.toLowerCase() === q)); };
function quiz(focus) {
  const s = STEPS[step], ok = () => s.free || (s.one ? A[s.one] !== "" : s.skills ? Object.keys(A.skills).length > 0 : A[s.many].length > 0);
  A.far = Math.max(A.far, step); keep();
  const body = s.skills ? skillsBody() : `<div class="chips">${Object.entries(s.o()).map(([k, a]) => chip(k, a, s.one ? A[s.one] === k : A[s.many].includes(k))).join("")}</div>`;
  M.innerHTML = `<div class="w" id="quiz"><nav class="prog" aria-label="${L(["Questions", "सवाल"])}">${STEPS.map((q, i) => `<button class="${i <= step ? "on" : ""}" data-go="${i}"${i > A.far || q.skip && q.skip() ? " disabled" : ""}${i === step ? ' aria-current="step"' : ""} aria-label="${i + 1}: ${esc(L(q.h))}"><i></i></button>`).join("")}</nav>
  <h2 class="q-h" tabindex="-1">${tw(s.h)}</h2><p class="q-p">${tw(s.p)}</p>${s.why ? `<details class="why"><summary>${two("Why we ask this", "यह क्यों पूछते हैं")}</summary><p>${tw(s.why)}</p></details>` : ""}${body}
  <div class="nav"><button class="btn q" id="bk">${two("Back", "पीछे")}</button>${A.done && step < 7 ? `<button class="btn q" id="fin">${two("Show my result", "मेरा result")}</button>` : ""}<button class="btn" id="nx">${step === 7 ? two("Show my result", "मेरा result दिखाइए") : two("Next", "आगे")}</button></div></div>`;
  const nx = $("#nx"), fin = $("#fin"), show = () => { step < 0 ? home() : step > 7 ? run() : quiz(); scrollTo(0, 0); if ($("h2")) $("h2").focus({ preventScroll: true }); };
  const go = d => { do step += d; while (STEPS[step] && STEPS[step].skip && STEPS[step].skip()); show(); }, state = () => { nx.disabled = !ok(); if (fin) fin.disabled = !ok(); };
  state(); nx.onclick = () => go(1); $("#bk").onclick = () => go(-1); if (fin) fin.onclick = () => { step = 8; show(); };
  M.querySelectorAll("[data-go]").forEach(b => b.onclick = () => { if (ok() || +b.dataset.go < step) { step = +b.dataset.go; show(); } });
  M.querySelectorAll(".chip[data-k]").forEach(b => b.onclick = () => {
    const k = b.dataset.k;
    if (s.one) { A[s.one] = k; M.querySelectorAll(".chip").forEach(c => c.setAttribute("aria-pressed", c === b)); }
    else { const l = A[s.many], i = l.indexOf(k); if (i >= 0) l.splice(i, 1); else if (!s.max || l.length < s.max) l.push(k); b.setAttribute("aria-pressed", l.includes(k)); }
    state(); keep();
  });
  if (!s.skills) return;
  const redo = k => { const o = [...M.querySelectorAll("details.gr")].filter(d => d.open).map(d => d.dataset.g), y = scrollY; quiz(k); M.querySelectorAll("details.gr").forEach(d => { if (o.includes(d.dataset.g)) d.open = true; }); scrollTo(0, y); const f = document.activeElement; if (f && f !== document.body) f.scrollIntoView({ block: "nearest" }); };
  M.querySelectorAll("[data-add]").forEach(b => b.onclick = () => { A.skills[b.dataset.add] = 1; redo(b.dataset.add); });
  M.querySelectorAll(".sk input").forEach(i => i.onchange = () => { const f = i.closest(".sk"), box = "own" in f.dataset ? A.own : A.skills, k = f.dataset.sk; if (+i.value) { box[k] = +i.value; keep(); } else { delete box[k]; redo("+" + k); } });
  $("#ad").onsubmit = e => {
    e.preventDefault(); const t = $("#nw").value.trim().replace(/\s+/g, " "), k = known(t); if (t.length < 2 && !k) return;
    if (k && W.soft.includes(k)) { $("#am").innerHTML = two("We ask about this in the question on activities.", "यह हम activities वाले सवाल में पूछते हैं।"); return; }
    if (k) A.skills[k] = A.skills[k] || 1; else if (Object.keys(A.own).length < 5) A.own[t] = 1; else { $("#am").innerHTML = two("Five own skills are enough.", "पाँच अपने हुनर काफ़ी हैं।"); return; }
    redo(k || t);
  };
  if (focus) { const e = [...M.querySelectorAll(".sk")].find(f => f.dataset.sk === focus), c = [...M.querySelectorAll("[data-add]")].find(b => "+" + b.dataset.add === focus); (e ? e.querySelector("input:checked") : c || $("h2")).focus({ preventScroll: true }); }
}
function run() {
  if (A.edu === "school") A.exp = "0"; A.done = true; keep(); const r = analyse(A);
  M.innerHTML = `<div class="w" id="run"><p id="cap" role="status"></p><div class="map"><canvas id="cv" role="img" aria-label="${esc(L(["Your skills, the sectors they lead to, and what is missing", "आपके हुनर, उनसे जुड़े sectors, और क्या कमी है"]))}"></canvas><div class="bar1"><i id="pb"></i></div></div>
  <p class="legend"><span class="k1">${two("your skill, bigger = stronger", "आपका हुनर, बड़ा = मज़बूत")}</span><span class="k2">${two("from your activities", "आपकी activities से")}</span><span class="k3">${two("still missing", "अभी कमी है")}</span></p>
  <div class="ctl"><button class="btn q" id="pp"></button><button class="btn q" id="rp">${two("Replay", "फिर से")}</button><label>Speed <select id="sp"><option value="0.5">0.5×</option><option value="1">1×</option><option value="1.5">1.5×</option><option value="2">2×</option></select></label></div>
  <div class="ready"><button class="btn" id="sk" hidden>${two("Go to the report", "Report पर जाइए")}</button><button class="txt" id="skip">${two("Skip the animation", "Animation छोड़िए")}</button></div></div>`;
  const end = () => { if (stop) stop.stop(); stop = null; report(r); scrollTo(0, 0); toast(); $("#rep h1").focus({ preventScroll: true }); }, pp = $("#pp"), sp = $("#sp");
  $("#sk").onclick = $("#skip").onclick = end;
  stop = film($("#cv"), A, r, { say: t => { $("#cap").innerHTML = two(esc(t[0]), esc(t[1])); }, bar: v => { $("#pb").style.width = v * 100 + "%"; }, state: (on, over) => { pp.innerHTML = on ? two("Pause", "रोकिए") : two("Play", "चलाइए"); if (over) { $("#sk").hidden = false; $("#skip").hidden = true; } } });
  let v = "1"; try { v = localStorage.getItem("pfa-speed") || "1"; } catch (e) { /* private window */ } sp.value = v; if (!sp.value) sp.value = "1"; stop.speed(+sp.value);
  sp.onchange = () => { stop.speed(+sp.value); try { localStorage.setItem("pfa-speed", sp.value); } catch (e) { /* private window */ } }; pp.onclick = () => stop.toggle(); $("#rp").onclick = () => stop.again();
  try { gtag("event", "skill_to_job_done"); } catch (e) { /* counting is blocked, fine */ }
}
function toast() { const t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); t.innerHTML = two("Your answers never left this device.", "आपके जवाब इस device से बाहर नहीं गए।"); document.body.append(t); setTimeout(() => t.remove(), 4200); }

/* ---- the report */
const names = (l, n = 3) => { const f = i => l.slice(0, n).map(k => esc(W.skills[k][i])); return two(f(0).join(", "), f(1).join(", ")); };
const and = (l, i) => l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + (i ? " और " : " and ") + l[l.length - 1], say = (l, i, n = 3) => esc(and(l.slice(0, n).map(k => W.skills[k][i].replace(/ \(.*/, "")), i));
const old = q => q.days === null ? "" : q.days < 2 ? two("Posted today or yesterday", "आज या कल की") : q.days <= 90 ? two(`Posted ${Math.round(q.days)} days ago`, `${Math.round(q.days)} दिन पुरानी`) : two(`Posted ${Math.round(q.days / 30)} months ago: ask if it is open`, `${Math.round(q.days / 30)} महीने पुरानी: पहले पूछिए`);
let CARDS = [];
/* our own lessons and guides, only those that are really online: read from this website's own lists */
const LESSON = { python: /./, dataeng: /pandas|csv|json|files/, stats: /numpy|pandas|statistic/, bi: /matplotlib|seaborn|chart/, ml: /numpy|pandas/, git: /git/, sql: /sql/, testing: /test|debug|error/ };
const GUIDE = { python: /python/i, excel: /excel/i, web: /html/i, git: /github/i, ml: /ollama|yolo|whisper/i, sql: /sqlite/i };
function lessons(k, n) { let d = {}; try { d = JSON.parse(localStorage.getItem("pfa-learn") || "{}"); } catch (e) { /* private window */ } const l = LESSON[k] ? LES.filter(x => LESSON[k].test(x.slug)) : [], open = l.filter(x => !(d[x.slug] || []).length); return (open.length ? open : l).slice(0, n); }
const guides = (k, n) => GUIDE[k] ? GUIDES.filter(g => (g.tags || []).some(t => GUIDE[k].test(t))).slice(0, n) : [];
const lessonLink = x => `<a href="learn/${esc(x.slug)}.html">${esc(x.name)}</a>`;
/* what the visitor has already done of his plan, kept on this device */
const PKEY = "pfa-stj-plan", marks = () => { try { return JSON.parse(localStorage.getItem(PKEY) || "{}"); } catch (e) { return {}; } };

function jobCard(q, a, ad) {
  const mark = esc((q.j.co.match(/[\p{L}\p{N}]/u) || ["?"])[0].toUpperCase()), hue = [...q.j.co].reduce((x, c) => (x * 31 + c.charCodeAt(0)) % 360, 7), tot = q.have.filter(k => !isSoft(k)).length + q.miss.length, hard = q.have.filter(k => !isSoft(k)).length;
  const why = [[], []], add = (e, h) => { why[0].push(e); why[1].push(h); };
  if (tot) add(tot === 1 ? hard ? "you have the asked skill" : "only one skill is missing" : hard === tot ? `you have ${tot === 2 ? "both" : "all " + tot} asked skills` : `you have ${hard} of ${tot} asked skills`, tot === 1 ? hard ? "माँगा गया हुनर आपके पास है" : "सिर्फ़ एक हुनर की कमी है" : `माँगे गए ${tot} में से ${hard} हुनर आपके पास हैं`); if (q.mine.length) add(`the title has your word "${esc(q.mine[0])}"`, `आपका शब्द "${esc(q.mine[0])}"`); if (a.ints.includes(q.j.s)) add("it is in a sector you want", "आपकी पसंद का sector है"); if (a.places.length && q.j.c.some(c => a.places.includes(c))) add("it is in your place", "आपकी जगह पर है"); if (q.j.l === 0 && +a.exp <= 1) add("it is open to beginners", "beginners के लिए खुली है"); if (!why[0].length) add("it fits your sector and level", "आपके sector और level की है");
  return `<article class="job${ad ? " ad" : ""}"><span class="logo" style="--h:${hue}" aria-hidden="true">${mark}</span><div class="jb"><h3>${esc(q.j.t)}</h3><p>${esc(q.j.co)}, ${q.j.c.length ? esc(q.j.c.slice(0, 3).join(", ")).replace("Remote", two("from home", "घर से")) : two("India", "भारत")}</p>
  <ul class="bd"><li class="${q.j.l ? "" : "go"}">${tw(W.levels[q.j.l])}</li>${q.days === null ? "" : `<li>${old(q)}</li>`}${q.lang.length ? `<li class="mi">${two(`needs ${esc(and(q.lang.map(k => W.langs[k][0]), 0))}`, `${esc(and(q.lang.map(k => W.langs[k][1]), 1))} चाहिए`)}</li>` : ""}</ul>
  ${q.have.length + q.miss.length ? `<ul class="bd">${q.have.slice(0, 4).map(k => `<li class="ha"><b aria-hidden="true">✓</b><span class="vh">${two("you have", "आपके पास है")}: </span>${tw(W.skills[k])}</li>`).join("")}${q.miss.slice(0, 2).map(k => `<li class="mi"><b aria-hidden="true">+</b><span class="vh">${two("missing", "कमी")}: </span>${tw(W.skills[k])}</li>`).join("")}</ul>` : ""}
  <p class="wy">${two(`Why shown: ${and(why[0], 0)}.`, `क्यों दिखी: ${and(why[1], 1)}।`)}</p></div>
  <div class="jl"><a class="btn" target="_blank" rel="noopener nofollow" href="${esc(q.j.u)}">${ad ? two("See the advert", "विज्ञापन देखिए") : two("See it at the company", "कंपनी की site पर देखिए")}</a>${ad ? `<a class="adz" href="https://www.adzuna.in" target="_blank" rel="noopener">by Adzuna</a>` : ""}</div></article>`;
}
const jobList = (l, a, ad) => `<div class="jobs">${l.map(q => jobCard(q, a, ad)).join("")}</div>${l.length > 5 ? `<button class="btn q more5">${two(`Show ${l.length - 5} more`, `${l.length - 5} और दिखाइए`)}</button>` : ""}`;

function planHtml(r, a) {
  const school = a.edu === "school", hours = +a.time, g = r.next.map(q => q.k), all = [...new Set([...g, ...r.top[0].miss, "communication", "project"])], [g1, g2, g3] = all, strong = Object.keys(a.skills).sort((x, y) => a.skills[y] - a.skills[x])[0], id = [g1, g2].join("|"), done = marks()[id] || [];
  const learn = (k, n) => { const l = lessons(k, n), b = guides(k, 2); return `<p>${two(esc(W.skills[k][2]), esc(W.skills[k][3]))}</p>${l.length ? `<p class="ls">${two("Our free animated lessons", "हमारे free animated lessons")}:</p><ul class="ll">${l.map(x => `<li>${lessonLink(x)}</li>`).join("")}</ul>` : k === "python" ? `<p class="ls">${two("Our free animated Python lessons open on this website on 4 January 2027.", "हमारे free animated Python lessons इसी website पर 4 जनवरी 2027 से खुलेंगे।")}</p>` : ""}${b.length ? `<ul class="ll">${b.map(x => `<li><a href="${esc(x.url)}">${esc(x.title)}</a></li>`).join("")}</ul>` : ""}`; };
  const blocks = [["a", two(hours === 5 ? "Day 1 to 21" : "Day 1 to 14", hours === 5 ? "दिन 1 से 21" : "दिन 1 से 14"), tw(W.skills[g1]), learn(g1, { 5: 3, 10: 6, 20: 10 }[hours] || 5)]];
  if (hours !== 5) blocks.push(["b", two("Day 15 to 21", "दिन 15 से 21"), tw(W.skills[g2]), learn(g2, 3)]);
  if (hours === 20 && g3) blocks.push(["c", two("In the evenings", "शाम को"), tw(W.skills[g3]), learn(g3, 2)]);
  blocks.push(["d", two("Day 22 to 26", "दिन 22 से 26"), two("Show it", "दिखाइए"), `<p>${two(`Write one page: what the problem was, what you did, what came out. Put ${esc(W.skills[g1][0])}${strong ? ` and your strongest skill, ${esc(W.skills[strong][0])},` : ""} at the top of your CV with this proof.`, `एक पन्ना लिखिए: समस्या क्या थी, आपने क्या किया, क्या निकला। CV में सबसे ऊपर ${esc(W.skills[g1][1])}${strong ? ` और अपना सबसे मज़बूत हुनर ${esc(W.skills[strong][1])}` : ""} इसी सबूत के साथ रखिए।`)}</p>`]);
  blocks.push(["e", two("Day 27 to 30", "दिन 27 से 30"), school ? two("Talk to people", "लोगों से बात") : two("Apply", "Apply कीजिए"), `<p>${school ? two("Ask two people who work in this sector how their day looks and what they learnt after school.", "इस sector में काम करने वाले दो लोगों से पूछिए कि उनका दिन कैसा होता है और school के बाद उन्होंने क्या सीखा।") : two("Send five careful applications instead of fifty equal ones. Change the first three lines for each company.", "पचास एक-सी applications नहीं, पाँच सोची-समझी भेजिए। हर कंपनी के लिए पहली तीन lines बदलिए।")}</p>`]);
  const n = blocks.filter(b => done.includes(b[0])).length, now = blocks.find(b => !done.includes(b[0]));
  return `<div id="plan" data-id="${esc(id)}"><p class="pg" role="status"><span class="fit"><i style="width:${100 * n / blocks.length}%"></i></span><b>${n === blocks.length ? two("All done. Answer the questions again and compare.", "सब पूरा। अब सवालों के जवाब दोबारा दीजिए और फ़र्क़ देखिए।") : two(`${n} of ${blocks.length} done`, `${blocks.length} में से ${n} पूरे`)}</b></p><ol class="tl">${blocks.map(b => `<li class="${done.includes(b[0]) ? "dn" : b === now ? "now" : ""}"><b class="t">${b[1]}</b><div><h3>${b[2]}</h3>${b[3]}<label class="ck"><input type="checkbox" data-p="${b[0]}"${done.includes(b[0]) ? " checked" : ""}> ${two("Done", "पूरा हुआ")}</label></div></li>`).join("")}</ol></div>`;
}
function wirePlan(r, a) { $("#plan").querySelectorAll("[data-p]").forEach(c => c.onchange = () => { const m = marks(), id = $("#plan").dataset.id, l = new Set(m[id] || []); c.checked ? l.add(c.dataset.p) : l.delete(c.dataset.p); m[id] = [...l]; try { localStorage.setItem(PKEY, JSON.stringify(m)); } catch (e) { /* private window */ } const k = c.dataset.p; $("#plan").outerHTML = planHtml(r, a); wirePlan(r, a); $(`#plan [data-p="${k}"]`).focus({ preventScroll: true }); }); }

function report(r) {
  const a = A, school = a.edu === "school", best = r.top[0], hours = +a.time, g1 = r.next[0] && r.next[0].k, few = r.jobs.length < 4;
  const sec = (id, h, p, body, late) => `<section id="${id}" class="${late ? "late" : ""}"><h2 tabindex="-1">${h}</h2>${p ? `<p class="small">${p}</p>` : ""}${body}</section>`;
  const sectors = r.top.map((q, i) => `<div class="card${i ? "" : " top"}"><h3>${tw(W.sectors[q.s])}</h3><div class="fit" role="img" aria-label="${q.score} / 100"><i style="width:${q.score}%"></i></div><b>${two(`Fit ${q.score} of 100`, `Fit 100 में ${q.score}`)}</b>
    <p>${q.have.length ? two(`Your ${say(q.have, 0)} ${q.have.length > 1 ? "cover" : "covers"} ${q.part}% of the skills these jobs name most.`, `आपके ${say(q.have, 1)} इन jobs में सबसे ज़्यादा माँगे गए हुनर का ${q.part}% पूरा करते हैं।`) : two("This is your wish. You start fresh here, the plan shows how.", "यह आपकी पसंद है। यहाँ नई शुरुआत है, रास्ता plan में है।")}</p>${q.miss.length ? `<p>${two("Still missing", "अभी कमी")}: <span class="gap">${names(q.miss, 2)}</span></p>` : ""}${school ? "" : `<p class="small">${two(`${q.n} opening${q.n === 1 ? "" : "s"} for your level and place`, `आपके level और जगह की ${q.n} openings`)}</p>`}</div>`).join("");
  const nextCards = r.next.map((q, i) => { const l = lessons(q.k, 1)[0], b = guides(q.k, 1)[0]; return `<div class="nx${i ? "" : " top"}"><h3>${tw(W.skills[q.k])}</h3><p>${q.asked ? two(`Asked in ${q.asked} of ${r.wide} openings of your sectors${a.places.length ? " and places" : ""}.`, `आपके sectors${a.places.length ? " और जगहों" : ""} की ${r.wide} में से ${q.asked} openings में माँगा गया।`) : two("A basic skill of your sector.", "आपके sector का बुनियादी हुनर।")}${q.gain && !school ? ` <b>${two(`${q.gain} more would fit you.`, `${q.gain} और आपके लायक़ होंगी।`)}</b>` : ""}</p>${l ? `<a class="btn" href="learn/${esc(l.slug)}.html#programs">${two("Start the free animated lesson", "Free animated lesson शुरू कीजिए")}</a>` : b ? `<a class="btn" href="${esc(b.url)}">${two("Open our free guide", "हमारी free guide खोलिए")}</a>` : `<details><summary>${two("How to learn it", "कैसे सीखें")}</summary><p>${two(esc(W.skills[q.k][2]), esc(W.skills[q.k][3]))}</p>${q.k === "python" ? `<p>${two("Our free animated lessons open here on 4 January 2027.", "हमारे free animated lessons यहाँ 4 जनवरी 2027 से खुलेंगे।")}</p>` : ""}</details>`}</div>`; }).join("");
  const fits = c => (!c.for || c.for.includes(a.edu)) && (!c.s || c.s.some(s => r.top.some(q => q.s === s) || a.ints.includes(s))), card = c => `<div><h3><a href="${esc(c.u)}" target="_blank" rel="noopener">${esc(c.n)}</a></h3><p>${two(esc(c.en), esc(c.hi))}</p></div>`;
  const start = CARDS.filter(c => c.k === "start" && fits(c)), exam = CARDS.filter(c => c.k === "exam" && fits(c)), emp = CARDS.filter(c => c.k === "emp" && c.s.some(s => r.top.some(q => q.s === s)));
  const act = a.acts.map(k => `<li><b>${tw(W.acts[k])}</b>: ${two(esc(W.acts[k][3]), esc(W.acts[k][4]))}</li>`).join(""), warn = `<p class="warn">${two('Never pay for a job, a training or a laptop. <a href="#safe">Signs of a fake offer</a>', 'नौकरी, training या laptop के लिए कभी पैसे मत दीजिए। <a href="#safe">नक़ली offer की पहचान</a>')}</p>`;
  M.innerHTML = `<div class="w" id="rep"><div class="sum"><h1 tabindex="-1">${two(`Look at ${esc(W.sectors[best.s][0])} first.`, `सबसे पहले ${esc(W.sectors[best.s][1])} देखिए।`)}</h1><p class="lead">${best.have.length ? two(`Your ${say(best.have, 0, 2)} ${best.have.length > 1 ? "are" : "is"} asked for there again and again.`, `वहाँ ${say(best.have, 1, 2)} बार-बार माँगे जाते हैं।`) : two("You named this sector as your wish. The plan below shows how to get in.", "यह sector आपकी पसंद है। नीचे का plan वहाँ पहुँचने का रास्ता दिखाता है।")} ${g1 ? two(`The next step with the most effect is ${esc(W.skills[g1][0])}.`, `अगला सबसे असरदार क़दम है ${esc(W.skills[g1][1])}।`) : ""}</p>
  ${school ? "" : `<div class="facts"><div><b>${num(D.jobs.length)}</b><span>${two("openings compared", "openings से तुलना")}</span></div><div><b>${num(r.open.length)}</b><span>${two("for your level and place", "आपके level और जगह की")}</span></div><div><b>${r.jobs.length}</b><span>${two("chosen from them for you", "उनमें से आपके लिए चुनी गईं")}</span></div></div>`}<p class="small ck1">${two(`Openings last checked ${ago()[0]}`, `Openings की आख़िरी जाँच ${ago()[1]}`)}</p></div>
  <nav class="tabs" aria-label="${L(["Parts of the report", "Report के हिस्से"])}">${school ? "" : `<a href="#jobs">${two("Openings", "Openings")}</a>`}<a href="#next">${two("Next skill", "अगला हुनर")}</a><a href="#pl">${two("30-day plan", "30 दिन का plan")}</a><a href="#exams">${two("Exams, training", "परीक्षा, training")}</a><a href="#safe">${two("Stay safe", "सुरक्षा")}</a></nav>
  ${sec("sectors", two(r.top.length > 1 ? "Sectors that fit you" : "The sector that fits you", "आपके लायक़ sector"), "", `<div class="three">${sectors}</div>`)}
  ${school ? "" : sec("jobs", few ? two("Openings for you: few today", "आपके लिए openings: आज कम हैं") : two("Openings you can apply for", "जहाँ आप apply कर सकते हैं"), few ? two(`Company career pages ask mostly for experienced people, and our list is still young. ${r.ads.length ? "So look at the adverts by Adzuna and the official routes too." : "So for you the official routes come first. Look again next week, the list grows."}`, `कंपनियों के career pages ज़्यादातर अनुभवी लोग ढूँढते हैं, और हमारी सूची अभी नई है। ${r.ads.length ? "इसलिए Adzuna के विज्ञापन और official रास्ते भी देखिए।" : "इसलिए आपके लिए official रास्ते पहले आते हैं। अगले हफ़्ते फिर देखिए, सूची बढ़ रही है।"}`) : two("From the companies' own pages. Our choice is not a promise: read the full text at the company.", "कंपनियों के अपने pages से। हमारा चुनाव कोई वादा नहीं है: पूरी जानकारी कंपनी की site पर पढ़िए।"), jobList(r.jobs, a) + warn)}
  ${!school && r.ads.length ? sec("ads", two("More for beginners, from Adzuna", "Beginners के लिए और, Adzuna से"), two("Adverts from many employers and placement agencies. We cannot check each of them.", "कई employers और placement agencies के विज्ञापन। हम हर एक को जाँच नहीं सकते।"), jobList(r.ads, a, true), !few) : ""}
  <button class="btn fullb" id="full">${two("Show the full report", "पूरी report दिखाइए")}</button>
  ${r.next.length ? sec("next", two("One skill away", "बस एक हुनर दूर"), "", `<div class="nxs">${nextCards}</div>`, true) : sec("next", two("One skill away", "बस एक हुनर दूर"), "", `<p>${two("You already have the basic skills of your sectors. Go deeper in the one you like most.", "आपके sectors के बुनियादी हुनर आपके पास हैं। जो सबसे पसंद है, उसमें गहरे जाइए।")}</p>`, true)}
  ${sec("pl", two("Your 30-day plan", "आपका 30 दिन का plan"), two(`Made for about ${hours}${hours === 20 ? " or more" : ""} hours a week. Tick what you have done: it is remembered on this device only.`, `हफ़्ते में क़रीब ${hours} घंटे के हिसाब से। जो पूरा हो, उस पर निशान लगाइए: यह सिर्फ़ इसी device पर याद रहता है।`), planHtml(r, a), true)}
  ${act ? sec("acts", two("What your activities prove", "आपकी activities क्या साबित करती हैं"), two("Say these sentences in an interview, with one example each.", "Interview में ये बातें एक-एक उदाहरण के साथ कहिए।"), `<ul class="safe">${act}</ul>`, true) : ""}
  ${sec("exams", school ? two("After Class 12: official routes", "Class 12 के बाद: official रास्ते") : two("Apprenticeships, internships and government exams", "Apprenticeship, internship और सरकारी परीक्षाएँ"), two("Official portals only. Dates, age limits and fees stand there, please read them on the portal itself.", "सिर्फ़ official portals। तारीख़, उम्र और fees वहीं लिखी हैं, कृपया portal पर ही पढ़िए।"), `<div class="off">${(school ? CARDS.filter(c => c.for && c.for.includes("c12")) : [...start, ...exam]).map(card).join("")}</div>`, true)}
  ${!school && emp.length ? sec("emp", two("Large employers to check yourself", "बड़ी कंपनियाँ, जिन्हें ख़ुद देखिए"), two("We do not read these pages automatically. The links go to their official career pages.", "इन pages को हम अपने-आप नहीं पढ़ते। Links उनके official career pages पर जाते हैं।"), `<div class="emp">${emp.slice(0, 12).map(c => `<a href="${esc(c.u)}" target="_blank" rel="noopener">${esc(c.n)}</a>`).join("")}</div>`, true) : ""}
  ${sec("safe", two("Stay safe", "सुरक्षित रहिए"), "", `<ul class="safe"><li>${two("A real employer never asks for money: not for the application, not for training, not for a laptop.", "असली employer कभी पैसे नहीं माँगता: न application के, न training के, न laptop के।")}</li><li>${two("Never send an OTP, a card number or bank password. Send Aadhaar or PAN copies only after a real offer, and only to the official address.", "OTP, card number या bank password कभी मत भेजिए। Aadhaar या PAN की copy असली offer के बाद ही, और सिर्फ़ official पते पर।")}</li><li>${two("Check that the mail comes from the company's own domain, and call the number on its website.", "देखिए कि mail कंपनी के अपने domain से आया है, और उसकी website वाले number पर बात कीजिए।")}</li><li>${two("Cheated? Call 1930 or report it on cybercrime.gov.in at once.", "धोखा हुआ? तुरंत 1930 पर call कीजिए या cybercrime.gov.in पर बताइए।")}</li></ul>`, true)}
  <section class="end"><button class="btn" id="pr">${two("Save as PDF or print", "PDF बनाइए या print कीजिए")}</button><button class="btn q" id="sc">${two("Make a card to share", "Share करने का card")}</button><button class="btn q" id="ch">${two("Change my answers", "जवाब बदलिए")}</button><button class="btn q" id="an">${two("Watch the animation again", "Animation फिर देखिए")}</button><button class="txt" id="rm">${two("Delete my answers", "मेरे जवाब मिटाइए")}</button><div id="cd"></div></section></div>`;
  const rep = $("#rep"), full = () => rep.classList.add("full");
  $("#full").onclick = () => { full(); $("#next h2").focus(); };
  rep.querySelectorAll('a[href^="#"]').forEach(l => l.onclick = e => { e.preventDefault(); full(); const t = $(l.getAttribute("href")); t.scrollIntoView({ behavior: calm ? "auto" : "smooth" }); t.querySelector("h2").focus({ preventScroll: true }); });
  rep.querySelectorAll(".more5").forEach(b => b.onclick = () => { const l = b.previousElementSibling; l.classList.add("all"); b.remove(); l.children[5].querySelector("a").focus({ preventScroll: true }); });
  wirePlan(r, a); $("#pr").onclick = () => print(); $("#an").onclick = () => { run(); scrollTo(0, 0); }; $("#ch").onclick = () => { step = 0; quiz(); scrollTo(0, 0); };
  $("#rm").onclick = () => { A = EMPTY(); try { sessionStorage.removeItem("pfa-stj"); localStorage.removeItem(PKEY); } catch (e) { /* private window */ } home(); scrollTo(0, 0); };
  $("#sc").onclick = () => shareCard(r);
}

/* a picture without any personal data: sectors, the next skill, the address of this page */
async function shareCard(r) {
  const c = document.createElement("canvas"), x = c.getContext("2d"), hi = R.dataset.l === "hi" ? 1 : 0, F = 'Inter,"Noto Sans Devanagari",sans-serif', U = "https://pythonforai.in/skill-to-job.html"; c.width = c.height = 1080; if (document.fonts) await document.fonts.ready;
  const put = (t, px, py, size, col, wt = 800, max = 920) => { let z = size; do { x.font = `${wt} ${z}px ${F}`; z -= 2; } while (x.measureText(t).width > max && z > 20); x.fillStyle = col; x.fillText(t, px, py); };
  x.fillStyle = "#12203a"; x.fillRect(0, 0, 1080, 1080); put("Python for ", 80, 120, 40, "#edf3fc", 700); const w = x.measureText("Python for ").width; put("AI", 80 + w, 120, 40, "#ffd43b", 700); put(hi ? "मेरे हुनर यहाँ काम आते हैं" : "My skills fit here", 80, 250, 76, "#edf3fc", 850);
  r.top.forEach((q, i) => { const y = 350 + i * 150; put(W.sectors[q.s][hi], 80, y, 46, "#edf3fc", 750); x.fillStyle = "#264069"; x.beginPath(); x.roundRect(80, y + 24, 920, 34, 17); x.fill(); x.fillStyle = i ? "#6adb97" : "#ffd43b"; x.beginPath(); x.roundRect(80, y + 24, Math.max(34, 9.2 * q.score), 34, 17); x.fill(); });
  if (r.next[0]) { put(hi ? "अगला हुनर" : "Next skill", 80, 850, 40, "#b4c3da", 600); put(W.skills[r.next[0].k][hi], 80, 916, 58, "#7db1ff"); } put("pythonforai.in/skill-to-job.html", 80, 1016, 36, "#b4c3da", 600);
  const b = await new Promise(o => c.toBlob(o, "image/png")), u = URL.createObjectURL(b), f = new File([b], "skill-to-job.png", { type: "image/png" }), t = L(["Which job do your skills fit? Free, no login:", "आपके हुनर किस काम के लायक़ हैं? Free, बिना login:"]) + " " + U;
  $("#cd").innerHTML = `<img src="${u}" width="540" height="540" alt="${esc(L(["Your card", "आपका card"]))}: ${esc(r.top.map(q => L(W.sectors[q.s])).join(", "))}"><div class="end"><a class="btn" download="skill-to-job.png" href="${u}">${two("Save the picture", "Picture save कीजिए")}</a><button class="btn q" id="sg">${two("Share", "Share कीजिए")}</button></div>`;
  $("#sg").onclick = async () => { try { if (navigator.canShare && navigator.canShare({ files: [f] })) await navigator.share({ files: [f], text: t }); else if (navigator.share) await navigator.share({ text: t, url: U }); else open("https://wa.me/?text=" + encodeURIComponent(t), "_blank", "noopener"); } catch (e) { /* closed by the visitor */ } }; $("#cd").scrollIntoView({ block: "nearest" });
}

/* ---- language, light, start */
const face = () => { const h = R.dataset.l === "hi"; R.lang = h ? "hi" : "en"; $("#lng").textContent = h ? "English" : "हिन्दी"; $("#lng").lang = h ? "en" : "hi"; $("#th").textContent = R.dataset.theme === "dark" ? "Light" : "Dark"; };
const again = () => { face(); if ($("#cv") && $(".hero") && D) film($("#cv"), EX, analyse(EX)); };
$("#lng").onclick = () => { R.dataset.l = R.dataset.l === "hi" ? "en" : "hi"; try { localStorage.setItem("pfa-lang", R.dataset.l); } catch (e) { /* private window */ } again(); };
$("#th").onclick = () => { R.dataset.theme = R.dataset.theme === "dark" ? "light" : "dark"; try { localStorage.setItem("dm", R.dataset.theme); } catch (e) { /* private window */ } again(); };
addEventListener("resize", () => { if ($(".hero")) again(); });
face();
async function library() {
  const get = async u => { const c = new AbortController(), t = setTimeout(() => c.abort(), 4000); try { const x = await fetch(u, { signal: c.signal }); return x.ok ? await x.text() : ""; } catch (e) { return ""; } finally { clearTimeout(t); } }, [h, b] = await Promise.all([get("learn.html"), get("assets/data/blogs.json")]);
  if (h) LES = [...new DOMParser().parseFromString(h, "text/html").querySelectorAll("li[data-s] a")].map(e => ({ slug: e.parentNode.dataset.s, name: ((e.querySelector(".en") || e).textContent || "").trim() })).filter(x => /^[\w-]+$/.test(x.slug));
  try { GUIDES = JSON.parse(b || "[]").filter(g => /^blog\/[\w-]+\.html$/.test(g.url || "")); } catch (e) { /* no guides yet */ }
}
(async () => {
  M.innerHTML = `<div class="w" style="padding:80px 0"><p>${two("Loading today's openings …", "आज की openings आ रही हैं …")}</p></div>`;
  const [d, o, z] = await Promise.all([read("openings.json"), read("official.json"), read("adzuna.json")]);
  if (!d || !d.rows || !d.rows.length) { M.innerHTML = `<div class="w" style="padding:80px 0"><h2>${two("The openings could not be loaded", "Openings load नहीं हो पाईं")}</h2><p class="lead">${two("Check the internet connection and open the page again.", "Internet देखिए और page दोबारा खोलिए।")}</p></div>`; return; }
  CARDS = o ? o.cards : []; adverts(z); library(); unpack(d); home(); if (document.fonts) document.fonts.ready.then(() => $(".hero") && again());
})();
