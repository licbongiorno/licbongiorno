/* Atlas de las emociones: panel de la rueda, cuerpo y «¿Qué estoy sintiendo?». */
(function () {
  var at = document.querySelector("[data-em-atlas]"); if (!at) return;
  var D = null, txt = at.querySelector("[data-em-txt]"), txt0 = txt.innerHTML, cuerpo = at.querySelector("[data-em-cuerpo] svg");
  function esc(t) { var e = document.createElement("span"); e.textContent = t; return e.innerHTML; }
  fetch(at.getAttribute("data-src")).then(function (r) { return r.json(); }).then(function (d) { D = d; });
  function zonas(svg, zs, color) {
    var todas = zs && zs.indexOf("todo") > -1;
    svg.querySelectorAll(".em-zona").forEach(function (g) {
      var on = zs && (todas || zs.indexOf(g.getAttribute("data-zona") || g.querySelector("title").textContent.toLowerCase()) > -1);
      g.classList.toggle("on", !!on); if (color) g.style.setProperty("--c", color);
    });
  }
  // La silueta del panel no tiene data-zona: los mapeo por orden.
  var ORDEN = ["cabeza", "cara", "garganta", "pecho", "estomago", "brazos", "manos", "piernas"];
  cuerpo.querySelectorAll(".em-zona").forEach(function (g, i) { g.setAttribute("data-zona", ORDEN[i]); });
  var fijo = null;
  function mostrar(id) {
    if (!D || !D[id]) return; var e = D[id];
    txt.innerHTML = '<p class="antetitulo">' + esc(e.f) + "</p><h2>" + esc(e.n) + "</h2><p>" + esc(e.d) + "</p><p><strong>Para qué sirve.</strong> " + esc(e.fn) + "</p>" +
      "<p><strong>Suele sentirse como:</strong> " + esc(e.s.join(", ")) + ".</p><p><a class='enlace-flecha' href='" + id + "/'>Ver la ficha completa</a></p>";
    zonas(cuerpo, e.z, e.c);
  }
  at.querySelectorAll("[data-em]").forEach(function (a) {
    a.addEventListener("mouseenter", function () { if (!fijo) mostrar(a.getAttribute("data-em")); });
    a.addEventListener("focus", function () { mostrar(a.getAttribute("data-em")); });
    a.addEventListener("click", function (ev) {
      if (window.matchMedia("(hover: none)").matches && fijo !== a.getAttribute("data-em")) { ev.preventDefault(); fijo = a.getAttribute("data-em"); mostrar(fijo); txt.scrollIntoView({ behavior: "smooth", block: "nearest" }); }
    });
  });
  at.querySelector(".em-rueda").addEventListener("mouseleave", function () { if (!fijo) { txt.innerHTML = txt0; zonas(cuerpo, [], null); } });
  // ¿Qué estoy sintiendo?
  var q = document.querySelector("[data-em-q]"); if (!q) return;
  var selZ = [], selS = [], res = q.querySelector("[data-q-res]");
  function toggle(arr, v) { var i = arr.indexOf(v); if (i > -1) arr.splice(i, 1); else arr.push(v); }
  function sync() {
    q.querySelectorAll("[data-q-zona], .em-q__cuerpo [data-zona]").forEach(function (b) {
      var z = b.getAttribute("data-q-zona") || b.getAttribute("data-zona"), on = selZ.indexOf(z) > -1;
      b.setAttribute("aria-pressed", on ? "true" : "false"); if (b.classList.contains("em-zona")) { b.classList.toggle("on", on); b.style.setProperty("--c", "#E08E4F"); }
    });
    q.querySelectorAll("[data-q-situ]").forEach(function (b) { b.setAttribute("aria-pressed", selS.indexOf(b.getAttribute("data-q-situ")) > -1 ? "true" : "false"); });
    if (!D) return;
    if (!selZ.length && !selS.length) { res.innerHTML = "<p>Elegí al menos una zona o una situación.</p>"; return; }
    var lista = Object.keys(D).map(function (id) {
      var e = D[id], p = 0;
      selZ.forEach(function (z) { if (e.z.indexOf(z) > -1 || e.z.indexOf("todo") > -1) p += 1; });
      selS.forEach(function (s) { var k = e.si.indexOf(s); if (k > -1) p += k === 0 ? 3 : 2; });
      return [id, p];
    }).filter(function (x) { return x[1] > 0; }).sort(function (a, b) { return b[1] - a[1]; }).slice(0, 8);
    res.innerHTML = lista.length ? "<p>Quizás se parezca a alguna de estas:</p><ul class='em-q__lista'>" + lista.map(function (x) {
      var e = D[x[0]]; return "<li style='--c:" + e.c + "'><a href='" + x[0] + "/'>" + esc(e.n) + "</a><span>" + esc(e.d) + "</span></li>"; }).join("") + "</ul>" : "<p>No encontré coincidencias claras. Probá con otra combinación, o mirá la rueda completa.</p>";
  }
  q.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-q-zona], [data-q-situ], .em-q__cuerpo [data-zona]"); if (!b) return;
    if (b.hasAttribute("data-q-situ")) toggle(selS, b.getAttribute("data-q-situ")); else toggle(selZ, b.getAttribute("data-q-zona") || b.getAttribute("data-zona"));
    sync();
  });
  q.addEventListener("keydown", function (ev) { var g = ev.target.closest && ev.target.closest(".em-q__cuerpo [data-zona]"); if (g && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); toggle(selZ, g.getAttribute("data-zona")); sync(); } });
})();
