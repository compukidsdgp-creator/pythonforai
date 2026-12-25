// Long-video engine: a deterministic timeline. window.seek(t) draws the frame for time t (seconds) and returns
// {anim, sig}: anim = something is moving; sig = a signature of the static state (frames with the same sig and no
// motion are identical, so the renderer reuses the last screenshot).
//
// An element with data-s="k" starts when narration line k of its scene starts (+ data-d seconds). data-w="words"
// starts it instead when those words are spoken: at their share of the line's characters through the clip, which is
// close enough for a highlight to land on the spoken number. data-until="k" fades it out when line k starts.
// Effects (data-fx): fade (default) · type · grow · draw · pop · pulse · mark (highlighter sweep, element stays
// visible) · zoom (scales the element up to data-z, back down at data-until) · count (3-2-1 countdown ring) ·
// glow (a correct answer turns green and glows).
(function () {
  const TL = window.__TL;                         // {scenes:[{id,start,end,steps,lens,texts}], fade}
  const FADE = TL.fade || 0.45;
  const DUR = {type: 1.4, grow: 0.9, mark: 0.7, zoom: 0.9, count: 3, glow: 0.6};
  const scenes = TL.scenes.map(s => Object.assign({}, s, {el: document.querySelector(`[data-scene="${s.id}"]`)}));
  const clamp = (x) => Math.max(0, Math.min(1, x));
  const ease = (x) => 1 - Math.pow(1 - x, 3);
  const inout = (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  scenes.forEach(s => {
    s.items = [...s.el.querySelectorAll("[data-s]")].map(el => {
      const fx = el.dataset.fx || "fade", k = Math.min(+el.dataset.s, s.steps.length - 1);
      let at = s.steps[k] + (+el.dataset.d || 0);
      if (el.dataset.w) {
        const text = (s.texts || [])[k] || "", i = text.indexOf(el.dataset.w);
        if (i < 0) console.warn(`[engine] ${s.id}: "${el.dataset.w}" not in line ${k}`);
        else at += (s.lens || [])[k] * i / Math.max(1, text.length);
      }
      return {el, at, fx, dur: +(el.dataset.dur || DUR[fx] || 0.5), z: +(el.dataset.z || 1.35),
        until: el.dataset.until !== undefined ? s.steps[Math.min(+el.dataset.until, s.steps.length - 1)] : null,
        text: fx === "type" ? el.textContent : null};
    });
  });
  // Live elements (Python for AI addition): data-live="name" calls window.LIVE[name](el, localT, scene) on every frame
  // while its scene is on screen, for continuous camera moves and 3D motion that the step effects cannot express.
  scenes.forEach(s => { s.live = [...s.el.querySelectorAll("[data-live]")]; });
  // Every moment something new appears — the renderer checks that the screen is never still for too long.
  window.__events = () => scenes.flatMap(s => [s.start, ...s.items.map(it => it.at)]).sort((a, b) => a - b);
  window.seek = function (t) {
    let anim = false, sig = [];
    scenes.forEach((s, i) => {
      const fadeIn = i === 0 ? 1 : clamp((t - s.start) / FADE);
      const fadeOut = i === scenes.length - 1 ? 1 : 1 - clamp((t - s.end) / FADE);
      const vis = t >= s.start - 0.001 && t < s.end + FADE ? Math.min(fadeIn, fadeOut) : 0;
      s.el.style.opacity = vis;
      s.el.style.display = vis > 0 ? (s.el.dataset.display || "flex") : "none";
      if (vis > 0 && vis < 1) anim = true;
      if (vis <= 0) return;
      sig.push(s.id);
      if (s.live.length && window.LIVE) {
        anim = true;
        const rel = Object.assign({}, s, {steps: s.steps.map(x => x - s.start), dur: s.end - s.start});
        s.live.forEach(el => { const f = window.LIVE[el.dataset.live]; if (f) f(el, t - s.start, rel); });
      }
      s.items.forEach(it => {
        let p = clamp((t - it.at) / it.dur);
        let gone = 0;
        if (it.until !== null) {
          gone = clamp((t - it.until) / (it.fx === "zoom" ? it.dur : 0.35));
          if (gone > 0 && gone < 1) anim = true;
        }
        if (p > 0 && p < 1) anim = true;
        const e = ease(p), st = it.el.style;
        switch (it.fx) {
          case "type": {
            it.el.textContent = it.text.slice(0, Math.round(it.text.length * p));
            it.el.classList.toggle("caret", p > 0 && p < 1);
            st.opacity = p > 0 ? 1 - gone : 0;
            break;
          }
          case "grow": st.setProperty("--p", e); st.opacity = (p > 0 ? 1 : 0) * (1 - gone); break;
          case "draw": st.strokeDashoffset = (1 - e) * (+it.el.dataset.len || 2000); st.opacity = p > 0 ? 1 - gone : 0; break;
          case "pop": st.opacity = e * (1 - gone); st.transform = `scale(${0.85 + 0.15 * e})`; break;
          case "pulse":
            st.opacity = e * (1 - gone);
            st.boxShadow = p < 1 ? `0 0 0 ${8 * Math.sin(Math.PI * p)}px rgba(242,181,68,.45)` : "none";
            break;
          case "mark": st.setProperty("--m", (e * (1 - gone)).toFixed(3)); break;
          case "zoom": {
            const z = 1 + (it.z - 1) * inout(p) * (1 - inout(gone));
            st.transform = `scale(${z.toFixed(4)})`;
            break;
          }
          case "count": {
            const left = Math.ceil(3 * (1 - p));
            st.opacity = p > 0 && p < 1 ? 1 : 0;
            st.setProperty("--p", p.toFixed(3));
            const n = it.el.querySelector("b");
            if (n) n.textContent = left || "";
            sig.push(left);
            break;
          }
          case "glow":
            st.setProperty("--g", e.toFixed(3));
            it.el.classList.toggle("ok", p > 0);
            break;
          default:
            st.opacity = e * (1 - gone);
            st.transform = `translateY(${(1 - e) * 18}px)`;
        }
        sig.push(p >= 1 ? (gone >= 1 ? "x" : "1") : p <= 0 ? "0" : "~");
      });
    });
    return {anim, sig: sig.join("")};
  };
})();
