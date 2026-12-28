// Without this file the page still works: all sections stand below each other.
const sections = [...document.querySelectorAll("section[data-fm]")];
const tune = document.getElementById("tune"), needle = document.getElementById("needle");
const marks = document.getElementById("marks"), stations = document.getElementById("stations");
const LOW = 85, HIGH = 111;                                // the same numbers as min and max in index.html
const place = fm => (fm - LOW) / (HIGH - LOW) * 100 + "%";

for (let fm = LOW; fm <= HIGH; fm++) {
  const line = document.createElement("i");
  line.style.left = place(fm);
  marks.append(line);
}
sections.forEach(section => {
  const fm = Number(section.dataset.fm);
  const name = document.createElement("b"), small = document.createElement("small");
  name.style.left = place(fm);
  name.textContent = fm;
  small.textContent = section.dataset.name;
  name.append(small);
  marks.append(name);
  const button = document.createElement("button");
  button.textContent = section.dataset.name;
  button.onclick = () => { tune.value = fm; show(); };
  stations.append(button);
});

function show() {
  const fm = Number(tune.value);
  const near = sections.reduce((a, b) => Math.abs(a.dataset.fm - fm) <= Math.abs(b.dataset.fm - fm) ? a : b);
  const away = Math.abs(near.dataset.fm - fm);              // the further from a station, the more noise
  needle.style.left = place(fm);
  tune.setAttribute("aria-valuetext", `${fm} FM, ${near.dataset.name}`);
  sections.forEach((section, i) => {
    section.classList.toggle("on", section === near);
    stations.children[i].setAttribute("aria-current", section === near);
  });
  near.style.setProperty("--noise", Math.min(9, Math.max(0, away - 0.4) * 5) + "px");
  near.style.setProperty("--clear", Math.max(0.35, 1 - Math.max(0, away - 0.4) * 0.35));
}

document.body.classList.add("tuned");
tune.addEventListener("input", show);
show();
