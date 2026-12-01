/* Sinapsis animada: liberación, receptores y recaptación. Modos: normal, ISRS, antagonista (cafeína). */
(function () {
  var fig = document.querySelector("[data-sinapsis]");
  if (!fig) return;
  var NS = "http://www.w3.org/2000/svg", reducir = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function el(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  var svg = el("svg", { viewBox: "0 0 480 300", role: "img", "aria-label": "Esquema de una sinapsis: terminal presináptica arriba, hendidura sináptica y neurona postsináptica abajo", class: "sn-svg" });
  fig.insertBefore(svg, fig.firstChild);
  el("path", { d: "M60,0 L60,90 Q60,130 120,130 L360,130 Q420,130 420,90 L420,0Z", class: "sn-pre" }, svg);
  el("path", { d: "M40,300 L40,190 Q40,170 70,170 L410,170 Q440,170 440,190 L440,300Z", class: "sn-post" }, svg);
  el("text", { x: 240, y: 30, class: "sn-txt" }, svg).textContent = "Neurona presináptica";
  el("text", { x: 240, y: 155, class: "sn-txt sn-txt--chico" }, svg).textContent = "hendidura sináptica";
  el("text", { x: 240, y: 280, class: "sn-txt" }, svg).textContent = "Neurona postsináptica";
  var receptores = [], ves = [], parts = [];
  [110, 170, 230, 290, 350].forEach(function (x, i) { var g = el("g", { class: "sn-rec" }, svg); el("path", { d: "M" + (x - 12) + ",172 L" + (x - 12) + ",160 L" + (x - 4) + ",166 L" + (x + 4) + ",166 L" + (x + 12) + ",160 L" + (x + 12) + ",172Z" }, g); receptores.push({ x: x, g: g, bloqueado: false }); });
  var trans = el("rect", { x: 392, y: 104, width: 18, height: 26, rx: 4, class: "sn-trans" }, svg);
  el("text", { x: 401, y: 100, class: "sn-txt sn-txt--chico", "text-anchor": "middle" }, svg).textContent = "recaptación";
  [[150, 70], [200, 85], [250, 65], [300, 88], [340, 70]].forEach(function (p) { ves.push(el("circle", { cx: p[0], cy: p[1], r: 14, class: "sn-ves" }, svg)); });
  var capa = el("g", {}, svg);
  var info = fig.querySelector("[data-sn-info]"), modo = "normal";
  var TXT = {
    normal: "Llega una señal eléctrica a la terminal: las vesículas se fusionan con la membrana y liberan el neurotransmisor. Algunas moléculas se unen a receptores de la neurona siguiente y cambian su actividad; el resto es recapturado por transportadores o degradado. Todo ocurre en milisegundos.",
    isrs: "Un inhibidor selectivo de la recaptación de serotonina (ISRS) bloquea en parte el transportador: el neurotransmisor queda más tiempo en la hendidura. Ese es su efecto inmediato, pero el efecto clínico tarda semanas, y por eso se piensa que depende de cambios más lentos de adaptación y plasticidad, no solo de «más serotonina».",
    antag: "Un antagonista ocupa el receptor sin activarlo, y el neurotransmisor no puede unirse. La cafeína funciona así sobre los receptores de adenosina, una molécula que se acumula durante la vigilia y favorece el sueño: por eso nos despierta. (En este esquema genérico, los receptores bloqueados se ven tachados.)"
  };
  function setModo(m) {
    modo = m; info.textContent = TXT[m];
    fig.querySelectorAll("[data-sn-modo]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-sn-modo") === m ? "true" : "false"); });
    receptores.forEach(function (r, i) { r.bloqueado = m === "antag" && i % 2 === 0; r.g.classList.toggle("bloq", r.bloqueado); r.g.classList.remove("activo"); });
    trans.classList.toggle("bloq", m === "isrs");
  }
  fig.querySelectorAll("[data-sn-modo]").forEach(function (b) { b.addEventListener("click", function () { setModo(b.getAttribute("data-sn-modo")); }); });
  function disparar() {
    capa.innerHTML = ""; parts = [];
    receptores.forEach(function (r) { r.g.classList.remove("activo"); });
    ves.forEach(function (v) { v.classList.add("fusion"); setTimeout(function () { v.classList.remove("fusion"); }, 700); });
    for (var i = 0; i < 36; i++) {
      var x0 = 130 + Math.random() * 230;
      parts.push({ x: x0, y: 132, vx: (Math.random() - .5) * 1.6, vy: .6 + Math.random() * .9, e: el("circle", { cx: x0, cy: 132, r: 3, class: "sn-nt" }, capa), fase: "libre", t: 0 });
    }
    if (reducir) {
      parts.forEach(function (p, i) { if (i < 10) { var r = receptores[i % 5]; if (!r.bloqueado) { r.g.classList.add("activo"); p.e.setAttribute("cx", r.x); p.e.setAttribute("cy", 164); } } else p.e.remove(); });
      return;
    }
    var t0 = performance.now();
    (function paso(t) {
      var vivo = false, dt = t - t0;
      parts.forEach(function (p) {
        if (p.fase === "fin") return; vivo = true; p.t++;
        if (p.fase === "libre") {
          p.x += p.vx; p.y += p.vy;
          if (p.y >= 160) {
            var r = receptores.filter(function (r) { return Math.abs(r.x - p.x) < 14 && !r.bloqueado; })[0];
            if (r && Math.random() < .7) { p.fase = "unido"; p.x = r.x; p.y = 163; r.g.classList.add("activo"); p.r = r; p.t = 0; }
            else { p.vy = -Math.abs(p.vy); p.y = 159; }
          }
          if (p.y < 134) p.vy = Math.abs(p.vy);
          if (p.x < 70 || p.x > 410) p.vx = -p.vx;
          if (dt > 900 && modo !== "isrs" && Math.random() < .02) p.fase = "recapt";
          if (dt > 2600 && modo === "isrs" && Math.random() < .006) p.fase = "recapt";
        } else if (p.fase === "unido") {
          if (p.t > 50) { p.fase = "libre"; p.vy = -1; p.r.g.classList.remove("activo"); }
        } else if (p.fase === "recapt") {
          p.x += (401 - p.x) * .08; p.y += (118 - p.y) * .08;
          if (Math.abs(p.x - 401) < 3) { p.fase = "fin"; p.e.remove(); }
        }
        if (p.e.isConnected) { p.e.setAttribute("cx", p.x.toFixed(1)); p.e.setAttribute("cy", p.y.toFixed(1)); }
      });
      if (vivo && dt < 9000) requestAnimationFrame(paso); else { capa.innerHTML = ""; receptores.forEach(function (r) { r.g.classList.remove("activo"); }); }
    })(t0);
  }
  fig.querySelector("[data-sn-disparar]").addEventListener("click", disparar);
  setModo("normal");
})();
