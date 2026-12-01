/* Ilusiones visuales interactivas: cada bloque [data-ilusion] se dibuja en SVG y trae su control. */
(function () {
  var NS = "http://www.w3.org/2000/svg";
  function el(tag, at, padre) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (padre) padre.appendChild(e); return e; }
  function svg(vb, label) { var s = el("svg", { viewBox: vb, role: "img", "aria-label": label, class: "il-svg" }); return s; }
  function boton(txt, fn) { var b = document.createElement("button"); b.type = "button"; b.className = "boton boton--secundario"; b.textContent = txt; b.addEventListener("click", fn); return b; }
  function controles(caja) { var c = document.createElement("div"); c.className = "il-controles"; caja.appendChild(c); return c; }
  function salida(caja) { var p = document.createElement("p"); p.className = "il-salida"; p.setAttribute("aria-live", "polite"); caja.appendChild(p); return p; }
  var T = {
    "muller-lyer": function (caja) {
      var s = svg("0 0 400 200", "Ilusión de Müller-Lyer: dos líneas horizontales con puntas de flecha"); caja.appendChild(s);
      var g1 = el("g", { stroke: "currentColor", "stroke-width": 3, fill: "none", "stroke-linecap": "round" }, s), g2 = el("g", { stroke: "currentColor", "stroke-width": 3, fill: "none", "stroke-linecap": "round" }, s);
      var L1 = 200, L2 = 200;
      function dibujar() {
        g1.innerHTML = ""; g2.innerHTML = "";
        var a = 200 - L1 / 2, b = 200 + L1 / 2;
        el("line", { x1: a, y1: 60, x2: b, y2: 60 }, g1);
        el("path", { d: "M" + (a + 22) + ",42 L" + a + ",60 L" + (a + 22) + ",78 M" + (b - 22) + ",42 L" + b + ",60 L" + (b - 22) + ",78" }, g1);
        var c = 200 - L2 / 2, d = 200 + L2 / 2;
        el("line", { x1: c, y1: 140, x2: d, y2: 140 }, g2);
        el("path", { d: "M" + (c - 22) + ",122 L" + c + ",140 L" + (c - 22) + ",158 M" + (d + 22) + ",122 L" + d + ",140 L" + (d + 22) + ",158" }, g2);
      }
      dibujar();
      var c = controles(caja), out = salida(caja);
      var r = document.createElement("input"); r.type = "range"; r.min = 100; r.max = 280; r.value = L2; r.setAttribute("aria-label", "Largo de la línea de abajo");
      r.addEventListener("input", function () { L2 = +r.value; dibujar(); out.textContent = ""; });
      var lab = document.createElement("label"); lab.textContent = "Ajustá la línea de abajo hasta que te parezcan iguales: "; lab.appendChild(r);
      c.appendChild(lab);
      c.appendChild(boton("Medir", function () {
        var dif = Math.round((L2 - L1) / L1 * 100);
        out.textContent = "La de arriba mide " + L1 + " y la tuya " + L2 + ". " + (dif === 0 ? "¡Exactas!" : "Tu línea quedó " + Math.abs(dif) + " % " + (dif > 0 ? "más larga" : "más corta") + " de lo real.") + " Al empezar, las dos medían lo mismo. Con las aletas abiertas hacia afuera, la línea de abajo parece más larga, y por eso la mayoría de las personas la achica de más.";
      }));
    },
    "ebbinghaus": function (caja) {
      var s = svg("0 0 400 200", "Ilusión de Ebbinghaus: dos círculos centrales rodeados por círculos grandes y chicos"); caja.appendChild(s);
      el("circle", { cx: 110, cy: 100, r: 20, fill: "#E08E4F" }, s); el("circle", { cx: 300, cy: 100, r: 20, fill: "#E08E4F" }, s);
      var ctx = el("g", { fill: "#A3B18A" }, s);
      for (var i = 0; i < 6; i++) { var a = i * Math.PI / 3; el("circle", { cx: 110 + 62 * Math.cos(a), cy: 100 + 62 * Math.sin(a), r: 28 }, ctx); }
      for (var j = 0; j < 8; j++) { var b = j * Math.PI / 4; el("circle", { cx: 300 + 34 * Math.cos(b), cy: 100 + 34 * Math.sin(b), r: 8 }, ctx); }
      var out = salida(caja), vis = true;
      controles(caja).appendChild(boton("Quitar los círculos de alrededor", function () { vis = !vis; ctx.style.opacity = vis ? 1 : 0; this.textContent = vis ? "Quitar los círculos de alrededor" : "Volver a mostrarlos"; out.textContent = vis ? "" : "Los dos círculos naranjas son idénticos. El cerebro no mide tamaños absolutos: los compara con lo que los rodea."; }));
    },
    "contraste": function (caja) {
      var s = svg("0 0 400 200", "Contraste simultáneo: dos cuadrados grises sobre fondos de distinto tono"); caja.appendChild(s);
      var defs = el("defs", {}, s), lg = el("linearGradient", { id: "il-grad" }, defs);
      el("stop", { offset: 0, "stop-color": "#2a2a2a" }, lg); el("stop", { offset: 1, "stop-color": "#efefef" }, lg);
      var fondo = el("rect", { x: 0, y: 30, width: 400, height: 140, fill: "url(#il-grad)" }, s);
      el("rect", { x: 70, y: 75, width: 50, height: 50, fill: "#8a8a8a" }, s); el("rect", { x: 280, y: 75, width: 50, height: 50, fill: "#8a8a8a" }, s);
      var puente = el("rect", { x: 95, y: 92, width: 210, height: 16, fill: "#8a8a8a", opacity: 0 }, s);
      var out = salida(caja), c = controles(caja);
      c.appendChild(boton("Unir los cuadrados", function () { var o = puente.getAttribute("opacity") === "0"; puente.setAttribute("opacity", o ? 1 : 0); out.textContent = o ? "Con la franja del mismo gris, se ve que son iguales. Sobre fondo oscuro, el gris parece más claro; sobre fondo claro, más oscuro." : ""; }));
      c.appendChild(boton("Quitar el fondo", function () { var o = fondo.getAttribute("opacity") !== "0"; fondo.setAttribute("opacity", o ? 0 : 1); }));
    },
    "kanizsa": function (caja) {
      var s = svg("0 0 400 260", "Triángulo de Kanizsa: tres círculos con una porción recortada"); caja.appendChild(s);
      var pts = [[200, 40], [80, 220], [320, 220]], cx = 200, cy = 160, piezas = [];
      pts.forEach(function (p) {
        var ang = Math.atan2(cy - p[1], cx - p[0]), r = 34, a1 = ang - Math.PI / 6, a2 = ang + Math.PI / 6;
        var d = "M" + p[0] + "," + p[1] + " L" + (p[0] + r * Math.cos(a2)) + "," + (p[1] + r * Math.sin(a2)) + " A" + r + "," + r + " 0 1,1 " + (p[0] + r * Math.cos(a1)) + "," + (p[1] + r * Math.sin(a1)) + "Z";
        var g = el("g", { transform: "rotate(0 " + p[0] + " " + p[1] + ")" }, s); el("path", { d: d, fill: "currentColor" }, g); piezas.push([g, p]);
      });
      var out = salida(caja), girado = false;
      controles(caja).appendChild(boton("Girar las piezas", function () {
        girado = !girado;
        piezas.forEach(function (x, i) { x[0].setAttribute("transform", "rotate(" + (girado ? 90 + i * 70 : 0) + " " + x[1][0] + " " + x[1][1] + ")"); });
        out.textContent = girado ? "Al girar las piezas, el triángulo desaparece. Nunca estuvo dibujado: tu sistema visual completó los bordes que faltaban porque es la explicación más probable." : "";
      }));
    },
    "cafe": function (caja) {
      var s = svg("0 0 400 220", "Ilusión de la pared del café: filas de baldosas blancas y negras desplazadas"); caja.appendChild(s);
      var juntas = [];
      for (var f = 0; f < 8; f++) {
        var off = [0, 10, 20, 10][f % 4];
        for (var k = -1; k < 11; k++) el("rect", { x: k * 40 + off, y: f * 26 + 4, width: 20, height: 24, fill: "#1b1b1b" }, s);
        if (f) juntas.push(el("rect", { x: 0, y: f * 26 + 2, width: 400, height: 2, fill: "#888" }, s));
      }
      var out = salida(caja), gris = true;
      controles(caja).appendChild(boton("Cambiar el color de las juntas", function () {
        gris = !gris; juntas.forEach(function (j) { j.setAttribute("fill", gris ? "#888" : "#1b1b1b"); });
        out.textContent = gris ? "" : "Las filas siempre fueron paralelas. La inclinación aparece por cómo las neuronas de la corteza visual temprana combinan bordes de contraste: cuando la junta deja de ser gris, la ilusión se desarma.";
      }));
    },
    "necker": function (caja) {
      var s = svg("0 0 400 240", "Cubo de Necker: un cubo dibujado solo con aristas"); caja.appendChild(s);
      var g = el("g", { stroke: "currentColor", "stroke-width": 3, fill: "none" }, s);
      el("rect", { x: 130, y: 70, width: 110, height: 110 }, g); el("rect", { x: 170, y: 40, width: 110, height: 110 }, g);
      [[130, 70, 170, 40], [240, 70, 280, 40], [130, 180, 170, 150], [240, 180, 280, 150]].forEach(function (l) { el("line", { x1: l[0], y1: l[1], x2: l[2], y2: l[3] }, g); });
      var cara = el("path", { d: "M130,70 L240,70 L240,180 L130,180Z", fill: "#E08E4F", opacity: 0, stroke: "none" }, s);
      var out = salida(caja), modo = 0;
      controles(caja).appendChild(boton("Mostrar una lectura", function () {
        modo = (modo + 1) % 3;
        cara.setAttribute("d", modo === 2 ? "M170,40 L280,40 L280,150 L170,150Z" : "M130,70 L240,70 L240,180 L130,180Z");
        cara.setAttribute("opacity", modo ? .35 : 0);
        out.textContent = modo === 1 ? "Lectura 1: la cara coloreada está adelante." : modo === 2 ? "Lectura 2: ahora la de adelante es esta otra. El dibujo no cambió: cambió la hipótesis que elige tu cerebro." : "";
      }));
    },
    "stroop": function (caja) {
      var COL = [["ROJO", "#C0392B"], ["AZUL", "#2E5E9E"], ["VERDE", "#3E7D3A"], ["AMARILLO", "#B8860B"]];
      var p = document.createElement("p"); p.className = "il-stroop"; p.setAttribute("aria-live", "polite"); caja.appendChild(p);
      var c = controles(caja), out = salida(caja), botones = document.createElement("div"); botones.className = "il-colores";
      COL.forEach(function (x) { var b = document.createElement("button"); b.type = "button"; b.textContent = x[0].charAt(0) + x[0].slice(1).toLowerCase(); b.style.setProperty("--c", x[1]); b.addEventListener("click", function () { responder(x[0]); }); botones.appendChild(b); });
      caja.insertBefore(botones, c);
      var ronda = null;
      function nueva(conflicto) {
        var items = [];
        for (var i = 0; i < 8; i++) { var t = COL[Math.floor(Math.random() * 4)], k = conflicto ? COL.filter(function (x) { return x !== t; })[Math.floor(Math.random() * 3)] : t; items.push([t[0], k]); }
        ronda = { items: items, i: 0, t0: performance.now(), err: 0, conflicto: conflicto }; mostrar();
      }
      function mostrar() { var it = ronda.items[ronda.i]; p.textContent = it[0]; p.style.color = it[1][1]; }
      var tiempos = {};
      function responder(nombre) {
        if (!ronda) return;
        if (nombre !== ronda.items[ronda.i][1][0]) ronda.err++;
        ronda.i++;
        if (ronda.i < ronda.items.length) return mostrar();
        var seg = (performance.now() - ronda.t0) / 1000; tiempos[ronda.conflicto ? "b" : "a"] = seg; p.textContent = ""; 
        out.textContent = (ronda.conflicto ? "Ronda con conflicto: " : "Ronda sin conflicto: ") + seg.toFixed(1) + " segundos, " + ronda.err + " errores." +
          (tiempos.a && tiempos.b ? " Con conflicto tardaste " + Math.round((tiempos.b / tiempos.a - 1) * 100) + " % más. Leer es tan automático que hay que frenar esa respuesta para nombrar el color: es el efecto Stroop (1935), y en ese control participan la corteza cingulada anterior y la prefrontal." : "");
        ronda = null;
      }
      c.appendChild(boton("Ronda 1: sin conflicto", function () { out.textContent = ""; nueva(false); }));
      c.appendChild(boton("Ronda 2: con conflicto", function () { out.textContent = ""; nueva(true); }));
      var ay = document.createElement("p"); ay.className = "il-ayuda"; ay.textContent = "Tocá el botón del color de la tinta, no de la palabra. Son 8 palabras por ronda."; caja.insertBefore(ay, p);
    }
  };
  document.querySelectorAll("[data-ilusion]").forEach(function (caja) { var f = T[caja.getAttribute("data-ilusion")]; if (f) f(caja); });
})();
