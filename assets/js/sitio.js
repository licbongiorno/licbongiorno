/* Lic. Nicolás Raúl Bongiorno — interacción del sitio. Sin dependencias.
   Todo es mejora progresiva: sin JavaScript el sitio se lee y se navega completo. */
(function () {
  "use strict";

  var doc = document.documentElement;
  var reducido = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var cfg = {};
  try { cfg = JSON.parse(document.getElementById("config-sitio").textContent); } catch (err) { /* sin config */ }
  doc.classList.add("js");

  /* ---------- Zona horaria del visitante (sin IP: se lee del dispositivo y no se envía a ningún servidor) ---------- */
  var ZONA = (function () {
    var tz = "";
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (err) { return null; }
    if (!tz || tz.indexOf("/") < 0 || /^Etc\//.test(tz)) return null;  // UTC o zonas genéricas: no dicen dónde está la persona
    var AR = "America/Argentina/Cordoba";
    var esArgentina = /^America\/(Argentina\/|Buenos_Aires|Cordoba|Catamarca|Jujuy|Mendoza|Rosario)/.test(tz);
    var paises = {
      "Europe/Madrid": "España", "Atlantic/Canary": "España (Canarias)", "Africa/Ceuta": "España",
      "America/New_York": "Estados Unidos (costa este)", "America/Detroit": "Estados Unidos (costa este)", "America/Chicago": "Estados Unidos (centro)",
      "America/Denver": "Estados Unidos (montaña)", "America/Phoenix": "Estados Unidos (Arizona)", "America/Los_Angeles": "Estados Unidos (costa oeste)",
      "America/Anchorage": "Estados Unidos (Alaska)", "Pacific/Honolulu": "Estados Unidos (Hawái)", "America/Puerto_Rico": "Puerto Rico",
      "America/Toronto": "Canadá (este)", "America/Montreal": "Canadá (este)", "America/Vancouver": "Canadá (oeste)", "America/Edmonton": "Canadá (montaña)", "America/Halifax": "Canadá (atlántico)",
      "America/Mexico_City": "México", "America/Monterrey": "México", "America/Tijuana": "México (noroeste)", "America/Cancun": "México (Quintana Roo)",
      "America/Santiago": "Chile", "America/Montevideo": "Uruguay", "America/Asuncion": "Paraguay", "America/La_Paz": "Bolivia",
      "America/Lima": "Perú", "America/Bogota": "Colombia", "America/Guayaquil": "Ecuador", "America/Caracas": "Venezuela",
      "America/Panama": "Panamá", "America/Costa_Rica": "Costa Rica", "America/Guatemala": "Guatemala", "America/Santo_Domingo": "República Dominicana",
      "America/Havana": "Cuba", "America/Sao_Paulo": "Brasil", "Europe/London": "Reino Unido", "Europe/Dublin": "Irlanda", "Europe/Lisbon": "Portugal",
      "Europe/Paris": "Francia", "Europe/Rome": "Italia", "Europe/Berlin": "Alemania", "Europe/Amsterdam": "Países Bajos", "Europe/Brussels": "Bélgica",
      "Europe/Zurich": "Suiza", "Europe/Vienna": "Austria", "Europe/Stockholm": "Suecia", "Europe/Oslo": "Noruega", "Europe/Copenhagen": "Dinamarca",
      "Europe/Warsaw": "Polonia", "Europe/Prague": "Chequia", "Europe/Athens": "Grecia", "Asia/Jerusalem": "Israel", "Asia/Dubai": "Emiratos Árabes Unidos",
      "Asia/Tokyo": "Japón", "Australia/Sydney": "Australia (este)", "Australia/Melbourne": "Australia (sudeste)", "Australia/Perth": "Australia (oeste)",
      "Pacific/Auckland": "Nueva Zelanda"
    };
    var offset = function (zona, fecha) {
      var d = fecha || new Date();
      var a = new Date(d.toLocaleString("en-US", { timeZone: zona }));
      var u = new Date(d.toLocaleString("en-US", { timeZone: "UTC" }));
      return Math.round((a - u) / 60000);
    };
    var dif = (offset(tz) - offset(AR)) / 60;
    var nombres = {
      "New_York": "Nueva York", "Mexico_City": "Ciudad de México", "Los_Angeles": "Los Ángeles", "London": "Londres", "Rome": "Roma",
      "Paris": "París", "Berlin": "Berlín", "Lisbon": "Lisboa", "Brussels": "Bruselas", "Amsterdam": "Ámsterdam", "Zurich": "Zúrich",
      "Vienna": "Viena", "Stockholm": "Estocolmo", "Copenhagen": "Copenhague", "Warsaw": "Varsovia", "Prague": "Praga", "Athens": "Atenas",
      "Jerusalem": "Jerusalén", "Dubai": "Dubái", "Tokyo": "Tokio", "Sydney": "Sídney", "Bogota": "Bogotá", "Asuncion": "Asunción",
      "Panama": "Panamá", "Costa_Rica": "San José", "Santo_Domingo": "Santo Domingo", "Havana": "La Habana", "Sao_Paulo": "San Pablo",
      "Dublin": "Dublín", "Canary": "Canarias", "Montreal": "Montreal", "Puerto_Rico": "San Juan", "Honolulu": "Honolulu", "Cancun": "Cancún"
    };
    var clave = tz.split("/").pop();
    var ciudad = nombres[clave] || clave.replace(/_/g, " ");
    var pais = paises[tz] || "";
    var hora = function (zona, fecha) { return (fecha || new Date()).toLocaleTimeString("es-AR", { timeZone: zona, hour: "2-digit", minute: "2-digit", hour12: false }); };
    var difTexto = function () {
      if (!dif) return "la misma hora que en Argentina";
      var n = Math.abs(dif), h = (n % 1 ? n.toFixed(1).replace(".", ",") : n) + (n === 1 ? " hora" : " horas");
      return h + (dif > 0 ? " más tarde" : " más temprano") + " que en Argentina";
    };
    return { tz: tz, ar: AR, extranjero: !esArgentina, dif: dif, ciudad: ciudad, pais: pais, hora: hora, difTexto: difTexto, offset: offset,
      lugar: function () { return pais ? ciudad + ", " + pais : ciudad; } };
  })();

  /* ---------- Cabecera que se compacta al desplazarse ---------- */
  var cabecera = document.querySelector(".cabecera");
  if (cabecera) {
    var marcarScroll = function () { cabecera.classList.toggle("con-scroll", window.scrollY > 12); };
    marcarScroll();
    window.addEventListener("scroll", marcarScroll, { passive: true });
  }

  /* ---------- Menú móvil ---------- */
  var botonMenu = document.querySelector(".menu-boton");
  var menu = document.getElementById("menu-movil");
  function cerrarMenu(devolverFoco) {
    if (!doc.classList.contains("menu-abierto")) return;
    doc.classList.remove("menu-abierto");
    botonMenu.setAttribute("aria-expanded", "false");
    botonMenu.querySelector(".menu-boton__texto").textContent = "Menú";
    menu.setAttribute("inert", "");
    if (devolverFoco) botonMenu.focus();
  }
  if (botonMenu && menu) {
    menu.setAttribute("inert", "");
    botonMenu.addEventListener("click", function () {
      var abrir = !doc.classList.contains("menu-abierto");
      if (!abrir) return cerrarMenu(false);
      doc.classList.add("menu-abierto");
      botonMenu.setAttribute("aria-expanded", "true");
      botonMenu.querySelector(".menu-boton__texto").textContent = "Cerrar";
      menu.removeAttribute("inert");
      var primero = menu.querySelector("a");
      if (primero) setTimeout(function () { primero.focus(); }, 60);
    });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) cerrarMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") cerrarMenu(true); });
    window.addEventListener("resize", function () { if (window.innerWidth > 1080) cerrarMenu(false); });
  }

  /* ---------- Submenú de escritorio (disclosure accesible) ---------- */
  document.querySelectorAll(".nav__desplegar").forEach(function (btn) {
    var sub = document.getElementById(btn.getAttribute("aria-controls"));
    if (!sub) return;
    var item = btn.parentElement;
    function abrir(v) { btn.setAttribute("aria-expanded", v ? "true" : "false"); sub.classList.toggle("abierto", v); }
    btn.addEventListener("click", function () { abrir(btn.getAttribute("aria-expanded") !== "true"); });
    item.addEventListener("mouseenter", function () { if (window.matchMedia("(hover: hover)").matches) abrir(true); });
    item.addEventListener("mouseleave", function () { if (window.matchMedia("(hover: hover)").matches) abrir(false); });
    item.addEventListener("focusout", function (e) { if (!item.contains(e.relatedTarget)) abrir(false); });
    item.addEventListener("keydown", function (e) { if (e.key === "Escape") { abrir(false); btn.focus(); } });
  });

  /* ---------- Entrada del hero ---------- */
  var hero = document.querySelector(".hero");
  var entrarHero = function () { if (hero) requestAnimationFrame(function () { requestAnimationFrame(function () { hero.classList.add("listo"); }); }); };
  /* Telón de entrada (solo en el inicio, una vez por sesión): el hero entra mientras el umbral se abre. */
  var telon = document.documentElement.classList.contains("telon") && document.querySelector(".telon-capa");
  if (telon) {
    var abierto = false, gestos = ["click", "keydown", "wheel", "touchstart"], AUTO = 4600;
    var cerrar = function () { document.documentElement.classList.remove("telon"); };
    var abrir = function (ev) {
      if (abierto) return;
      abierto = true;
      gestos.forEach(function (g) { window.removeEventListener(g, abrir); });
      if (ev) { telon.classList.add("abre"); setTimeout(entrarHero, 300); setTimeout(cerrar, 1450); }
      else { setTimeout(entrarHero, 250); setTimeout(cerrar, 1450); }
    };
    gestos.forEach(function (g) { window.addEventListener(g, abrir, { passive: true }); });
    setTimeout(abrir, AUTO);
  } else entrarHero();

  /* ---------- Escalonado automático en grillas y listas ---------- */
  document.querySelectorAll(".motivos, .rasgos, .articulos, .opiniones, .pasos, .otras-corrientes, .modalidades, .canales, .glosario, .relacionados ul").forEach(function (grupo) {
    Array.prototype.forEach.call(grupo.children, function (hijo, i) {
      if (!hijo.classList.contains("revelar") && !grupo.closest(".revelar:not(.visible)")) hijo.classList.add("revelar");
      if (!hijo.style.getPropertyValue("--retraso")) hijo.style.setProperty("--retraso", ((i % 6) * 0.07).toFixed(2) + "s");
    });
  });

  /* ---------- Revelado al desplazarse ---------- */
  var revelables = document.querySelectorAll(".revelar");
  if ("IntersectionObserver" in window && !reducido) {
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("visible"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0 });
    revelables.forEach(function (el) { io.observe(el); });
  } else {
    revelables.forEach(function (el) { el.classList.add("visible"); });
  }

  /* ---------- Parallax moderado (solo escritorio, sin movimiento reducido) ---------- */
  var capas = document.querySelectorAll("[data-parallax]");
  if (capas.length && !reducido && window.matchMedia("(min-width: 901px) and (pointer: fine)").matches) {
    var pendiente = false;
    var mover = function () {
      pendiente = false;
      var y = window.scrollY;
      capas.forEach(function (c) {
        var f = parseFloat(c.getAttribute("data-parallax")) || 0.1;
        if (y < window.innerHeight * 1.5) c.style.transform = "translate3d(0," + (y * f).toFixed(1) + "px,0)";
      });
    };
    window.addEventListener("scroll", function () { if (!pendiente) { pendiente = true; requestAnimationFrame(mover); } }, { passive: true });
  }

  /* ---------- Carrusel de reseñas ---------- */
  document.querySelectorAll(".carrusel").forEach(function (car) {
    var pista = car.querySelector(".carrusel__pista");
    var prev = car.querySelector("[data-carrusel='prev']");
    var next = car.querySelector("[data-carrusel='next']");
    if (!pista || !prev || !next) return;
    function paso() { var it = pista.firstElementChild; return it ? it.getBoundingClientRect().width + 20 : 300; }
    function estado() {
      var max = pista.scrollWidth - pista.clientWidth - 2;
      prev.disabled = pista.scrollLeft <= 2;
      next.disabled = pista.scrollLeft >= max;
      var controles = car.querySelector(".carrusel__controles");
      if (controles) controles.hidden = max <= 0;
    }
    prev.addEventListener("click", function () { pista.scrollBy({ left: -paso(), behavior: reducido ? "auto" : "smooth" }); });
    next.addEventListener("click", function () { pista.scrollBy({ left: paso(), behavior: reducido ? "auto" : "smooth" }); });
    pista.addEventListener("scroll", function () { requestAnimationFrame(estado); }, { passive: true });
    window.addEventListener("resize", estado);
    estado();
  });

  /* ---------- Formulario de contacto ---------- */
  var form = document.getElementById("form-contacto");
  if (form) {
    var estadoEl = form.querySelector(".formulario__estado");
    var inicio = Date.now();
    var CHECK = '<svg class="check-ok" viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle pathLength="1" cx="13" cy="13" r="11.5"/><path pathLength="1" d="m8 13.5 3.4 3.3L18.5 9.5"/></svg>';
    var mostrar = function (msg, tipo) {
      estadoEl.className = "formulario__estado " + (tipo || "");
      estadoEl.textContent = "";
      if (tipo === "ok") estadoEl.insertAdjacentHTML("afterbegin", CHECK);
      var sp = document.createElement("span"); sp.textContent = msg; estadoEl.appendChild(sp);
    };
    var validar = function () {
      var ok = true;
      form.querySelectorAll("[required]").forEach(function (campo) {
        var err = document.getElementById(campo.id + "-error");
        var valido = campo.type === "checkbox" ? campo.checked : campo.value.trim().length > 1;
        if (valido && campo.type === "email" && campo.value) valido = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(campo.value.trim());
        campo.setAttribute("aria-invalid", valido ? "false" : "true");
        if (err) err.textContent = valido ? "" : (campo.getAttribute("data-error") || "Revisá este campo.");
        if (!valido && ok) { ok = false; campo.focus(); }
      });
      return ok;
    };
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector(".trampa input").value) return; // bot
      if (Date.now() - inicio < 2500) { mostrar("Un momento… volvé a intentarlo en unos segundos.", "error"); return; }
      if (!validar()) { mostrar("Faltan algunos datos. Revisá los campos marcados.", "error"); return; }

      var d = new FormData(form);
      var datos = {
        nombre: (d.get("nombre") || "").toString().trim(),
        contacto: (d.get("contacto") || "").toString().trim(),
        modalidad: (d.get("modalidad") || "").toString(),
        lugar: (d.get("lugar") || "").toString().trim(),
        mensaje: (d.get("mensaje") || "").toString().trim().slice(0, 600),
        horario: (d.get("horario") || "").toString(),
        origen: (d.get("origen") || "").toString()
      };

      if (cfg.formEndpoint) {
        var boton = form.querySelector("[type=submit]");
        boton.disabled = true;
        boton.classList.add("cargando");
        mostrar("Enviando…");
        fetch(cfg.formEndpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", "Accept": "application/json" },
          body: JSON.stringify(Object.assign({ _subject: "Consulta desde la web" }, datos, ZONA ? { zona_horaria: ZONA.tz + " (" + ZONA.difTexto() + ")" } : {}))
        }).then(function (r) {
          if (!r.ok) throw new Error(r.status);
          form.reset();
          mostrar("Gracias. Recibí tu mensaje y te respondo a la brevedad por el medio que indicaste.", "ok");
          evento("formulario_enviado", { modalidad: datos.modalidad });
        }).catch(function () {
          mostrar("No se pudo enviar. Podés escribirme directamente por WhatsApp.", "error");
        }).finally(function () { boton.disabled = false; boton.classList.remove("cargando"); });
        return;
      }

      // Sin servicio de formularios: se arma el mensaje y se abre WhatsApp. No se guarda nada en servidores propios.
      var texto = "Hola, Nicolás. Soy " + datos.nombre + ". Te escribo desde tu web." +
        (datos.modalidad ? " Me interesa la atención " + datos.modalidad + "." : "") +
        (datos.lugar ? " Escribo desde " + datos.lugar + "." : "") +
        (datos.horario ? " Me queda mejor a la " + datos.horario.toLowerCase() + "." : "") +
        (datos.mensaje ? " " + datos.mensaje : "") +
        (datos.origen ? " (Te conocí por: " + datos.origen + ".)" : "") +
        (ZONA && ZONA.extranjero ? " Mi zona horaria: " + ZONA.lugar() + "; " + ZONA.difTexto() + "." : "") +
        " Mi contacto: " + datos.contacto;
      var url = "https://wa.me/" + cfg.whatsapp + "?text=" + encodeURIComponent(texto);
      evento("formulario_whatsapp", { modalidad: datos.modalidad });
      mostrar("Se abrió WhatsApp con tu mensaje listo para enviar. Si no se abrió, tocá el botón verde de WhatsApp.", "ok");
      window.open(url, "_blank", "noopener");
    });
  }

  /* ---------- Números que cuentan al aparecer ---------- */
  var contadores = document.querySelectorAll("[data-contar]");
  if (contadores.length && "IntersectionObserver" in window && !reducido) {
    var ioN = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        ioN.unobserve(en.target);
        var el = en.target, fin = parseInt(el.getAttribute("data-contar"), 10), pre = el.getAttribute("data-prefijo") || "";
        if (!fin) return;
        var t0 = null, dur = 1400;
        var paso = function (t) {
          if (!t0) t0 = t;
          var k = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - k, 3);
          el.textContent = pre + Math.round(fin * e);
          if (k < 1) requestAnimationFrame(paso);
        };
        el.textContent = pre + "0";
        requestAnimationFrame(paso);
      });
    }, { threshold: 0.6 });
    contadores.forEach(function (el) { ioN.observe(el); });
  }

  /* ---------- Barra de progreso de lectura ---------- */
  var barra = document.querySelector(".progreso-lectura span");
  var articulo = document.querySelector("article");
  // Con animaciones ligadas al scroll (CSS), el navegador la mueve sin JavaScript.
  var cssScroll = window.CSS && CSS.supports && CSS.supports("animation-timeline: scroll()") && !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (barra && articulo && !cssScroll) {
    var pendienteP = false;
    var actualizar = function () {
      pendienteP = false;
      var r = articulo.getBoundingClientRect();
      var total = r.height - window.innerHeight;
      var k = total > 0 ? Math.min(Math.max(-r.top / total, 0), 1) : 1;
      barra.style.transform = "scaleX(" + k.toFixed(4) + ")";
    };
    window.addEventListener("scroll", function () { if (!pendienteP) { pendienteP = true; requestAnimationFrame(actualizar); } }, { passive: true });
    actualizar();
  }

  /* ---------- Carrusel: puntos de posición y arrastre con mouse ---------- */
  document.querySelectorAll(".carrusel").forEach(function (car) {
    var pista = car.querySelector(".carrusel__pista");
    var puntos = car.querySelector(".carrusel__puntos");
    if (!pista) return;
    var items = pista.children;
    if (puntos) {
      for (var i = 0; i < items.length; i++) puntos.appendChild(document.createElement("i"));
      var marcar = function () {
        var w = items[0] ? items[0].getBoundingClientRect().width + 20 : 1;
        var idx = Math.round(pista.scrollLeft / w);
        if (pista.scrollLeft + pista.clientWidth >= pista.scrollWidth - 4) idx = items.length - 1;
        Array.prototype.forEach.call(puntos.children, function (p, n) { p.classList.toggle("activo", n === idx); });
      };
      pista.addEventListener("scroll", function () { requestAnimationFrame(marcar); }, { passive: true });
      marcar();
    }
    var x0 = 0, s0 = 0, activo = false, movio = false;
    pista.addEventListener("pointerdown", function (e) {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      activo = true; movio = false; x0 = e.clientX; s0 = pista.scrollLeft;
    });
    window.addEventListener("pointermove", function (e) {
      if (!activo) return;
      var dx = e.clientX - x0;
      if (Math.abs(dx) > 4) { movio = true; pista.classList.add("arrastrando"); }
      pista.scrollLeft = s0 - dx;
    });
    window.addEventListener("pointerup", function () {
      if (!activo) return;
      activo = false;
      pista.classList.remove("arrastrando");
      if (movio) {
        var w = items[0] ? items[0].getBoundingClientRect().width + 20 : 300;
        pista.scrollTo({ left: Math.round(pista.scrollLeft / w) * w, behavior: reducido ? "auto" : "smooth" });
      }
    });
    pista.addEventListener("click", function (e) { if (movio) { e.preventDefault(); movio = false; } }, true);
  });

  /* ---------- Indicador deslizante en el menú de escritorio ---------- */
  var lista = document.querySelector(".nav__lista");
  if (lista && !reducido && window.matchMedia("(hover: hover)").matches) {
    var ind = document.createElement("span");
    ind.className = "nav__indicador";
    var navEl = lista.parentElement;
    navEl.appendChild(ind);
    navEl.classList.add("nav--con-indicador");
    var ir = function (el) {
      if (!el) { ind.style.opacity = "0"; return; }
      var lr = navEl.getBoundingClientRect(), r = el.getBoundingClientRect();
      ind.style.width = (r.width - 24) + "px";
      ind.style.transform = "translateX(" + (r.left - lr.left + 12) + "px)";
      ind.style.opacity = "1";
    };
    var actual = function () {
      return lista.querySelector('.nav__enlace[aria-current="page"]') || lista.querySelector(".nav__desplegar[data-actual]");
    };
    lista.querySelectorAll(".nav__enlace, .nav__desplegar").forEach(function (el) {
      el.addEventListener("mouseenter", function () { ir(el); });
      el.addEventListener("focus", function () { ir(el); });
    });
    lista.addEventListener("mouseleave", function () { ir(actual()); });
    window.addEventListener("resize", function () { ir(actual()); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { ir(actual()); }); else ir(actual());
  }

  /* ---------- Asistente «Empezar en 3 pasos» ---------- */
  var asis = document.getElementById("asistente");
  if (asis) {
    var texto = asis.querySelector(".asistente__texto");
    var enviar = asis.querySelector(".asistente__enviar");
    var pasos = asis.querySelectorAll(".asistente__paso");
    var armar = function () {
      var v = function (n) { var el = asis.querySelector('input[name="' + n + '"]:checked'); return el ? el.value : ""; };
      var modalidad = v("modalidad"), horario = v("horario");
      var marcados = function (n) { return Array.prototype.slice.call(asis.querySelectorAll('input[name="' + n + '"]:checked')); };
      var unir = function (l) { return l.length > 1 ? l.slice(0, -1).join(", ") + " y " + l[l.length - 1] : l[0]; };
      var dias = marcados("dias").map(function (el) { return el.value.toLowerCase(); });
      var motivos = marcados("motivo");
      var noSe = motivos.some(function (el) { return !el.getAttribute("data-frase"); });
      var conocerme = motivos.some(function (el) { return el.value === "Conocerme más"; });
      var temas = motivos.filter(function (el) { return el.getAttribute("data-frase") && el.value !== "Conocerme más"; }).map(function (el) { return el.getAttribute("data-frase"); });
      var t = "Hola, Nicolás. Te escribo desde tu web.";
      if (temas.length === 1) t += " Quería consultarte por " + temas[0] + ".";
      else if (temas.length === 2) t += " Quería consultarte por " + temas[0] + " y por " + temas[1] + ".";
      else if (temas.length > 2) t += " Quería consultarte porque se me juntaron varias cosas: " + unir(temas) + ".";
      if (conocerme) t += temas.length ? " También me gustaría conocerme más." : " Me gustaría hacer terapia para conocerme más.";
      if (noSe) t += temas.length || conocerme ? " Igual todavía no sé bien por dónde empezar." : " Quería hacer una consulta, aunque todavía no sé bien por dónde empezar.";
      if (modalidad === "Presencial en Alta Gracia") t += " Prefiero atención presencial en Alta Gracia.";
      else if (modalidad === "Online") t += " Prefiero atención online.";
      if (horario && horario !== "Cualquiera") t += " Me queda mejor a la " + horario.toLowerCase() + (ZONA && ZONA.extranjero ? " (hora de " + ZONA.ciudad + ")" : "") + ".";
      if (dias.length) t += " Los días que mejor me quedan: " + unir(dias) + ".";
      if (ZONA && ZONA.extranjero) t += " Escribo desde " + ZONA.lugar() + "; allá es " + ZONA.difTexto() + ".";
      t += " ¿Tenés disponibilidad?";
      if (texto.textContent !== t) {
        texto.classList.add("cambiando");
        setTimeout(function () { texto.textContent = t; texto.classList.remove("cambiando"); }, 160);
      }
      enviar.href = "https://wa.me/" + cfg.whatsapp + "?text=" + encodeURIComponent(t);
      var completos = 0;
      pasos.forEach(function (p) {
        var lleno = !!p.querySelector("input:checked");  // franja o días cuentan como paso completo
        p.classList.toggle("completo", lleno);
        if (lleno) completos++;
      });
      asis.setAttribute("data-completos", completos);
      var actual = null;
      pasos.forEach(function (p) { p.classList.remove("actual"); if (!actual && !p.classList.contains("completo")) actual = p; });
      if (actual && completos > 0) actual.classList.add("actual");
      enviar.classList.toggle("listo", completos === pasos.length);
    };
    asis.addEventListener("change", armar);
    asis.addEventListener("submit", function (e) { e.preventDefault(); });
    enviar.addEventListener("click", function () { evento("asistente_enviado", {}); });
    armar();
  }

  /* ---------- Barra de contacto en celular: aparece al bajar ---------- */
  var barraM = document.querySelector(".barra-movil");
  if (barraM) {
    var pendienteB = false;
    var verBarra = function () {
      pendienteB = false;
      var fin = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 160;
      barraM.classList.toggle("visible", window.scrollY > window.innerHeight * 0.6 && !fin);
    };
    window.addEventListener("scroll", function () { if (!pendienteB) { pendienteB = true; requestAnimationFrame(verBarra); } }, { passive: true });
    verBarra();
  }

  var punteroFino = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* ---------- Cabecera inteligente: se oculta al bajar y vuelve al subir ---------- */
  if (cabecera && !reducido) {
    var ultimoY = window.scrollY, pendienteC = false;
    var cabeceraScroll = function () {
      pendienteC = false;
      var y = window.scrollY, delta = y - ultimoY;
      var ocultar = y > 240 && delta > 6 && !doc.classList.contains("menu-abierto") && !cabecera.contains(document.activeElement);
      if (ocultar) cabecera.classList.add("oculta");
      else if (delta < -6 || y < 240) cabecera.classList.remove("oculta");
      if (Math.abs(delta) > 6) ultimoY = y;
    };
    window.addEventListener("scroll", function () { if (!pendienteC) { pendienteC = true; requestAnimationFrame(cabeceraScroll); } }, { passive: true });
    cabecera.addEventListener("focusin", function () { cabecera.classList.remove("oculta"); });
  }

  /* ---------- Manifiesto: las palabras se encienden al desplazarse ---------- */
  var frase = document.querySelector(".manifiesto__frase");
  if (frase && !reducido && "IntersectionObserver" in window) {
    var palabras = [];
    var envolver = function (nodo) {
      Array.prototype.slice.call(nodo.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (t) {
            if (!t) return;
            if (/^\s+$/.test(t)) { frag.appendChild(document.createTextNode(t)); return; }
            var s = document.createElement("span"); s.className = "palabra"; s.textContent = t; frag.appendChild(s); palabras.push(s);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) envolver(n);
      });
    };
    envolver(frase);
    frase.classList.add("frase-viva");
    var pendienteF = false, activaF = false;
    var encender = function () {
      pendienteF = false;
      var r = frase.getBoundingClientRect(), h = window.innerHeight;
      var p = Math.min(Math.max((h * 0.88 - r.top) / (h * 0.88 - h * 0.3), 0), 1);
      var n = Math.round(p * palabras.length);
      palabras.forEach(function (w, i) { w.classList.toggle("encendida", i < n); });
    };
    new IntersectionObserver(function (es) { activaF = es[0].isIntersecting; if (activaF) encender(); }).observe(frase);
    window.addEventListener("scroll", function () { if (activaF && !pendienteF) { pendienteF = true; requestAnimationFrame(encender); } }, { passive: true });
  }

  /* ---------- Luz que sigue al cursor en tarjetas ---------- */
  if (punteroFino && !reducido) {
    document.querySelectorAll(".motivo, .articulo-tarjeta, .modalidad, .opinion, .rasgo, .canal").forEach(function (t) {
      t.classList.add("con-foco");
      t.addEventListener("pointermove", function (e) {
        var r = t.getBoundingClientRect();
        t.style.setProperty("--mx", (e.clientX - r.left) + "px");
        t.style.setProperty("--my", (e.clientY - r.top) + "px");
      });
    });
  }

  /* ---------- Botones principales con atracción magnética sutil ---------- */
  if (punteroFino && !reducido) {
    document.querySelectorAll(".hero .boton, .cta .boton, .cabecera__cta, .asistente__enviar").forEach(function (bt) {
      bt.addEventListener("pointermove", function (e) {
        var r = bt.getBoundingClientRect();
        var dx = (e.clientX - r.left - r.width / 2) / (r.width / 2), dy = (e.clientY - r.top - r.height / 2) / (r.height / 2);
        bt.style.setProperty("--magx", (dx * 5).toFixed(1) + "px");
        bt.style.setProperty("--magy", (dy * 4).toFixed(1) + "px");
      });
      bt.addEventListener("pointerleave", function () { bt.style.setProperty("--magx", "0px"); bt.style.setProperty("--magy", "0px"); });
    });
  }

  /* ---------- Hero: profundidad que responde al puntero ---------- */
  if (hero && punteroFino && !reducido) {
    var pendienteH = false, ex = 0, ey = 0;
    hero.addEventListener("pointermove", function (e) {
      ex = (e.clientX / window.innerWidth - 0.5) * 2; ey = (e.clientY / window.innerHeight - 0.5) * 2;
      if (!pendienteH) { pendienteH = true; requestAnimationFrame(function () {
        pendienteH = false; hero.style.setProperty("--px", ex.toFixed(3)); hero.style.setProperty("--py", ey.toFixed(3));
      }); }
    });
    hero.addEventListener("pointerleave", function () { hero.style.setProperty("--px", 0); hero.style.setProperty("--py", 0); });
  }

  /* ---------- Pausar animaciones continuas fuera de pantalla o con la pestaña oculta ---------- */
  if ("IntersectionObserver" in window) {
    var ioPausa = new IntersectionObserver(function (es) {
      es.forEach(function (en) { en.target.classList.toggle("en-pausa", !en.isIntersecting); });
    });
    document.querySelectorAll(".umbral, .orbitas, .hero__fondo, .modalidad__deco").forEach(function (el) { ioPausa.observe(el); });
  }
  document.addEventListener("visibilitychange", function () { doc.classList.toggle("pestana-oculta", document.hidden); });

  /* ---------- Saludo de WhatsApp (escritorio, una vez por visita) ---------- */
  var flot = document.querySelector(".wa-flotante");
  if (flot && window.matchMedia("(min-width: 641px)").matches && location.pathname.indexOf("/contacto") !== 0) {
    var visto = false;
    try { visto = sessionStorage.getItem("nb-saludo") === "1"; } catch (err) { /* sin almacenamiento */ }
    if (!visto) {
      setTimeout(function () {
        if (doc.classList.contains("menu-abierto")) return;
        var bur = document.createElement("div");
        bur.className = "wa-burbuja";
        bur.innerHTML = '<a href="' + flot.getAttribute("href") + '" target="_blank" rel="noopener" data-ubicacion="burbuja">¿Querés coordinar una primera entrevista? Escribime y lo vemos.</a><button type="button" aria-label="Cerrar mensaje">×</button>';
        flot.parentNode.insertBefore(bur, flot);
        requestAnimationFrame(function () { bur.classList.add("visible"); });
        var cerrar = function () { bur.classList.remove("visible"); setTimeout(function () { bur.remove(); }, 400); };
        bur.querySelector("button").addEventListener("click", cerrar);
        setTimeout(cerrar, 14000);
        try { sessionStorage.setItem("nb-saludo", "1"); } catch (err) { /* sin almacenamiento */ }
      }, 9000);
    }
  }

  /* ---------- Compartir: copiar enlace y menú nativo ---------- */
  document.querySelectorAll(".compartir").forEach(function (bloque) {
    var est = bloque.querySelector(".compartir__estado");
    var copiar = bloque.querySelector("[data-copiar]");
    var nativo = bloque.querySelector("[data-compartir]");
    if (copiar) copiar.addEventListener("click", function () {
      var url = copiar.getAttribute("data-copiar");
      var listo = function () { copiar.classList.add("copiado"); est.textContent = "Enlace copiado"; setTimeout(function () { copiar.classList.remove("copiado"); est.textContent = ""; }, 2400); evento("compartir", { metodo: "copiar" }); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(listo, function () { window.prompt("Copiá el enlace:", url); });
      else window.prompt("Copiá el enlace:", url);
    });
    if (nativo && navigator.share) {
      nativo.hidden = false;
      nativo.addEventListener("click", function () {
        navigator.share({ title: nativo.getAttribute("data-titulo"), url: nativo.getAttribute("data-compartir") }).then(function () { evento("compartir", { metodo: "nativo" }); }, function () {});
      });
    }
  });

  /* ---------- Buscador de artículos (Recursos) ---------- */
  var buscador = document.getElementById("buscar-articulos");
  if (buscador) {
    var tarjetas = document.querySelectorAll(".articulos .articulo-tarjeta");
    var estadoB = document.getElementById("buscar-estado");
    var normal = function (t) { return t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); };
    var textos = Array.prototype.map.call(tarjetas, function (t) { return normal(t.textContent); });
    var filtrar = function () {
      var q = normal(buscador.value.trim()), n = 0;
      tarjetas.forEach(function (t, i) {
        var ve = !q || q.split(/\s+/).every(function (p) { return textos[i].indexOf(p) > -1; });
        t.hidden = !ve; if (ve) n++;
      });
      estadoB.textContent = q ? (n ? n + (n === 1 ? " artículo" : " artículos") : "Sin resultados. Probá con otra palabra.") : "";
    };
    buscador.addEventListener("input", filtrar);
    var qInicial = new URLSearchParams(location.search).get("q");
    if (qInicial) { buscador.value = qInicial; filtrar(); }
  }

  /* ---------- Índice del artículo: resalta la sección en lectura ---------- */
  var indice = document.querySelector(".indice-articulo");
  if (indice && "IntersectionObserver" in window) {
    var enlacesI = indice.querySelectorAll("a");
    var ioI = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        enlacesI.forEach(function (a) { a.classList.toggle("activo", a.getAttribute("href") === "#" + en.target.id); });
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    enlacesI.forEach(function (a) { var h = document.getElementById(a.getAttribute("href").slice(1)); if (h) ioI.observe(h); });
  }

  /* ---------- Filtros del catálogo de laboratorios: tema, enfoque y nivel ---------- */
  var filtros = document.querySelector("[data-lab-filtros]");
  var catalogo = document.querySelector("[data-lab-catalogo]");
  if (filtros && catalogo) {
    var estFiltro = filtros.querySelector("[data-lab-filtros-estado]"), limpiar = filtros.querySelector("[data-lab-filtros-limpiar]");
    var GRUPOS = ["tema", "enfoque", "nivel"], estado = { tema: "", enfoque: "", nivel: "" };
    var items = Array.prototype.slice.call(catalogo.querySelectorAll(".lab-catalogo__item"));
    var botones = Array.prototype.slice.call(filtros.querySelectorAll("[data-grupo]"));
    var pasa = function (it, salvo) {
      return GRUPOS.every(function (g) { return g === salvo || !estado[g] || it.getAttribute("data-" + g) === estado[g]; });
    };
    var aplicar = function (animarCambio) {
      var animar = animarCambio && !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      var antes = new Map(), n = 0;
      if (animar) items.forEach(function (it) { if (!it.hidden) antes.set(it, it.getBoundingClientRect()); });
      items.forEach(function (it) { var ver = pasa(it); it.hidden = !ver; if (ver) n++; });
      // Conteos por opción, teniendo en cuenta los otros dos filtros.
      botones.forEach(function (b) {
        var g = b.getAttribute("data-grupo"), v = b.getAttribute("data-filtro");
        b.setAttribute("aria-pressed", estado[g] === v ? "true" : "false");
        if (!v) return;
        var c = items.filter(function (it) { return pasa(it, g) && it.getAttribute("data-" + g) === v; }).length;
        var sp = b.querySelector("[data-n]"); if (sp) sp.textContent = c;
        b.disabled = !c && estado[g] !== v;
      });
      if (animar) items.forEach(function (it) {
        if (it.hidden) return;
        var r0 = antes.get(it);
        if (!r0) { it.animate([{ opacity: 0, transform: "translateY(10px) scale(.98)" }, { opacity: 1, transform: "none" }], { duration: 380, easing: "cubic-bezier(.16,1,.3,1)" }); return; }
        var r1 = it.getBoundingClientRect(), dx = r0.left - r1.left, dy = r0.top - r1.top;
        if (dx || dy) it.animate([{ transform: "translate(" + dx + "px," + dy + "px)" }, { transform: "none" }], { duration: 420, easing: "cubic-bezier(.16,1,.3,1)" });
      });
      var activos = GRUPOS.filter(function (g) { return estado[g]; }).map(function (g) { return estado[g]; });
      estFiltro.textContent = (activos.length ? activos.join(" · ") + ": " : "") + n + (n === 1 ? " laboratorio" : " laboratorios");
      limpiar.hidden = !activos.length;
      // La dirección refleja los filtros, para poder compartirla.
      var params = new URLSearchParams(location.search);
      GRUPOS.forEach(function (g) {
        var b = estado[g] && filtros.querySelector('[data-grupo="' + g + '"][data-filtro="' + CSS.escape(estado[g]) + '"]');
        if (b) params.set(g, b.getAttribute("data-slug")); else params.delete(g);
      });
      var q = params.toString();
      history.replaceState(null, "", location.pathname + (q ? "?" + q : "") + location.hash);
    };
    // Filtros que llegan en la dirección (por ejemplo, desde el mapa de laboratorios).
    var inicial = new URLSearchParams(location.search);
    GRUPOS.forEach(function (g) {
      var slug = inicial.get(g);
      if (!slug) return;
      var b = filtros.querySelector('[data-grupo="' + g + '"][data-slug="' + CSS.escape(slug) + '"]');
      if (b) estado[g] = b.getAttribute("data-filtro");
    });
    filtros.hidden = false;
    filtros.addEventListener("click", function (e) {
      var b = e.target.closest("[data-grupo]");
      if (!b || b.disabled) return;
      estado[b.getAttribute("data-grupo")] = b.getAttribute("data-filtro");
      aplicar(true);
    });
    limpiar.addEventListener("click", function () { estado = { tema: "", enfoque: "", nivel: "" }; aplicar(true); });
    aplicar(false);
    // En celular cada grupo es una fila deslizable: mostrar la opción elegida.
    filtros.querySelectorAll('.lab-filtros__fila [aria-pressed="true"]').forEach(function (b) {
      var fila = b.parentNode;
      if (fila.scrollWidth > fila.clientWidth) fila.scrollLeft = Math.max(0, b.offsetLeft - fila.offsetLeft - 16);
    });
  }

  /* ---------- Recorridos de laboratorios ---------- */
  var CLAVE_HECHOS = "recorridos-hechos";
  var leerHechos = function () { try { return JSON.parse(localStorage.getItem(CLAVE_HECHOS)) || {}; } catch (e) { return {}; } };
  var guardarHechos = function (h) { try { localStorage.setItem(CLAVE_HECHOS, JSON.stringify(h)); } catch (e) {} };
  var recorridos = document.querySelectorAll("[data-recorrido]");
  if (recorridos.length) {
    var pintarRecorridos = function () {
      var h = leerHechos();
      recorridos.forEach(function (sec) {
        var cajas = sec.querySelectorAll(".recorrido__hecho input"), n = 0;
        cajas.forEach(function (c) { c.checked = !!h[c.value]; c.closest(".recorrido__paso").classList.toggle("recorrido__paso--hecho", c.checked); if (c.checked) n++; });
        sec.querySelector("[data-recorrido-progreso]").textContent = n ? n + " de " + cajas.length + " pasos hechos" : "";
        var barraR = sec.querySelector("[data-ruta-barra]"); if (barraR) barraR.style.width = (cajas.length ? Math.round(100 * n / cajas.length) : 0) + "%";
      });
    };
    document.addEventListener("change", function (e) {
      var c = e.target.closest(".recorrido__hecho input");
      if (!c) return;
      var h = leerHechos();
      if (c.checked) h[c.value] = 1; else delete h[c.value];
      guardarHechos(h);
      pintarRecorridos();
    });
    pintarRecorridos();
  }
  // En un laboratorio abierto desde un recorrido: barra con el paso, el anterior y el siguiente.
  var claveRec = new URLSearchParams(location.search).get("recorrido");
  if (claveRec && /^[a-z-]+$/.test(claveRec) && window.fetch) {
    fetch("/recorridos.json").then(function (r) { return r.json(); }).then(function (todos) {
      var rec = todos[claveRec]; if (!rec) return;
      var ruta = location.pathname, i = -1;
      rec.p.forEach(function (x, k) { if (x[0] === ruta) i = k; });
      if (i < 0) return;
      var esc = function (t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); };
      var enlace = function (x, txt) { return '<a href="' + esc(x[0]) + "?recorrido=" + claveRec + '">' + txt + "</a>"; };
      var volver = rec.u || "/recorridos-de-laboratorios/#" + claveRec;
      var barra = document.createElement("aside");
      barra.className = "recorrido-barra";
      barra.setAttribute("aria-label", "Recorrido");
      var hecho = !!leerHechos()[ruta];
      barra.innerHTML = '<p><a href="' + esc(volver) + '">' + (rec.u ? "Ruta: " : "Recorrido: ") + esc(rec.t) + "</a> · paso " + (i + (rec.u ? 2 : 1)) + " de " + (rec.p.length + (rec.u ? 2 : 0)) + "</p>" +
        '<div class="recorrido-barra__acciones">' +
        (i > 0 ? enlace(rec.p[i - 1], "← Anterior") : "") +
        '<button type="button" class="boton boton--secundario boton--chico" aria-pressed="' + hecho + '" data-recorrido-marcar>' + (hecho ? "Hecho ✓" : "Marcar como hecho") + "</button>" +
        (i < rec.p.length - 1 ? enlace(rec.p[i + 1], "Siguiente: " + esc(rec.p[i + 1][1]) + " →") : '<a href="' + esc(volver) + (rec.u ? "#cierre" : "") + '">' + (rec.u ? "Ir al cierre de la ruta →" : "Terminaste el recorrido →") + "</a>") +
        "</div>";
      // Debajo de la bajada del título, para que se vea sin bajar.
      var ancla = document.querySelector("main p.bajada");
      if (ancla) { barra.style.marginTop = "1.5rem"; ancla.parentNode.insertBefore(barra, ancla.nextSibling); }
      else { var destino = document.querySelector("main"); if (!destino) return; destino.insertBefore(barra, destino.firstChild); }
      barra.querySelector("[data-recorrido-marcar]").addEventListener("click", function () {
        var h = leerHechos(), b = this;
        if (h[ruta]) delete h[ruta]; else h[ruta] = 1;
        guardarHechos(h);
        b.setAttribute("aria-pressed", h[ruta] ? "true" : "false");
        b.textContent = h[ruta] ? "Hecho ✓" : "Marcar como hecho";
      });
    }).catch(function () {});
  }

  /* ---------- Atajo «/» para buscar ---------- */
  document.addEventListener("keydown", function (e) {
    if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target, tag = (t && t.tagName) || "";
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(tag) || (t && t.isContentEditable)) return;
    var campo = document.getElementById("buscar-sitio");
    e.preventDefault();
    if (campo) campo.focus(); else location.href = "/buscar/";
  });

  /* ---------- Modo claro / oscuro ---------- */
  var oscuroSistema = window.matchMedia("(prefers-color-scheme: dark)");
  var temaActual = function () { return doc.getAttribute("data-tema") || (oscuroSistema.matches ? "oscuro" : "claro"); };
  var marcarBotones = function () {
    var t = temaActual();
    document.querySelectorAll("button.tema-boton").forEach(function (b) {
      b.setAttribute("aria-label", t === "oscuro" ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
      b.setAttribute("aria-pressed", t === "oscuro" ? "true" : "false");
    });
  };
  document.querySelectorAll("button.tema-boton").forEach(function (b) {
    b.addEventListener("click", function () {
      var nuevo = temaActual() === "oscuro" ? "claro" : "oscuro";
      if (!reducido) { doc.classList.add("cambiando-tema"); setTimeout(function () { doc.classList.remove("cambiando-tema"); }, 600); }
      doc.setAttribute("data-tema", nuevo);
      try { localStorage.setItem("nb-tema", nuevo); } catch (err) { /* sin almacenamiento */ }
      marcarBotones();
      evento("cambio_tema", { tema: nuevo });
    });
  });
  if (oscuroSistema.addEventListener) oscuroSistema.addEventListener("change", marcarBotones);
  marcarBotones();

  /* ---------- Enlaces directos a preguntas frecuentes: abrir y resaltar ---------- */
  var abrirDestino = function () {
    if (!location.hash) return;
    var el; try { el = document.querySelector(location.hash); } catch (err) { return; }
    var det = el && (el.tagName === "DETAILS" ? el : el.closest("details"));
    if (det && !det.classList.contains("indice-articulo")) {
      det.open = true;
      det.classList.remove("destacada"); void det.offsetWidth; det.classList.add("destacada");
      setTimeout(function () { det.scrollIntoView({ behavior: reducido ? "auto" : "smooth", block: "center" }); }, 60);
    }
  };
  abrirDestino();
  window.addEventListener("hashchange", abrirDestino);

  /* ---------- Fotos diferidas que se funden al cargar ---------- */
  document.querySelectorAll('img[loading="lazy"]').forEach(function (img) {
    if (img.complete && img.naturalWidth) return;
    img.classList.add("por-cargar");
    var listo = function () { img.classList.add("cargada"); };
    img.addEventListener("load", listo, { once: true });
    img.addEventListener("error", listo, { once: true });
  });

  /* ---------- Volver arriba con anillo de progreso ---------- */
  var arriba = document.querySelector(".volver-arriba");
  if (arriba) {
    var pendienteA = false;
    var medir = function () {
      pendienteA = false;
      var max = document.documentElement.scrollHeight - window.innerHeight;
      var k = max > 0 ? window.scrollY / max : 0;
      arriba.style.setProperty("--avance", (1 - k).toFixed(3));
      arriba.classList.toggle("visible", window.scrollY > window.innerHeight * 1.5);
    };
    window.addEventListener("scroll", function () { if (!pendienteA) { pendienteA = true; requestAnimationFrame(medir); } }, { passive: true });
    arriba.addEventListener("click", function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: reducido ? "auto" : "smooth" });
      var destino = document.getElementById("contenido");
      if (destino) { destino.setAttribute("tabindex", "-1"); destino.focus({ preventScroll: true }); }
    });
    medir();
  }

  /* ---------- Aviso de zona horaria y conversor de horarios ---------- */
  if (ZONA) {
    document.querySelectorAll("[data-zona]").forEach(function (av) {
      if (!ZONA.extranjero) return;
      var pintar = function () {
        av.querySelector("[data-zona-lugar]").textContent = ZONA.lugar();
        av.querySelector("[data-zona-local]").textContent = ZONA.hora(ZONA.tz);
        av.querySelector("[data-zona-ar]").textContent = ZONA.hora(ZONA.ar);
        av.querySelector("[data-zona-dif]").textContent = ZONA.difTexto();
      };
      pintar(); setInterval(pintar, 30000);
      av.hidden = false;
    });
    document.querySelectorAll("[data-asistente-nota]").forEach(function (n) {
      if (!ZONA.extranjero) return;
      n.textContent = "Elegí el horario en tu hora local (" + ZONA.ciudad + "). Lo sumo al mensaje junto con tu zona horaria, para coordinar sin confusiones.";
      n.hidden = false;
    });
    document.querySelectorAll("[data-conversor]").forEach(function (cv) {
      var sel = cv.querySelector("select"), res = cv.querySelector("[data-conversor-resultado]");
      var zonaDestino = ZONA.extranjero ? ZONA.tz : "Europe/Madrid";
      var nombre = ZONA.extranjero ? ZONA.lugar() : "Madrid, España (ejemplo)";
      cv.querySelector("[data-conversor-lugar]").textContent = nombre;
      var calcular = function () {
        var hh = parseInt(sel.value, 10);
        var hoy = new Date();
        // Fecha de hoy a esa hora en Argentina (UTC−3 fijo)
        var utc = Date.UTC(hoy.getUTCFullYear(), hoy.getUTCMonth(), hoy.getUTCDate(), hh + 3, 0);
        var f = new Date(utc);
        var local = f.toLocaleString("es-AR", { timeZone: zonaDestino, weekday: "long", hour: "2-digit", minute: "2-digit", hour12: false });
        res.textContent = local.charAt(0).toUpperCase() + local.slice(1) + " h";
      };
      sel.addEventListener("change", calcular);
      calcular();
      cv.hidden = false;
    });
  }

  /* ---------- Medición de clics de contacto (si hay GA4 con consentimiento) ---------- */
  function evento(nombre, params) { if (typeof window.gtag === "function") window.gtag("event", nombre, params || {}); }
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[href]");
    if (!a) return;
    var h = a.getAttribute("href");
    if (h.indexOf("wa.me") > -1) evento("clic_whatsapp", { ubicacion: a.getAttribute("data-ubicacion") || "otro" });
    else if (/instagram|facebook|linkedin|doctoralia/.test(h)) evento("clic_red", { destino: a.hostname });
    else if (h.indexOf("maps.") > -1) evento("clic_mapa", {});
  });

  /* ---------- Consentimiento y Google Analytics 4 ---------- */
  if (cfg.ga4) {
    var clave = "nb-consentimiento";
    var guardado = null;
    try { guardado = localStorage.getItem(clave); } catch (err) { /* modo privado */ }
    var cargarGA = function () {
      var s = document.createElement("script");
      s.async = true;
      s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(cfg.ga4);
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", cfg.ga4, { anonymize_ip: true });
    };
    var banner = document.getElementById("consentimiento");
    if (guardado === "si") cargarGA();
    else if (guardado !== "no" && banner) {
      banner.hidden = false;
      banner.addEventListener("click", function (e) {
        var b = e.target.closest("[data-consentir]");
        if (!b) return;
        var v = b.getAttribute("data-consentir");
        try { localStorage.setItem(clave, v); } catch (err) { /* sin almacenamiento */ }
        banner.hidden = true;
        if (v === "si") cargarGA();
      });
    }
  }
})();

