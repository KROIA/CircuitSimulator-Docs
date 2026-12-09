// The two circuits in the top bar (drawn by planning/header/make_header.py).
// Power: hold S2 (start) or S1 (stop) with the mouse: Q1 = not S1 and (S2 or Q1); the timer K1 runs while Q1 is on
// and closes its contact (M2) after its delay. Logic: click S3 to enable the wig-wag: P2 = S3 and G1, P3 = S3 xor P2.
// The SVG is styled by signal: this script sets the class "s-<signal>" on it while the signal is 1.
// Left alone, the circuits play a demo. Any press pauses the demo for a while.
// Reduced motion: no demo, no clock, and the flow dots and the motors stand still; the buttons still work.
(function () {
  const header = document.querySelector(".md-header");
  if (!header) return;
  const url = new URL("../images/shared/header-circuit.svg", document.currentScript.src);
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

  fetch(url).then(r => r.text()).then(text => {
    const box = document.createElement("div");
    box.className = "header-circuit";
    box.setAttribute("aria-hidden", "true");   // decoration; the docs explain the circuits properly
    box.innerHTML = text;
    header.prepend(box);
    const svg = box.querySelector("svg");
    if (still) svg.pauseAnimations();

    const s = { stop: false, start: false, q1: false, k1: false, en: false, clk: false };
    let timer = 0;
    const show = () => {
      const was = s.q1;
      s.q1 = !s.stop && (s.start || s.q1);
      if (s.q1 !== was) {                  // K1 starts timing when energised, drops out at once
        clearTimeout(timer);
        s.k1 = false;
        if (s.q1) timer = setTimeout(() => { s.k1 = true; show(); }, svg.dataset.preset * 1000);
      }
      const h1 = s.en && s.clk;
      const on = { ...s, a: !s.stop, s2f: s.start && s.q1, h1, h2: s.en !== h1 };
      for (const k in on) svg.classList.toggle("s-" + k, on[k]);
      // A wire that turns live starts its CSS pulse anew; pin every pulse to one clock so all L1 wires share the phase.
      svg.getAnimations({ subtree: true }).forEach(a => { if (a.animationName === "pulse") a.startTime = 0; });
    };
    if (!still) setInterval(() => { s.clk = !s.clk; show(); }, svg.dataset.clock * 500);

    // Demo: [seconds into the loop, signal, value]
    const DEMO = [[1, "start", true], [1.8, "start", false], [2.5, "en", true],
                  [10, "stop", true], [10.8, "stop", false], [12, "en", false]];
    const LOOP = 14, PAUSE = 8;
    let timers = [];
    const stopDemo = () => { timers.forEach(clearTimeout); timers = []; };
    const playDemo = (delay = 0) => {
      stopDemo();
      if (still) return;
      for (const [at, id, value] of DEMO)
        timers.push(setTimeout(() => { s[id] = value; show(); }, (delay + at) * 1000));
      timers.push(setTimeout(() => playDemo(), (delay + LOOP) * 1000));
    };
    const grab = e => {
      e.preventDefault();
      stopDemo();
      s.stop = s.start = false;            // the demo may have left one pressed
    };

    for (const id of ["stop", "start"]) {  // push buttons: pressed while held
      const hit = svg.getElementById(id);
      hit.addEventListener("pointerdown", e => {
        grab(e);
        s[id] = true;
        hit.setPointerCapture(e.pointerId);  // let go anywhere and the button springs back
        show();
      });
      const release = () => {
        if (!s[id]) return;
        s[id] = false;
        show();
        playDemo(PAUSE);
      };
      hit.addEventListener("pointerup", release);
      hit.addEventListener("pointercancel", release);
      hit.addEventListener("lostpointercapture", release);
    }
    svg.getElementById("enable").addEventListener("pointerdown", e => {   // a switch: stays where it is put
      grab(e);
      s.en = !s.en;
      show();
      playDemo(PAUSE);
    });
    show();
    playDemo();
  });
})();
