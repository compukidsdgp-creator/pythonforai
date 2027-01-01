// Written by Claude with prompt 3 in prompts.txt. It builds the radio dial by itself:
// every <section id="..."> of the page becomes one station.
const sections = [...document.querySelectorAll("section[id]")];
if (sections.length) {
  const first = 88, last = 108, name = s => s.id[0].toUpperCase() + s.id.slice(1);
  const fm = sections.map((s, i) => sections.length === 1 ? 98 : first + (last - first) * i / (sections.length - 1));
  const place = f => 9 + 82 * (f - first) / (last - first) + "%";
  const dial = document.createElement("div");
  dial.className = "dial";
  dial.innerHTML = `<div class="glass"><div class="marks" aria-hidden="true"></div><div class="needle" aria-hidden="true"></div></div>
    <label for="tune">Turn the dial</label><input id="tune" type="range" min="${first}" max="${last}" step="0.1" value="${fm[0]}"><nav aria-label="Stations"></nav>`;
  sections[0].before(dial);
  const marks = dial.querySelector(".marks"), needle = dial.querySelector(".needle"), tune = dial.querySelector("input"), nav = dial.querySelector("nav");
  for (let f = first; f <= last; f++) marks.insertAdjacentHTML("beforeend", `<i style="left:${place(f)}"></i>`);
  sections.forEach((s, i) => {
    const b = document.createElement("b"), button = document.createElement("button");
    b.style.left = place(fm[i]);
    b.textContent = button.textContent = name(s);
    marks.append(b);
    button.type = "button";
    button.onclick = () => turn(fm[i]);
    nav.append(button);
  });
  function show() {
    const now = +tune.value, near = fm.reduce((best, f, i) => Math.abs(f - now) < Math.abs(fm[best] - now) ? i : best, 0);
    const far = sections.length < 2 ? 0 : Math.min(1, Math.abs(fm[near] - now) / ((fm[1] - fm[0]) / 2));      // 0 = on the station, 1 = in the middle between two
    needle.style.left = place(now);
    sections.forEach((s, i) => {
      s.hidden = i !== near;
      s.style.filter = i === near && far > .12 ? `blur(${far * 9}px)` : "none";
      s.style.opacity = i === near ? 1 - far * .6 : 1;
      nav.children[i].setAttribute("aria-current", i === near && far <= .12);
    });
  }
  let run;
  function turn(goal) {
    cancelAnimationFrame(run);
    const from = +tune.value, start = performance.now(), ms = matchMedia("(prefers-reduced-motion: reduce)").matches ? 1 : 900;
    (function step(t) {
      const u = Math.min(1, Math.max(0, (t - start) / ms)), e = 1 - (1 - u) ** 3;
      tune.value = from + (goal - from) * e;
      show();
      if (u < 1) run = requestAnimationFrame(step);
    })(start);
  }
  tune.oninput = () => { cancelAnimationFrame(run); show(); };
  show();
}