/* Disparador «Antes de leer»: hipótesis guardadas solo en este navegador. */
(function () {
  "use strict";
  if (!document.querySelector(".disparador")) return;
  function leer(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function guardar(k, v) { try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {} }
  document.querySelectorAll(".disparador__ver").forEach(function (b) {
    b.addEventListener("click", function () {
      var r = document.getElementById(b.getAttribute("aria-controls"));
      var abierta = r.classList.toggle("abierta");
      b.setAttribute("aria-expanded", abierta ? "true" : "false");
    });
  });
  document.querySelectorAll("input[data-disparador-op]").forEach(function (r) {
    var k = "nb-disp-op-" + r.getAttribute("data-disparador-op");
    if (leer(k) === r.value) r.checked = true;
    r.addEventListener("change", function () { if (r.checked) { guardar(k, r.value); refrescar(); } });
  });
  document.querySelectorAll("textarea[data-disparador]").forEach(function (t) {
    var k = "nb-disp-" + t.getAttribute("data-disparador");
    var v = leer(k); if (v) t.value = v;
    t.addEventListener("input", function () { guardar(k, t.value); refrescar(); });
  });
  function refrescar() {
    document.querySelectorAll("[data-disparador-vuelta]").forEach(function (li) {
      var k = li.getAttribute("data-disparador-vuelta");
      var txt = leer("nb-disp-" + k), op = leer("nb-disp-op-" + k), elegida = "";
      if (op !== null) {
        var inp = document.querySelector('input[data-disparador-op="' + k + '"][value="' + op + '"]');
        if (inp) elegida = inp.parentNode.textContent.trim();
      }
      var tuya = [elegida, txt].filter(Boolean).join(" · ");
      var span = li.querySelector(".disparador__tuya");
      span.querySelector("[data-disparador-tuya]").textContent = tuya;
      span.hidden = !tuya;
    });
  }
  refrescar();
})();

/* Disparador plegado: abrir las preguntas */
(function () {
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".disparador__abrir");
    if (!b) return;
    var sec = b.closest(".disparador");
    sec.classList.add("desplegado");
    b.setAttribute("aria-expanded", "true");
    var primero = sec.querySelector(".disparador__item input, .disparador__item textarea");
    if (primero) primero.focus({ preventScroll: true });
  });
})();

