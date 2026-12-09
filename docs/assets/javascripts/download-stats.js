// Hidden page /stats/: draws the Setup downloads from stats/downloads.csv (branch "stats",
// written daily by .github/workflows/download-stats.yml). No chart library: plain SVG.
// Top: total downloads over time, one line per version (both repositories added up).
// Below: a table with the newest total and the change since the day before.
(function () {
  const box = document.getElementById("download-stats");
  if (!box) return;
  const URL = "https://raw.githubusercontent.com/KROIA/CircuitSimulator-Docs/stats/stats/downloads.csv";
  const COLORS = ["#1a73e8", "#e8710a", "#188038", "#d93025", "#9334e6", "#12b5cb", "#f9ab00", "#5f6368"];

  fetch(URL, { cache: "no-store" })
    .then(r => (r.ok ? r.text() : Promise.reject(r.status)))
    .then(draw)
    .catch(() => (box.textContent = "No data yet: the daily job hasn't run, or the branch \"stats\" doesn't exist."));

  function draw(text) {
    const lines = text.trim().split(/\r?\n/).slice(1).map(l => l.split(","));
    const byTag = new Map();   // tag -> Map(date -> downloads, both repos added up)
    for (const [date, , tag, , n] of lines) {
      if (!byTag.has(tag)) byTag.set(tag, new Map());
      const m = byTag.get(tag);
      m.set(date, (m.get(date) || 0) + Number(n));
    }
    const dates = [...new Set(lines.map(l => l[0]))].sort();
    if (!dates.length) { box.textContent = "No data yet."; return; }
    const tags = [...byTag.keys()].sort((a, b) => b.localeCompare(a, undefined, { numeric: true }));
    const max = Math.max(1, ...tags.flatMap(t => [...byTag.get(t).values()]));

    const W = 760, H = 300, L = 44, R = 12, T = 12, B = 36;
    const x = i => L + (dates.length < 2 ? (W - L - R) / 2 : (i * (W - L - R)) / (dates.length - 1));
    const y = v => T + (H - T - B) * (1 - v / max);
    let svg = `<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Downloads per version over time">`;
    for (let k = 0; k <= 4; k++) {
      const v = Math.round((max * k) / 4), yy = y(v);
      svg += `<line x1="${L}" x2="${W - R}" y1="${yy}" y2="${yy}" stroke="currentColor" stroke-opacity=".12"/>`;
      svg += `<text x="${L - 6}" y="${yy + 4}" text-anchor="end" font-size="11" fill="currentColor">${v}</text>`;
    }
    const step = Math.max(1, Math.ceil(dates.length / 8));
    dates.forEach((d, i) => {
      if (i % step === 0 || i === dates.length - 1)
        svg += `<text x="${x(i)}" y="${H - 12}" text-anchor="middle" font-size="11" fill="currentColor">${d.slice(5)}</text>`;
    });
    tags.forEach((tag, j) => {
      const m = byTag.get(tag), c = COLORS[j % COLORS.length];
      const pts = dates.map((d, i) => (m.has(d) ? `${x(i)},${y(m.get(d))}` : null)).filter(Boolean);
      svg += `<polyline fill="none" stroke="${c}" stroke-width="2" points="${pts.join(" ")}"/>`;
      pts.forEach(p => { const [px, py] = p.split(","); svg += `<circle cx="${px}" cy="${py}" r="2.5" fill="${c}"/>`; });
    });
    svg += "</svg>";

    const legend = tags.map((t, j) => `<span style="color:${COLORS[j % COLORS.length]}">&#9632;</span> ${t}`).join(" &nbsp; ");
    const last = dates[dates.length - 1], prev = dates[dates.length - 2];
    let rows = "", total = 0;
    for (const t of tags) {
      const m = byTag.get(t), n = m.get(last) ?? 0, d = prev && m.has(prev) ? n - m.get(prev) : null;
      total += n;
      rows += `<tr><td>${t}</td><td>${n}</td><td>${d === null ? "–" : (d >= 0 ? "+" : "") + d}</td></tr>`;
    }
    box.innerHTML = `${svg}<p>${legend}</p>
      <table><thead><tr><th>Version</th><th>Downloads (${last})</th><th>Since the day before</th></tr></thead>
      <tbody>${rows}<tr><td><strong>All</strong></td><td><strong>${total}</strong></td><td></td></tr></tbody></table>`;
  }
})();
