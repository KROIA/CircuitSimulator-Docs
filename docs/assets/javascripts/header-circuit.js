// The self-hold circuit in the top bar (drawn by planning/header/make_header.py).
// Hold S2 (start) or S1 (stop) with the mouse: Q1 = not S1 and (S2 or Q1). The SVG has one layer
// per state, data-state="<stop><start><Q1>"; this script shows the one that matches.
// Left alone, the circuit plays a demo: start, hold, stop. Any press pauses the demo for a while.
// Reduced motion: no demo, and the flow dots and the motor stand still; the buttons still work.
(function () {
  const header = document.querySelector(".md-header");
  if (!header) return;
  const url = new URL("../images/shared/header-circuit.svg", document.currentScript.src);
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

  fetch(url).then(r => r.text()).then(text => {
    const box = document.createElement("div");
    box.className = "header-circuit";
    box.setAttribute("aria-hidden", "true");   // decoration; the docs explain the circuit properly
    box.innerHTML = text;
    header.prepend(box);
    const svg = box.querySelector("svg");
    if (still) svg.pauseAnimations();

    const pressed = { stop: false, start: false };
    let q1 = false;
    const show = () => {
      q1 = !pressed.stop && (pressed.start || q1);
      const state = `${+pressed.stop}${+pressed.start}${+q1}`;
      svg.querySelectorAll("[data-state]").forEach(g => g.classList.toggle("on", g.dataset.state === state));
      // A layer that is shown again restarts its CSS pulse; pin every pulse to one clock so all L1 wires share the phase.
      svg.getAnimations({ subtree: true }).forEach(a => { a.startTime = 0; });
    };

    // Demo: [seconds into the loop, button, pressed]
    const DEMO = [[1, "start", true], [1.8, "start", false], [7, "stop", true], [7.8, "stop", false]];
    const LOOP = 11, PAUSE = 8;
    let timers = [];
    const stopDemo = () => { timers.forEach(clearTimeout); timers = []; };
    const playDemo = (delay = 0) => {
      stopDemo();
      if (still) return;
      for (const [at, id, down] of DEMO)
        timers.push(setTimeout(() => { pressed[id] = down; show(); }, (delay + at) * 1000));
      timers.push(setTimeout(() => playDemo(), (delay + LOOP) * 1000));
    };

    for (const id of ["stop", "start"]) {
      const hit = svg.getElementById(id);
      hit.addEventListener("pointerdown", e => {
        e.preventDefault();
        stopDemo();
        pressed.stop = pressed.start = false;     // the demo may have left one pressed
        pressed[id] = true;
        hit.setPointerCapture(e.pointerId);  // let go anywhere and the button springs back
        show();
      });
      const release = () => {
        if (!pressed[id]) return;
        pressed[id] = false;
        show();
        playDemo(PAUSE);
      };
      hit.addEventListener("pointerup", release);
      hit.addEventListener("pointercancel", release);
      hit.addEventListener("lostpointercapture", release);
    }
    show();
    playDemo();
  });
})();