/* Términos del glosario: definición en el lugar, sin salir del texto */
(function () {
  if (!window.fetch || !window.DOMParser) return;
  var cache = {}, abierta = null;
  var cerrar = function () { if (abierta) { abierta.caja.remove(); abierta.enlace.setAttribute("aria-expanded", "false"); abierta = null; } };
  var cargar = function (url) {
    if (!cache[url]) cache[url] = fetch(url).then(function (r) { return r.text(); }).then(function (t) { return new DOMParser().parseFromString(t, "text/html"); });
    return cache[url];
  };
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a.enlace-glosario");
    if (!a) { if (abierta && !(e.target.closest && e.target.closest(".glosa"))) cerrar(); return; }
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    var partes = a.getAttribute("href").split("#");
    if (!partes[1]) return;
    e.preventDefault();
    if (abierta && abierta.enlace === a) { cerrar(); return; }
    cerrar();
    var caja = document.createElement("span");
    caja.className = "glosa"; caja.setAttribute("role", "note"); caja.id = "glosa-" + partes[1];
    caja.innerHTML = '<span class="glosa__texto">Cargando…</span>';
    a.insertAdjacentElement("afterend", caja);
    a.setAttribute("aria-expanded", "true"); a.setAttribute("aria-controls", caja.id);
    abierta = { caja: caja, enlace: a };
    cargar(partes[0]).then(function (doc) {
      var t = doc.getElementById(partes[1]);
      if (!t) { location.href = a.href; return; }
      var dt = t.querySelector("dt"), p = t.querySelector("dd p");
      var termino = dt ? dt.firstChild.textContent.trim() : a.textContent;
      caja.innerHTML = '<strong class="glosa__termino"></strong><span class="glosa__texto"></span><a class="glosa__mas" href="' + a.getAttribute("href") + '">Ver en el glosario →</a><button type="button" class="glosa__cerrar" aria-label="Cerrar">×</button>';
      caja.querySelector(".glosa__termino").textContent = termino;
      caja.querySelector(".glosa__texto").textContent = p ? p.textContent : "";
      caja.querySelector(".glosa__cerrar").addEventListener("click", function () { cerrar(); a.focus(); });
    }).catch(function () { location.href = a.href; });
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && abierta) { var a = abierta.enlace; cerrar(); a.focus(); } });
})();

