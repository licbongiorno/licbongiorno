/* Juegos del cerebro: armá el cerebro, tiempo de reacción y memoria de trabajo. Nada se guarda. */
(function () {
  function $(s, r) { return (r || document).querySelector(s); }
  function esc(t) { var e = document.createElement("span"); e.textContent = t; return e.innerHTML; }

  // --- Armá el cerebro: elegí la región pedida en la vista lateral
  var arma = $("[data-juego-arma]");
  if (arma) {
    var RONDAS = [
      ["el lóbulo frontal", ["lobulo-frontal", "cpf-dorsolateral", "orbitofrontal", "broca", "premotora", "motora-primaria"], "#8E7FA8"],
      ["el lóbulo parietal", ["lobulo-parietal", "somatosensorial-primaria", "parietal-posterior", "giro-supramarginal", "giro-angular"], "#4F8A6F"],
      ["el lóbulo temporal", ["lobulo-temporal", "temporal-superior", "corteza-auditiva", "wernicke", "polo-temporal"], "#C29A5A"],
      ["el lóbulo occipital", ["lobulo-occipital", "visual-asociativa", "v1"], "#6F8AA3"],
      ["el cerebelo", ["cerebelo"], "#B78574"],
      ["el tronco encefálico", ["puente", "bulbo"], "#9A9A8E"],
      ["la corteza motora primaria", ["motora-primaria"], "#E08E4F"],
      ["el área de Broca", ["broca"], "#E08E4F"],
      ["la corteza visual primaria", ["v1"], "#E08E4F"],
      ["la corteza auditiva", ["corteza-auditiva"], "#E08E4F"]
    ];
    var lienzo = $("[data-arma-lienzo]", arma), preg = $("[data-arma-preg]", arma), res = $("[data-arma-res]", arma), i = 0, ok = 0, esperando = false;
    fetch(arma.getAttribute("data-src")).then(function (r) { return r.text(); }).then(function (h) {
      lienzo.innerHTML = h;
      lienzo.querySelectorAll(".cz-etq, .cz-nota").forEach(function (e) { e.remove(); });
      lienzo.addEventListener("click", function (ev) { var g = ev.target.closest(".cz-reg"); if (g) responder(g.getAttribute("data-id")); });
      lienzo.addEventListener("keydown", function (ev) { var g = ev.target.closest(".cz-reg"); if (g && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); responder(g.getAttribute("data-id")); } });
      empezar();
    });
    function pintar(ids, color) { lienzo.querySelectorAll(".cz-reg").forEach(function (g) { var en = ids.indexOf(g.getAttribute("data-id")) > -1; g.classList.toggle("en-capa", en); if (en) g.style.setProperty("--c", color); }); }
    function empezar() { i = 0; ok = 0; RONDAS.sort(function () { return Math.random() - .5; }); preguntar(); }
    function preguntar() {
      lienzo.querySelectorAll(".cz-reg").forEach(function (g) { g.classList.remove("en-capa", "sel"); g.style.removeProperty("--c"); });
      preg.innerHTML = "Pregunta " + (i + 1) + " de " + RONDAS.length + ": tocá <strong>" + esc(RONDAS[i][0]) + "</strong>."; res.textContent = ""; esperando = true;
    }
    function responder(id) {
      if (!esperando) return;
      esperando = false;
      var r = RONDAS[i], bien = r[1].indexOf(id) > -1; if (bien) ok++;
      pintar(r[1], r[2]);
      res.innerHTML = (bien ? "¡Bien! " : "No era ahí. ") + "Quedó resaltado " + esc(r[0]) + ". " +
        (i < RONDAS.length - 1 ? '<button type="button" class="boton boton--secundario" data-arma-sig>Siguiente</button>' : "<strong>Resultado: " + ok + " de " + RONDAS.length + ".</strong> " + '<button type="button" class="boton boton--secundario" data-arma-otra>Jugar otra vez</button>');
    }
    arma.addEventListener("click", function (ev) {
      if (ev.target.closest("[data-arma-sig]")) { i++; preguntar(); }
      if (ev.target.closest("[data-arma-otra]")) empezar();
    });
  }

  // --- Tiempo de reacción
  var tr = $("[data-juego-reaccion]");
  if (tr) {
    var zona = $("[data-tr-zona]", tr), out = $("[data-tr-res]", tr), tiempos = [], estado = "listo", t0 = 0, timer = null;
    function msg(t, cls) { zona.textContent = t; zona.className = "jr-zona " + (cls || ""); }
    msg("Tocá acá para empezar");
    function tocar() {
      if (estado === "listo" || estado === "fin") { tiempos = estado === "fin" ? [] : tiempos; estado = "espera"; msg("Esperá el verde…", "espera"); timer = setTimeout(function () { estado = "ya"; t0 = performance.now(); msg("¡Ahora!", "ya"); }, 1500 + Math.random() * 2500); }
      else if (estado === "espera") { clearTimeout(timer); estado = "listo"; msg("Te adelantaste. Tocá para intentar de nuevo.", "temprano"); }
      else if (estado === "ya") {
        var t = Math.round(performance.now() - t0); tiempos.push(t);
        if (tiempos.length < 5) { estado = "listo"; msg(t + " ms. Tocá para el intento " + (tiempos.length + 1) + " de 5."); }
        else {
          estado = "fin"; var prom = Math.round(tiempos.reduce(function (a, b) { return a + b; }, 0) / 5);
          msg("Promedio: " + prom + " ms. Tocá para jugar otra vez.");
          out.textContent = "Tus intentos: " + tiempos.join(", ") + " ms. En tareas simples como esta, los tiempos suelen rondar entre 200 y 300 milisegundos, pero dependen mucho del dispositivo (la pantalla y el táctil agregan demora), del cansancio, la edad y la práctica. No es una medida clínica.";
        }
      }
    }
    zona.addEventListener("click", tocar);
    zona.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); tocar(); } });
  }

  // --- Memoria de trabajo: secuencias de dígitos
  var mt = $("[data-juego-memoria]");
  if (mt) {
    var pant = $("[data-mt-pant]", mt), form = $("[data-mt-form]", mt), inp = $("input", form), res2 = $("[data-mt-res]", mt), largo = 3, seq = "", fallas = 0, mejor = 0;
    function jugar() {
      seq = ""; for (var k = 0; k < largo; k++) seq += Math.floor(Math.random() * 10);
      form.hidden = true; res2.textContent = ""; var j = 0;
      (function mostrar() {
        if (j < seq.length) { pant.textContent = seq[j]; j++; setTimeout(function () { pant.textContent = ""; setTimeout(mostrar, 250); }, 750); }
        else { pant.textContent = "¿Cuál era la secuencia?"; form.hidden = false; inp.value = ""; inp.focus(); }
      })();
    }
    $("[data-mt-empezar]", mt).addEventListener("click", function () { largo = 3; fallas = 0; mejor = 0; jugar(); });
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var bien = inp.value.replace(/\D/g, "") === seq;
      if (bien) { mejor = largo; largo++; fallas = 0; res2.textContent = "¡Bien! Ahora con " + largo + " dígitos."; setTimeout(jugar, 1200); }
      else {
        fallas++;
        if (fallas < 2) { res2.textContent = "Era " + seq + ". Otra oportunidad con " + largo + " dígitos."; setTimeout(jugar, 1600); }
        else { form.hidden = true; pant.textContent = "Tu amplitud: " + (mejor || largo - 1) + " dígitos"; res2.textContent = "Era " + seq + ". Muchas personas recuerdan entre 5 y 9 dígitos en esta tarea; agrupar (como hacemos con los números de teléfono) ayuda. No es una medida clínica: el cansancio, la atención y la práctica cambian el resultado."; }
      }
    });
  }
})();