/* Explorar: el mandala muestra la descripción del pétalo bajo el puntero o con foco. */
(function () {
  var m = document.querySelector("[data-mandala]");
  if (!m) return;
  var t = m.querySelector("[data-mandala-titulo]"), d = m.querySelector("[data-mandala-desc]");
  var t0 = t.textContent, d0 = d.textContent;
  m.querySelectorAll(".mandala__petalo").forEach(function (p) {
    function on() { t.textContent = p.getAttribute("data-nombre"); d.textContent = p.getAttribute("data-desc"); p.classList.add("activo"); }
    function off() { t.textContent = t0; d.textContent = d0; p.classList.remove("activo"); }
    p.addEventListener("mouseenter", on); p.addEventListener("focus", on);
    p.addEventListener("mouseleave", off); p.addEventListener("blur", off);
  });
})();

/* Atlas del cerebro y la mente: vistas 2D y 3D, capas, selección, zoom, recorridos, búsqueda y repaso. */
(function () {
  var cz = document.querySelector("[data-cz]");
  if (!cz) return;
  var D = null, capa = "", grupo = "", panel = cz.querySelector("[data-cz-ficha]");
  var leyenda = cz.querySelector("[data-cz-leyenda]");
  var estado = { colores: {}, atenuar: false, sel: "" };
  var recorridos = [], tour = null, quiz = null, modulo3d = null;
  var chico = window.matchMedia("(max-width: 40rem)");
  fetch(cz.getAttribute("data-cz-datos")).then(function (r) { return r.json(); }).then(function (d) { D = d; recorridos = d.rec || []; leer(); });
  function regs() { return cz.querySelectorAll(".cz-reg"); }
  function esc(t) { var e = document.createElement("span"); e.textContent = t == null ? "" : t; return e.innerHTML; }
  function vistaActual() { var b = cz.querySelector('[data-cz-vista][aria-selected="true"]'); return b && b.getAttribute("data-cz-vista"); }
  function es3d() { return vistaActual() === "3d"; }
  // --- estado compartido entre el dibujo y el 3D
  function aplicar() {
    var ids = Object.keys(estado.colores);
    regs().forEach(function (g) {
      var id = g.getAttribute("data-id"), c = estado.colores[id];
      g.classList.toggle("en-capa", !!c);
      g.classList.toggle("atenuado", estado.atenuar && !c && !g.classList.contains("cz-reg--lobulo"));
      if (c) g.style.setProperty("--c", c); else g.style.removeProperty("--c");
      g.classList.toggle("sel", id === estado.sel);
    });
    cz.dispatchEvent(new CustomEvent("cz:estado", { detail: estado }));
    return ids;
  }
  function pintar(ids, color) {
    estado.colores = {}; (ids || []).forEach(function (id) { estado.colores[id] = color; });
    estado.atenuar = !!ids; aplicar();
  }
  function verVista(id) {
    cz.querySelectorAll("[data-cz-vista]").forEach(function (b) { b.setAttribute("aria-selected", b.getAttribute("data-cz-vista") === id ? "true" : "false"); });
    cz.querySelectorAll("[data-cz-panel]").forEach(function (p) {
      var activo = p.getAttribute("data-cz-panel") === id;
      p.hidden = !activo;
      var src = activo && p.getAttribute("data-cz-src");
      if (src) {
        p.removeAttribute("data-cz-src");
        fetch(src).then(function (r) { return r.text(); }).then(function (h) { p.innerHTML = h; aplicar(); if (etq && !etq.checked) cz.classList.add("sin-etq"); })
          .catch(function () { p.innerHTML = '<p class="cz-aviso">No se pudo cargar esta vista.</p>'; p.setAttribute("data-cz-src", src); });
      }
    });
    zoom(0);
    if (id === "3d") abrir3d();
  }
  function mejorVista(ids) {
    if (es3d()) return;
    var act = vistaActual(), mejor = act, max = -1, actN = 0;
    cz.querySelectorAll("[data-cz-panel]").forEach(function (p) {
      if (p.getAttribute("data-cz-panel") === "3d") return;
      var vid = p.getAttribute("data-cz-panel");
      var n = 0; ids.forEach(function (id) { if (D && D.E[id] && D.E[id].v.indexOf(vid) > -1) n++; });
      if (p.getAttribute("data-cz-panel") === act) actN = n;
      if (n > max) { max = n; mejor = p.getAttribute("data-cz-panel"); }
    });
    if (actN < max) verVista(mejor);
  }
  function pintarCapa() {
    if (!D) return;
    var c = D.capas.filter(function (x) { return x.id === capa; })[0];
    var sel = cz.querySelector("[data-cz-capa-sel]"); if (sel) sel.value = capa;
    if (!c) { leyenda.hidden = true; estado.colores = {}; estado.atenuar = false; aplicar(); return; }
    leyenda.hidden = false;
    leyenda.innerHTML = "<p>" + esc(c.d) + "</p>" + c.g.map(function (g) {
      return '<button type="button" data-cz-grupo="' + g.id + '" aria-pressed="' + (grupo === g.id) + '" style="--c:' + g.c + '" title="' + esc(g.d) + '">' + esc(g.n) + "</button>";
    }).join("");
    var gs = grupo ? c.g.filter(function (g) { return g.id === grupo; }) : c.g;
    estado.colores = {};
    gs.slice().reverse().forEach(function (g) { g.e.forEach(function (id) { estado.colores[id] = g.c; }); });
    estado.atenuar = !!grupo; aplicar();
    if (grupo && gs[0]) mejorVista(gs[0].e);
  }
  function fichaHTML(id) {
    var e = D.E[id];
    return '<p class="antetitulo">' + esc(e.s) + "</p><h2>" + esc(e.n) + "</h2><p>" + esc(e.r) + "</p>" +
      (e.u ? "<p><strong>Dónde está.</strong> " + esc(e.u) + "</p>" : "") +
      (e.f.length ? "<p><strong>Participa en:</strong></p><ul>" + e.f.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "") +
      (e.p ? "<p>" + esc(e.p) + "</p>" : "") +
      (e.a.length ? "<p><strong>Para leer:</strong></p><ul>" + e.a.map(function (a) { return '<li><a href="' + a[1] + '">' + esc(a[0]) + "</a></li>"; }).join("") + "</ul>" : "") +
      (e.m3 ? '<p class="cz-aviso">En el modelo 3D: ' + esc(e.m3) + "</p>" : "") +
      '<p><a class="enlace-flecha" href="' + location.pathname.replace(/[^/]*$/, "") + id + '/">Ficha completa, con evidencia y referencias</a></p>';
  }
  function mostrarPanel(html) { panel.innerHTML = html; cz.classList.add("cz--panel"); }
  function seleccionar(id, desdeLista) {
    if (!D || !D.E[id]) return;
    if (quiz) return responderQuiz(id);
    estado.sel = id; aplicar();
    var e = D.E[id];
    if (!es3d() && e.v.length && e.v.indexOf(vistaActual()) < 0) verVista(e.v[0]);
    mostrarPanel('<button type="button" class="cz-cerrar" data-cz-cerrar aria-label="Cerrar">×</button>' + fichaHTML(id));
    if (desdeLista && !chico.matches && window.matchMedia("(max-width: 60rem)").matches) panel.scrollIntoView({ behavior: "smooth", block: "start" });
    try { history.replaceState(null, "", "#" + id); } catch (er) {}
  }
  function leer() {
    var h = location.hash.slice(1);
    if (h && D && D.E[h]) seleccionar(h); else if (h.indexOf("fen-") === 0) fen(h.slice(4)); else if (h.indexOf("rec-") === 0) empezarTour(h.slice(4));
  }
  // --- 3D a pedido
  function abrir3d() {
    if (modulo3d) return;
    var cont = cz.querySelector("[data-cz-3d]");
    modulo3d = "cargando";
    cont.classList.add("cargando");
    import(cont.getAttribute("data-modulo")).then(function (m) {
      modulo3d = m.iniciar(cont, { glb: cont.getAttribute("data-glb"), mapa: cont.getAttribute("data-mapa"), elegir: function (id) { seleccionar(id); }, estado: estado, nombre: function (id) { return D && D.E[id] ? D.E[id].n : ""; } });
      cz.addEventListener("cz:estado", function (ev) { modulo3d && modulo3d.actualizar && modulo3d.actualizar(ev.detail); });
    }).catch(function () {
      cont.innerHTML = '<p class="cz-aviso">No se pudo cargar el modelo 3D en este navegador. Podés seguir explorando con los esquemas.</p>';
      modulo3d = null;
    });
  }
  // --- clics
  cz.addEventListener("click", function (ev) {
    var t = ev.target.closest("[data-cz-vista],[data-cz-capa],[data-cz-grupo],[data-cz-sel],[data-cz-zoom],[data-cz-cerrar],[data-cz-pc],[data-cz-quiz],[data-cz-tour-ir],.cz-reg");
    if (!t) return;
    if (t.hasAttribute("data-cz-vista")) verVista(t.getAttribute("data-cz-vista"));
    else if (t.hasAttribute("data-cz-capa")) { capa = t.getAttribute("data-cz-capa"); grupo = ""; cz.querySelectorAll("[data-cz-capa]").forEach(function (b) { b.setAttribute("aria-pressed", b === t ? "true" : "false"); }); pintarCapa(); }
    else if (t.hasAttribute("data-cz-grupo")) { grupo = grupo === t.getAttribute("data-cz-grupo") ? "" : t.getAttribute("data-cz-grupo"); pintarCapa(); }
    else if (t.hasAttribute("data-cz-sel")) seleccionar(t.getAttribute("data-cz-sel"), true);
    else if (t.hasAttribute("data-cz-zoom")) zoom(+t.getAttribute("data-cz-zoom"));
    else if (t.hasAttribute("data-cz-cerrar")) { cz.classList.remove("cz--panel"); if (tour) salirTour(); if (quiz) salirQuiz(); }
    else if (t.hasAttribute("data-cz-pc")) pantallaCompleta();
    else if (t.hasAttribute("data-cz-quiz")) empezarQuiz();
    else if (t.hasAttribute("data-cz-tour-ir")) pasoTour(+t.getAttribute("data-cz-tour-ir"));
    else if (!moviendo) seleccionar(t.getAttribute("data-id"));
  });
  cz.addEventListener("keydown", function (ev) {
    var t = ev.target.closest && ev.target.closest(".cz-reg");
    if (t && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); seleccionar(t.getAttribute("data-id")); }
  });
  var etq = cz.querySelector("[data-cz-etq]");
  if (chico.matches) { etq.checked = false; cz.classList.add("sin-etq"); }
  etq.addEventListener("change", function (ev) { cz.classList.toggle("sin-etq", !ev.target.checked); });
  var capaSel = cz.querySelector("[data-cz-capa-sel]");
  if (capaSel) capaSel.addEventListener("change", function () { capa = capaSel.value; grupo = ""; cz.querySelectorAll("[data-cz-capa]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cz-capa") === capa ? "true" : "false"); }); pintarCapa(); });
  // --- buscador
  var buscar = cz.querySelector("[data-cz-buscar]");
  if (buscar) buscar.addEventListener("change", function () {
    if (!D) return;
    var q = buscar.value.trim().toLowerCase(); if (!q) return;
    var id = Object.keys(D.E).filter(function (k) { return D.E[k].n.toLowerCase() === q; })[0] ||
      Object.keys(D.E).filter(function (k) { return D.E[k].n.toLowerCase().indexOf(q) > -1; })[0];
    if (id) { seleccionar(id); buscar.value = ""; } else buscar.setCustomValidity && (buscar.title = "No encontré esa estructura");
  });
  // --- pantalla completa
  function pantallaCompleta() {
    if (document.fullscreenElement) document.exitFullscreen(); else if (cz.requestFullscreen) cz.requestFullscreen().catch(function () {});
  }
  // --- zoom: botones, Ctrl + rueda, pellizco, doble toque, arrastre
  var esc0 = 1, ox = 0, oy = 0, moviendo = false;
  function svgAct() { return cz.querySelector('[data-cz-panel="' + vistaActual() + '"] svg'); }
  function aplicarZoom() { var s = svgAct(); if (!s) return; s.querySelector(".cz-mundo").setAttribute("transform", "translate(" + ox + " " + oy + ") scale(" + esc0 + ")"); }
  function zoomEn(f, px, py) {
    var n = Math.min(5, Math.max(1, esc0 * f));
    ox = px - (px - ox) * n / esc0; oy = py - (py - oy) * n / esc0; esc0 = n;
    if (esc0 === 1) { ox = 0; oy = 0; }
    aplicarZoom();
  }
  function aSvg(s, cx, cy) { var r = s.getBoundingClientRect(), vb = s.viewBox.baseVal; return [vb.x + (cx - r.left) * vb.width / r.width, vb.y + (cy - r.top) * vb.height / r.height]; }
  function zoom(d) {
    if (es3d()) { if (modulo3d && modulo3d.zoom) modulo3d.zoom(d); return; }
    var s = svgAct(); if (!s) return;
    if (d === 0) { esc0 = 1; ox = 0; oy = 0; cz.querySelectorAll(".cz-mundo").forEach(function (m) { m.removeAttribute("transform"); }); return; }
    var vb = s.viewBox.baseVal; zoomEn(d > 0 ? 1.35 : 1 / 1.35, vb.x + vb.width / 2, vb.y + vb.height / 2);
  }
  var lienzo = cz.querySelector(".cz-lienzo"), punteros = {}, ini = null, pinza = null;
  lienzo.addEventListener("wheel", function (ev) {
    if (es3d() || !(ev.ctrlKey || ev.metaKey || esc0 > 1)) return;
    var s = svgAct(); if (!s) return; ev.preventDefault();
    var p = aSvg(s, ev.clientX, ev.clientY); zoomEn(ev.deltaY < 0 ? 1.15 : 1 / 1.15, p[0], p[1]);
  }, { passive: false });
  lienzo.addEventListener("dblclick", function (ev) { if (es3d()) return; var s = svgAct(); if (!s) return; var p = aSvg(s, ev.clientX, ev.clientY); zoomEn(1.6, p[0], p[1]); });
  lienzo.addEventListener("pointerdown", function (ev) {
    if (es3d()) return;
    punteros[ev.pointerId] = [ev.clientX, ev.clientY];
    var ks = Object.keys(punteros);
    if (ks.length === 2) { var a = punteros[ks[0]], b = punteros[ks[1]]; pinza = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), e: esc0 }; ini = null; }
    else if (esc0 > 1) { ini = [ev.clientX, ev.clientY, ox, oy]; moviendo = false; }
  });
  window.addEventListener("pointermove", function (ev) {
    if (!(ev.pointerId in punteros)) return;
    punteros[ev.pointerId] = [ev.clientX, ev.clientY];
    var s = svgAct(); if (!s) return;
    var ks = Object.keys(punteros);
    if (pinza && ks.length === 2) {
      var a = punteros[ks[0]], b = punteros[ks[1]], d = Math.hypot(a[0] - b[0], a[1] - b[1]);
      var p = aSvg(s, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); zoomEn(pinza.e * d / pinza.d / esc0, p[0], p[1]); moviendo = true; return;
    }
    if (!ini) return;
    var k = s.viewBox.baseVal.width / s.getBoundingClientRect().width, dx = (ev.clientX - ini[0]) * k, dy = (ev.clientY - ini[1]) * k;
    if (Math.abs(dx) + Math.abs(dy) > 4) moviendo = true;
    ox = ini[2] + dx; oy = ini[3] + dy; aplicarZoom();
  });
  function soltar(ev) { delete punteros[ev.pointerId]; if (Object.keys(punteros).length < 2) pinza = null; ini = null; setTimeout(function () { moviendo = false; }, 0); }
  window.addEventListener("pointerup", soltar); window.addEventListener("pointercancel", soltar);
  // --- fenómenos
  function fen(id) {
    if (!D || !D.fen[id]) return;
    document.querySelectorAll("[data-cz-fen]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cz-fen") === id ? "true" : "false"); });
    document.querySelectorAll("[data-cz-fen-panel]").forEach(function (p) { p.hidden = p.getAttribute("data-cz-fen-panel") !== id; });
    capa = ""; grupo = ""; leyenda.hidden = true;
    cz.querySelectorAll("[data-cz-capa]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cz-capa") === "" ? "true" : "false"); });
    pintar(D.fen[id].e, "#E08E4F"); mejorVista(D.fen[id].e);
  }
  // --- recorridos guiados
  function empezarTour(id) {
    var r = recorridos.filter(function (x) { return x.id === id; })[0]; if (!r) return;
    if (quiz) salirQuiz();
    tour = { r: r, i: 0 }; cz.classList.add("cz--tour"); pasoTour(0);
    cz.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  function pasoTour(i) {
    if (!tour) return;
    var r = tour.r; i = Math.max(0, Math.min(r.pasos.length - 1, i)); tour.i = i;
    var p = r.pasos[i];
    if (!es3d()) verVista(p.vista);
    estado.sel = ""; pintar(p.resaltar, "#E08E4F");
    var nombres = p.resaltar.map(function (id) { return D && D.E[id] ? '<button type="button" data-cz-sel="' + id + '" class="cz-chip">' + esc(D.E[id].n) + "</button>" : ""; }).join(" ");
    mostrarPanel('<button type="button" class="cz-cerrar" data-cz-cerrar aria-label="Salir del recorrido">×</button>' +
      '<p class="antetitulo">Recorrido · ' + esc(r.titulo) + "</p><h2>" + esc(p.titulo) + "</h2><p>" + esc(p.texto) + "</p>" +
      (nombres ? '<p class="cz-chips">' + nombres + "</p>" : "") +
      '<div class="cz-tour-nav"><button type="button" class="boton boton--secundario" data-cz-tour-ir="' + (i - 1) + '"' + (i === 0 ? " disabled" : "") + '>Anterior</button>' +
      '<span aria-live="polite">Paso ' + (i + 1) + " de " + r.pasos.length + "</span>" +
      (i < r.pasos.length - 1 ? '<button type="button" class="boton" data-cz-tour-ir="' + (i + 1) + '">Siguiente</button>' : '<button type="button" class="boton" data-cz-cerrar>Terminar</button>') + "</div>");
    try { history.replaceState(null, "", "#rec-" + r.id); } catch (er) {}
  }
  function salirTour() { tour = null; cz.classList.remove("cz--tour", "cz--panel"); pintar(null); }
  document.addEventListener("keydown", function (ev) {
    if (!tour || /INPUT|SELECT|TEXTAREA/.test((ev.target.tagName || ""))) return;
    if (ev.key === "ArrowRight") pasoTour(tour.i + 1); else if (ev.key === "ArrowLeft") pasoTour(tour.i - 1); else if (ev.key === "Escape") salirTour();
  });
  // --- repaso: ¿dónde está…?
  function visiblesActuales() {
    if (es3d()) return D && D.m3 ? D.m3.filter(function (id) { return D.E[id]; }) : [];
    var ids = [];
    cz.querySelectorAll('[data-cz-panel="' + vistaActual() + '"] .cz-reg:not(.cz-reg--lobulo)').forEach(function (g) { var id = g.getAttribute("data-id"); if (D.E[id] && ids.indexOf(id) < 0) ids.push(id); });
    return ids;
  }
  function empezarQuiz() {
    if (!D) return;
    if (tour) salirTour();
    var pool = visiblesActuales().sort(function () { return Math.random() - .5; }).slice(0, 8);
    if (!pool.length) return;
    quiz = { pool: pool, i: 0, ok: 0 }; etq.checked = false; cz.classList.add("sin-etq", "cz--quiz"); pintar(null); preguntar();
  }
  function preguntar() {
    var id = quiz.pool[quiz.i];
    mostrarPanel('<button type="button" class="cz-cerrar" data-cz-cerrar aria-label="Salir del repaso">×</button><p class="antetitulo">Repasá · ' + (quiz.i + 1) + " de " + quiz.pool.length +
      "</p><h2>¿Dónde está " + esc(D.E[id].n.toLowerCase().replace(/^(el|la|los|las) /, function (m) { return m; })) + "?</h2><p>Tocalo en el dibujo. Las etiquetas están ocultas mientras repasás.</p>");
  }
  function responderQuiz(id) {
    var ok = id === quiz.pool[quiz.i], correcto = quiz.pool[quiz.i];
    if (ok) quiz.ok++;
    estado.sel = correcto; estado.colores = {}; if (!ok) estado.colores[id] = "#B5524A"; estado.atenuar = false; aplicar();
    var ult = quiz.i === quiz.pool.length - 1;
    mostrarPanel('<button type="button" class="cz-cerrar" data-cz-cerrar aria-label="Salir del repaso">×</button><p class="antetitulo">Repasá · ' + (quiz.i + 1) + " de " + quiz.pool.length + "</p><h2>" +
      (ok ? "¡Bien!" : "Casi") + "</h2><p>" + (ok ? "" : "Tocaste " + esc(D.E[id].n) + ". ") + "La respuesta era <strong>" + esc(D.E[correcto].n) + "</strong>: " + esc(D.E[correcto].r) + "</p>" +
      (ult ? "<p><strong>Resultado: " + quiz.ok + " de " + quiz.pool.length + ".</strong></p><button type=\"button\" class=\"boton\" data-cz-quiz>Otra ronda</button>"
        : '<button type="button" class="boton" data-cz-quiz-sig>Siguiente</button>'));
    quiz.esperando = true;
    if (ult) { quiz = null; cz.classList.remove("cz--quiz"); }
  }
  function salirQuiz() { quiz = null; cz.classList.remove("cz--quiz"); estado.sel = ""; pintar(null); }
  cz.addEventListener("click", function (ev) {
    if (ev.target.closest("[data-cz-quiz-sig]") && quiz) { quiz.i++; estado.sel = ""; pintar(null); preguntar(); }
  });
  // --- comparar dos estructuras o dos fenómenos
  var COMP = ["#8E7FA8", "#4F8A6F", "#E08E4F"];
  function opcionesComparar(sel) {
    var o = '<optgroup label="Fenómenos">' + Object.keys(D.fen).map(function (k) { return '<option value="f:' + k + '"' + ("f:" + k === sel ? " selected" : "") + ">" + esc(D.fen[k].n) + "</option>"; }).join("") + "</optgroup>";
    o += '<optgroup label="Estructuras">' + Object.keys(D.E).sort(function (a, b) { return D.E[a].n.localeCompare(D.E[b].n); }).map(function (k) { return '<option value="e:' + k + '"' + ("e:" + k === sel ? " selected" : "") + ">" + esc(D.E[k].n) + "</option>"; }).join("") + "</optgroup>";
    return o;
  }
  function idsDe(v) { var p = v.split(":"); return p[0] === "f" ? D.fen[p[1]].e : [p[1]]; }
  function nombreDe(v) { var p = v.split(":"); return p[0] === "f" ? D.fen[p[1]].n : D.E[p[1]].n; }
  function comparar(a, b) {
    if (!D) return;
    if (tour) salirTour(); if (quiz) salirQuiz();
    a = a || "f:miedo"; b = b || "f:ansiedad";
    var A = idsDe(a), B = idsDe(b);
    estado.colores = {}; estado.sel = "";
    A.forEach(function (id) { estado.colores[id] = COMP[0]; });
    B.forEach(function (id) { estado.colores[id] = A.indexOf(id) > -1 ? COMP[2] : COMP[1]; });
    estado.atenuar = true; aplicar(); mejorVista(A.concat(B));
    function lista(ids, otros) { return "<ul>" + ids.map(function (id) { return D.E[id] ? '<li><button type="button" class="cz-chip" data-cz-sel="' + id + '">' + esc(D.E[id].n) + "</button>" + (otros.indexOf(id) > -1 ? " <small>(en ambos)</small>" : "") + "</li>" : ""; }).join("") + "</ul>"; }
    var comunes = A.filter(function (id) { return B.indexOf(id) > -1; });
    mostrarPanel('<button type="button" class="cz-cerrar" data-cz-cerrar aria-label="Cerrar comparación">×</button><p class="antetitulo">Comparar</p>' +
      '<div class="cz-comp"><label><span style="--c:' + COMP[0] + '"></span><select data-cz-comp="a">' + opcionesComparar(a) + '</select></label>' +
      '<label><span style="--c:' + COMP[1] + '"></span><select data-cz-comp="b">' + opcionesComparar(b) + "</select></label></div>" +
      '<p class="cz-comp-ley"><span style="--c:' + COMP[2] + '"></span> En ambos: ' + (comunes.length ? comunes.map(function (id) { return esc(D.E[id] ? D.E[id].n : id); }).join(", ") : "ninguna región en común") + ".</p>" +
      '<div class="cz-comp-cols"><div><h3>' + esc(nombreDe(a)) + "</h3>" + lista(A, B) + "</div><div><h3>" + esc(nombreDe(b)) + "</h3>" + lista(B, A) + "</div></div>" +
      '<p class="cz-aviso">Que dos fenómenos compartan regiones no significa que sean lo mismo: las mismas zonas participan de procesos distintos según la red en la que trabajan.</p>');
  }
  cz.addEventListener("change", function (ev) {
    var s = ev.target.closest && ev.target.closest("[data-cz-comp]"); if (!s) return;
    comparar(cz.querySelector('[data-cz-comp="a"]').value, cz.querySelector('[data-cz-comp="b"]').value);
  });
  cz.addEventListener("click", function (ev) { if (ev.target.closest("[data-cz-comparar]")) comparar(); });
  // --- clics fuera del explorador
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-cz-fen]"); if (b) { fen(b.getAttribute("data-cz-fen")); var p = document.getElementById("fen-" + b.getAttribute("data-cz-fen")); if (p) p.scrollIntoView({ behavior: "smooth", block: "nearest" }); return; }
    var r = ev.target.closest("[data-cz-tour]"); if (r) { empezarTour(r.getAttribute("data-cz-tour")); return; }
    var g = ev.target.closest("[data-cz-capa-grupo]");
    if (g) { var pr = g.getAttribute("data-cz-capa-grupo").split(":"); capa = pr[0]; grupo = pr[1];
      cz.querySelectorAll("[data-cz-capa]").forEach(function (x) { x.setAttribute("aria-pressed", x.getAttribute("data-cz-capa") === capa ? "true" : "false"); });
      pintarCapa(); cz.scrollIntoView({ behavior: "smooth", block: "start" }); }
  });
})();

/* Botón de imprimir (fichas del Atlas y otras páginas). */
document.addEventListener("click", function (ev) { if (ev.target.closest && ev.target.closest("[data-imprimir]")) window.print(); });

/* En la cultura: filtros por tipo de obra y por territorio. */
(function () {
  var f = document.querySelector("[data-cult-filtros]"); if (!f) return;
  var tipo = "", terr = "", cuenta = f.querySelector("[data-cult-cuenta]"), tarjetas = document.querySelectorAll("[data-cult-grilla] .cult-tarjeta");
  function aplicar() {
    var n = 0, tipos = tipo ? tipo.split(" ") : null;
    tarjetas.forEach(function (t) {
      var ok = (!tipos || tipos.indexOf(t.getAttribute("data-tipo")) > -1) && (!terr || (" " + t.getAttribute("data-terr") + " ").indexOf(" " + terr + " ") > -1);
      t.hidden = !ok; if (ok) n++;
    });
    cuenta.textContent = n === 1 ? "1 obra" : n + " obras";
  }
  f.addEventListener("click", function (ev) {
    var b = ev.target.closest("button"); if (!b) return;
    if (b.hasAttribute("data-cult-tipo")) { tipo = b.getAttribute("data-cult-tipo"); f.querySelectorAll("[data-cult-tipo]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); }
    if (b.hasAttribute("data-cult-terr")) { terr = b.getAttribute("data-cult-terr"); f.querySelectorAll("[data-cult-terr]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); }
    aplicar();
  });
})();

/* Filtros de artículos en /recursos/: texto, territorio y tipo de saber (con ?saber= y ?tema= en la URL). */
(function () {
  var f = document.querySelector("[data-rf]"); if (!f) return;
  var q = f.querySelector("[data-rf-q]"), cuenta = f.querySelector("[data-rf-cuenta]");
  var tarjetas = Array.prototype.slice.call(document.querySelectorAll(".articulos .articulo-tarjeta"));
  var terr = "", saber = "", t0 = null;
  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  var textos = tarjetas.map(function (t) { return norm(t.getAttribute("data-texto")); });
  function marcar(attr, val) { f.querySelectorAll("[" + attr + "]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute(attr) === val ? "true" : "false"); }); }
  function aplicar() {
    var palabras = norm(q.value).split(/\s+/).filter(Boolean), n = 0;
    tarjetas.forEach(function (t, i) {
      var ok = (!terr || (" " + t.getAttribute("data-terr") + " ").indexOf(" " + terr + " ") > -1) && (!saber || t.getAttribute("data-saber") === saber) &&
        palabras.every(function (p) { return textos[i].indexOf(p) > -1; });
      t.hidden = !ok; if (ok) n++;
    });
    cuenta.textContent = n === tarjetas.length ? tarjetas.length + " artículos" : n + " de " + tarjetas.length + " artículos";
  }
  f.addEventListener("click", function (ev) {
    var b = ev.target.closest("button"); if (!b) return;
    if (b.hasAttribute("data-rf-terr")) { terr = b.getAttribute("data-rf-terr"); marcar("data-rf-terr", terr); }
    if (b.hasAttribute("data-rf-saber")) { saber = b.getAttribute("data-rf-saber"); marcar("data-rf-saber", saber); }
    aplicar();
  });
  q.addEventListener("input", function () { clearTimeout(t0); t0 = setTimeout(aplicar, 150); });
  try { var u = new URLSearchParams(location.search); if (u.get("saber")) { saber = u.get("saber"); marcar("data-rf-saber", saber); } if (u.get("tema")) { terr = u.get("tema"); marcar("data-rf-terr", terr); } if (u.get("q")) q.value = u.get("q"); } catch (e) {}
  aplicar();
})();

/* Práctica del día: elige según el día del año (en la hora local de cada persona). */
(function () {
  var cajas = document.querySelectorAll("[data-practica-dia]"); if (!cajas.length) return;
  var temas = { calmarte: "Para calmarte", entenderte: "Para entenderte", vincularte: "Para vincularte", cuerpo: "Para el cuerpo", sentido: "Para el sentido", foco: "Para enfocarte" };
  function esc(t) { var e = document.createElement("span"); e.textContent = t; return e.innerHTML; }
  var hoy = new Date(), dia = Math.floor((hoy - new Date(hoy.getFullYear(), 0, 0)) / 864e5);
  fetch(cajas[0].getAttribute("data-src")).then(function (r) { return r.json(); }).then(function (ps) {
    var p = ps[dia % ps.length];
    cajas.forEach(function (c) {
      var h = c.querySelector("h2") ? "h2" : "h3";
      c.querySelector("[data-practica-cuerpo]").innerHTML = '<p class="antetitulo">' + esc(temas[p.tema] || "") + " · " + esc(p.duracion) + "</p><" + h + ">" + esc(p.titulo) + "</" + h + "><p>" + esc(p.texto) + '</p><p class="practica__origen">Sale del <a href="' + p.origen + '">' + esc(p.origen_t) + "</a>.</p>";
    });
  }).catch(function () {});
})();

/* Escuchar el artículo con la voz del navegador (Web Speech API). Nada se envía a ningún servidor. */
(function () {
  var caja = document.querySelector("[data-escuchar]");
  if (!caja || !("speechSynthesis" in window) || !window.SpeechSynthesisUtterance) return;
  caja.hidden = false;
  var play = caja.querySelector("[data-esc-play]"), stop = caja.querySelector("[data-esc-stop]"), estado = caja.querySelector("[data-esc-estado]");
  var sintesis = window.speechSynthesis, partes = [], i = 0, activo = false, pausado = false;
  function textos() {
    var raiz = document.querySelector(".prosa--articulo"), out = [];
    if (!raiz) return out;
    var h1 = document.querySelector("h1"); if (h1) out.push(h1.textContent);
    var els = raiz.querySelectorAll("h2, h3, p, li");
    for (var k = 0; k < els.length; k++) {
      var e = els[k];
      if (e.id === "para-seguir-leyendo" || e.closest(".fuentes")) break;
      if (e.closest("aside, .mapa-caja, .cult-caja, .destacado, .disparador, nav, details:not([open]), .indice, .faq, .escuchar")) continue;
      var t = e.textContent.replace(/\s+/g, " ").trim(); if (t.length > 1) out.push(t);
    }
    return out;
  }
  function voz() { var vs = sintesis.getVoices(); return vs.filter(function (v) { return /^es[-_]AR/i.test(v.lang); })[0] || vs.filter(function (v) { return /^es/i.test(v.lang); })[0] || null; }
  function decir() {
    if (i >= partes.length) { terminar(); return; }
    var u = new SpeechSynthesisUtterance(partes[i]); u.lang = "es-AR"; var v = voz(); if (v) u.voice = v; u.rate = 1;
    u.onend = function () { if (activo && !pausado) { i++; decir(); } };
    u.onerror = function () { if (activo) { i++; decir(); } };
    sintesis.speak(u); estado.textContent = "Leyendo… " + Math.round(i / partes.length * 100) + " %";
  }
  function terminar() { activo = false; pausado = false; i = 0; sintesis.cancel(); play.textContent = "Escuchar este artículo"; stop.hidden = true; estado.textContent = ""; }
  play.addEventListener("click", function () {
    if (!activo) { partes = textos(); i = 0; activo = true; pausado = false; play.textContent = "Pausar"; stop.hidden = false; sintesis.cancel(); decir(); }
    else if (!pausado) { pausado = true; sintesis.pause(); play.textContent = "Seguir"; estado.textContent = "En pausa"; }
    else { pausado = false; sintesis.resume(); play.textContent = "Pausar"; estado.textContent = "Leyendo…"; }
  });
  stop.addEventListener("click", terminar);
  window.addEventListener("pagehide", function () { sintesis.cancel(); });
})();

/* Mi recorrido: guardados, leídos, visitas para el avance de las rutas y diario privado. Todo queda en este dispositivo. */
(function () {
  var P = "lqth:";
  function leer(k, def) { try { var v = localStorage.getItem(P + k); return v ? JSON.parse(v) : def; } catch (e) { return def; } }
  function grabar(k, v) { try { localStorage.setItem(P + k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  var ruta = location.pathname, h1 = document.querySelector("h1");
  var titulo = h1 ? h1.textContent.replace(/\s+/g, " ").trim() : document.title;
  var tipo = /^\/recursos\/[^/]+\/$/.test(ruta) ? "Artículo" : /^\/(laboratorio|juego|ilusiones|test-|escala-|ejercicio-)/.test(ruta) ? "Práctica" :
    /^\/atlas\/[^/]+\/.+/.test(ruta) ? "Atlas" : /^\/rutas\/[^/]+\/$/.test(ruta) ? "Ruta" : "";
  // Visitas (para el avance de las rutas): solo rutas de contenido.
  if (tipo) { var vis = leer("visitas", {}); vis[ruta] = { t: titulo, f: Date.now(), k: tipo }; grabar("visitas", vis); }
  // Botón Guardar.
  var port = document.querySelector(".portada .contenedor, .portada .contenedor--texto");
  if (tipo && port) {
    var b = document.createElement("button"); b.type = "button"; b.className = "guardar";
    function pintar() { var g = leer("guardados", []); var esta = g.some(function (x) { return x.u === ruta; }); b.setAttribute("aria-pressed", esta ? "true" : "false"); b.innerHTML = (esta ? "★ Guardado" : "☆ Guardar") + '<span class="visualmente-oculto"> en Mi recorrido</span>'; }
    b.addEventListener("click", function () {
      var g = leer("guardados", []), i = -1;
      g.forEach(function (x, j) { if (x.u === ruta) i = j; });
      if (i > -1) g.splice(i, 1); else g.unshift({ u: ruta, t: titulo, k: tipo, f: Date.now() });
      grabar("guardados", g); pintar();
    });
    pintar(); port.appendChild(b);
    var a = document.createElement("a"); a.href = "/mi-recorrido/"; a.className = "guardar-ver"; a.textContent = "Mi recorrido"; port.appendChild(a);
  }
  // Leído: al llegar al final del artículo.
  var fin = document.querySelector(".prosa--articulo .destacado--aviso");
  if (tipo === "Artículo" && fin && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es, obs) {
      if (es[0].isIntersecting) { var l = leer("leidos", {}); l[ruta] = { t: titulo, f: Date.now() }; grabar("leidos", l); obs.disconnect(); }
    }).observe(fin);
  }
  // Página Mi recorrido.
  var mr = document.querySelector("[data-mi-recorrido]"); if (!mr) return;
  function esc(t) { var e = document.createElement("span"); e.textContent = t; return e.innerHTML; }
  function fecha(ms) { return new Date(ms).toLocaleDateString("es-AR", { day: "numeric", month: "short", year: "numeric" }); }
  function lista(items, vacio) { return items.length ? "<ul class='mr-lista'>" + items.join("") + "</ul>" : "<p class='mr-vacio'>" + vacio + "</p>"; }
  function render() {
    var g = leer("guardados", []), l = leer("leidos", {}), v = leer("visitas", {});
    mr.querySelector("[data-mr-guardados]").innerHTML = lista(g.map(function (x) { return "<li><a href='" + x.u + "'>" + esc(x.t) + "</a> <small>" + esc(x.k) + " · " + fecha(x.f) + "</small> <button type='button' class='mr-quitar' data-mr-quitar='" + x.u + "' aria-label='Quitar de guardados'>×</button></li>"; }),
      "Todavía no guardaste nada. Tocá «☆ Guardar» en cualquier artículo, laboratorio o ficha para tenerlo acá.");
    var ls = Object.keys(l).map(function (u) { return [u, l[u]]; }).sort(function (a, b) { return b[1].f - a[1].f; }).slice(0, 30);
    mr.querySelector("[data-mr-leidos]").innerHTML = lista(ls.map(function (x) { return "<li><a href='" + x[0] + "'>" + esc(x[1].t) + "</a> <small>" + fecha(x[1].f) + "</small></li>"; }), "Cuando termines de leer un artículo, va a aparecer acá.");
    var rutas = JSON.parse(mr.querySelector("[data-mr-rutas-datos]").textContent), out = [];
    rutas.forEach(function (r) {
      var hechos = r.p.filter(function (u) { return v[u]; }).length;
      if (hechos || v[r.u]) out.push("<li><a href='" + r.u + "'>" + esc(r.t) + "</a><span class='mr-barra' role='img' aria-label='" + hechos + " de " + r.p.length + " pasos'><span style='width:" + Math.round(hechos / r.p.length * 100) + "%'></span></span><small>" + hechos + " de " + r.p.length + " pasos</small></li>");
    });
    mr.querySelector("[data-mr-rutas]").innerHTML = lista(out, "Todavía no empezaste ninguna ruta. <a href='/rutas/'>Ver las rutas de aprendizaje</a>.");
    var d = leer("diario", []);
    mr.querySelector("[data-mr-entradas]").innerHTML = d.length ? d.map(function (e, i) { return "<article class='mr-entrada'><p class='mr-fecha'>" + fecha(e.f) + " <button type='button' class='mr-quitar' data-mr-borrar-entrada='" + i + "' aria-label='Borrar esta entrada'>×</button></p><p>" + esc(e.txt).replace(/\n/g, "<br>") + "</p></article>"; }).join("") : "<p class='mr-vacio'>Tu diario está vacío.</p>";
  }
  mr.addEventListener("click", function (ev) {
    var q = ev.target.closest("[data-mr-quitar]"); if (q) { grabar("guardados", leer("guardados", []).filter(function (x) { return x.u !== q.getAttribute("data-mr-quitar"); })); render(); return; }
    var be = ev.target.closest("[data-mr-borrar-entrada]"); if (be && confirm("¿Borrar esta entrada del diario?")) { var d = leer("diario", []); d.splice(+be.getAttribute("data-mr-borrar-entrada"), 1); grabar("diario", d); render(); return; }
    if (ev.target.closest("[data-mr-exportar]")) {
      var txt = leer("diario", []).slice().reverse().map(function (e) { return fecha(e.f) + "\n" + e.txt; }).join("\n\n———\n\n");
      var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([txt || "(diario vacío)"], { type: "text/plain;charset=utf-8" })); a.download = "mi-diario-lo-que-te-habita.txt"; document.body.appendChild(a); a.click(); a.remove();
    }
    if (ev.target.closest("[data-mr-borrar-todo]") && confirm("Se va a borrar todo lo guardado en este dispositivo: guardados, lecturas, avance y diario. ¿Seguro?")) {
      ["guardados", "leidos", "visitas", "diario"].forEach(function (k) { try { localStorage.removeItem(P + k); } catch (e) {} }); render();
    }
  });
  mr.querySelector("[data-mr-form]").addEventListener("submit", function (ev) {
    ev.preventDefault(); var ta = ev.target.querySelector("textarea"), t = ta.value.trim(); if (!t) return;
    var d = leer("diario", []); d.unshift({ f: Date.now(), txt: t }); if (!grabar("diario", d)) { alert("No se pudo guardar: tu navegador no permite almacenamiento local."); return; }
    ta.value = ""; render();
  });
  render();
})();

/* La psicología y otras disciplinas: mapa y filtros por área y por solidez. */
(function () {
  var d = document.querySelector("[data-dc]"); if (!d) return;
  var area = "", estado = "", svg = d.querySelector(".dc-mapa"), cuenta = d.querySelector("[data-dc-cuenta]");
  var tarjetas = d.querySelectorAll(".dc-tarjeta"), grupos = d.querySelectorAll("[data-dc-grupo]"), q = "", qi = d.querySelector("[data-dc-q]"), vacio = d.querySelector("[data-dc-vacio]");
  function norm(x) { return (x || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function marcar(sel, attr, val) { d.querySelectorAll(sel).forEach(function (x) { x.setAttribute("aria-pressed", x.getAttribute(attr) === val ? "true" : "false"); }); }
  function aplicar() {
    var n = 0;
    tarjetas.forEach(function (t) { var ok = (!area || t.getAttribute("data-dc-area") === area) && (!estado || t.getAttribute("data-dc-estado") === estado) && (!q || norm(t.getAttribute("data-dc-texto")).indexOf(q) > -1); t.hidden = !ok; if (ok) n++; });
    if (vacio) vacio.hidden = n > 0;
    grupos.forEach(function (g) { g.hidden = !g.querySelector(".dc-tarjeta:not([hidden])"); });
    marcar("button[data-dc-area]", "data-dc-area", area); marcar("[data-dc-area-svg]", "data-dc-area-svg", area);
    marcar("button[data-dc-estado]", "data-dc-estado", estado);
    if (svg) svg.classList.toggle("filtrando", !!area);
    cuenta.textContent = n === 1 ? "1 campo" : n + " campos";
  }
  function elegirArea(a, ir) {
    area = (a === area && ir) ? "" : a; aplicar();
    if (ir && area) { var g = document.getElementById(area); if (g) g.scrollIntoView({ behavior: "smooth", block: "start" }); }
  }
  d.addEventListener("click", function (ev) {
    var b = ev.target.closest("button, [data-dc-area-svg]"); if (!b) return;
    if (b.hasAttribute("data-dc-area-svg")) return elegirArea(b.getAttribute("data-dc-area-svg"), true);
    if (b.hasAttribute("data-dc-area")) { area = b.getAttribute("data-dc-area"); aplicar(); }
    if (b.hasAttribute("data-dc-estado")) { estado = b.getAttribute("data-dc-estado"); aplicar(); }
  });
  d.addEventListener("keydown", function (ev) {
    var g = ev.target.closest && ev.target.closest("[data-dc-area-svg]");
    if (g && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); elegirArea(g.getAttribute("data-dc-area-svg"), true); }
  });
  if (qi) qi.addEventListener("input", function () { q = norm(qi.value.trim()); aplicar(); });
  var h = location.hash.slice(1);
  if (h && d.querySelector('[data-dc-grupo="' + h + '"]')) { area = h; aplicar(); }
})();

/* Juego «¿Qué cruce es?». */
(function () {
  var j = document.querySelector("[data-dc-juego]"); if (!j) return;
  var datos = JSON.parse(j.querySelector("[data-dc-j-datos]").textContent), i = 0, pts = 0;
  var t = j.querySelector("[data-dc-j-t]"), op = j.querySelector("[data-dc-j-op]"), res = j.querySelector("[data-dc-j-res]"), sig = j.querySelector("[data-dc-j-sig]"), cuenta = j.querySelector("[data-dc-j-cuenta]");
  for (var k = datos.length - 1; k > 0; k--) { var r = Math.floor(Math.random() * (k + 1)), tmp = datos[k]; datos[k] = datos[r]; datos[r] = tmp; }
  datos = datos.slice(0, 8);
  function mostrar() {
    var p = datos[i]; cuenta.textContent = "Pregunta " + (i + 1) + " de " + datos.length; t.textContent = p.t; res.textContent = ""; sig.hidden = true; op.innerHTML = "";
    p.op.slice().sort(function () { return Math.random() - .5; }).forEach(function (o) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = o;
      b.addEventListener("click", function () {
        var bien = o === p.ok; if (bien) pts++;
        op.querySelectorAll("button").forEach(function (x) { x.disabled = true; if (x.textContent === p.ok) x.classList.add("ok"); else if (x === b) x.classList.add("mal"); });
        res.innerHTML = (bien ? "¡Bien! " : "Era <strong></strong>. ") + "<span></span> <a></a>";
        if (!bien) res.querySelector("strong").textContent = p.ok;
        res.querySelector("span").textContent = p.d; var a = res.querySelector("a"); a.href = p.url; a.textContent = "Leer el artículo";
        sig.hidden = false; sig.textContent = i < datos.length - 1 ? "Siguiente" : "Ver resultado"; sig.focus();
      });
      op.appendChild(b);
    });
  }
  sig.addEventListener("click", function () {
    i++;
    if (i < datos.length) return mostrar();
    cuenta.textContent = "Resultado"; t.textContent = "Acertaste " + pts + " de " + datos.length + ". Cada cruce tiene su artículo en el mapa de arriba."; op.innerHTML = ""; res.textContent = "";
    sig.textContent = "Jugar de nuevo"; sig.onclick = function () { location.reload(); };
  });
  mostrar();
})();
