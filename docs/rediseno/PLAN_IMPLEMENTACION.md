# Plan de implementación

Principios del plan: (1) **no romper URLs ni SEO** (1046 URL indexables, 0 avisos en `validar.py`); (2) cada fase se publica sola y deja el sitio mejor aunque la siguiente no llegue; (3) datos primero, interfaz después; (4) todo cambio pasa por `python3 build.py && python3 validar.py`.

Numeración: lo que el equipo llamó «Fase 6 inicial» del plan original se cuenta acá como **Fase 1**. Esfuerzo: S = horas, M = 1–3 días, L = más de 3 días.

## Resumen

| Fase | Contenido | Prioridad | Esfuerzo | Estado |
|---|---|---|---|---|
| 0 | Auditoría y documentación (esta carpeta, 8 documentos) | Alta | S | **Hecho** |
| 1 | Territorios, `/explorar/`, mandala, preguntas | Alta | M | **Hecho en esta tanda** |
| 2 | Sello de tipo de saber, frontmatter y validaciones | Alta | M | Siguiente |
| 3 | Menú Explorar, Practicar por necesidad, filtros y buscador | Alta | L | Pendiente |
| 4 | Atlas de saberes y fichas de autor ampliadas | Media | L | Pendiente |
| 5 | Portada con mandala y cruces territorio × saber | Media | M | Pendiente |
| 6 | Cierre de huecos de contenido (continuo) | Media | L | En paralelo |
| 7 | Comparador de filosofías | Baja | L | Pendiente |
| 8 | Visión a 5 años | — | — | Horizonte |

## Fase 0: documentación (hecha)

Ocho documentos en `docs/rediseno/`: auditoría, concepto, arquitectura, sitemap, taxonomía, recorridos, design system y este plan. **Hecho cuando**: los revisa el dueño y se aprueban los seis territorios y los nombres de menú.

## Fase 1: Explorar (hecha en esta tanda)

| Entregable | Archivo / URL | Estado |
|---|---|---|
| Mapa de territorios (6) con dimensiones, bajada, 4 preguntas, rutas y palabras clave | `contenido/territorios.json` | Hecho |
| Asignación automática de territorios a todos los artículos por `palabras_clave` | `contenido/territorios.json` + `build.py` | Hecho |
| Corrección manual con `territorios:` en el frontmatter | frontmatter de `contenido/blog/*.md` | Hecho |
| Página con mandala interactivo y entrada por preguntas | `/explorar/` | Hecho |
| Seis páginas de territorio con artículos, rutas y laboratorios | `/explorar/mundo-interior/`, `/cuerpo/`, `/vinculos/`, `/ciclos/`, `/arte-de-vivir/`, `/sentido/` | Hecho |

**Criterio de hecho (a verificar antes de dar la fase por cerrada):**
1. `python3 build.py && python3 validar.py` sin errores ni avisos nuevos.
2. `public/explorar/` y los seis `public/explorar/<id>/index.html` existen y figuran en `sitemap.xml`.
3. El mandala: seis enlaces reales, `aria-label`, foco por teclado visible, lista equivalente en HTML, tarjetas verticales bajo 640 px, sin animación con `prefers-reduced-motion`.
4. Cada ruta de `rutas.json` figura en algún territorio (**hoy falta `ansiedad-social`**).
5. Revisión humana de la asignación automática: estimación propia, ~90 % de los 602 artículos recibe al menos un territorio y ~62 quedan sin asignar (Evaluación psicológica casi entera, Historia y Contemporánea).

**Verificado.** `/explorar/` y las seis páginas de territorio se generan con `build.py`; el validador da 0 errores y 0 avisos (1057 páginas).

## Fase 2: sello de tipo de saber

| Tarea | Detalle | Esfuerzo |
|---|---|---|
| Campos de frontmatter | `tipo_de_saber:` y `saberes:` opcionales | S |
| Valor por defecto por regla | `Evaluación psicológica` con escala → Evidencia; autores de `mapa_autores` → Teoría y escuela; series → Tradición; `Meditación y respiración` → Contemplativa | S |
| Componente `.sello-saber` | Ver `DESIGN_SYSTEM.md` §5.3 | S |
| Página «Qué significa cada sello» | Corta, con los cinco criterios | S |
| Etiquetado de laboratorios | En `LABORATORIOS`, campo `saber` | M |
| Revisión editorial por lotes | 602 artículos: empezar por los 105 autores y los 27 mapas | L |
| Chequeos en `validar.py` | Valores permitidos; sello visible en toda ficha con campo | S |

**Hecho cuando**: ≥ 90 % de artículos y laboratorios muestran sello, el dueño aprobó los textos, y ningún sello depende solo del color.

## Fase 3: menú, Practicar, filtros y buscador

1. **Menú Explorar** en `NAV` (`build.py:552`): nueva sección; mover `/por-donde-empezar/` adentro; megamenú en escritorio, `<details>` en móvil. *Hecho cuando*: Esc y Enter funcionan, `aria-expanded` correcto, no hay un nivel nuevo de profundidad.
2. **Practicar por necesidad**: seis vistas `/practicar/<necesidad>/` armadas desde `TEMAS_LAB` y `laboratorios-mapa.json` (calmarme, entenderme, vincularme, decidir, crear, reflexionar); filtro «Tipo de herramienta» (respiraciones, meditaciones, diarios, descargables). *Hecho cuando*: los 206 laboratorios están en al menos una necesidad.
3. **Fusionar** `/laboratorios/`, `/mapa-de-laboratorios/` y `/recorridos-de-laboratorios/` en tres vistas de una entrada; 301 de las que desaparezcan.
4. **Filtros en `/recursos/`**: territorio, tipo de saber, formato, escuela, con `data-*` y sin JavaScript degradando a lista completa. Objetivo: bajar el peso de 525 KB (paginar o plegar por territorio).
5. **Buscador**: facetas territorio y saber, glosarios al final, sugerencias por pregunta.
6. **Migas**: territorio principal en artículos; necesidad en laboratorios; actualizar `migas_schema`.
7. **Preguntas**: pasar de 24 a 30 (una por ruta) y revisar con gente real.

**Hecho cuando**: profundidad ≤ 3 clics para el 100 % de las páginas (BFS desde `/` agregado a `validar.py`), el buscador filtra por territorio y el peso de `/recursos/` baja al menos 50 %.

## Fase 4: Atlas de saberes

| Tarea | Detalle |
|---|---|
| Página `/atlas/` | Puerta única a escuelas y autores, psicologías del mundo, línea de tiempo y glosarios |
| **Fichas de autor ampliadas** | Hoy `mapa_autores.json` tiene `resumen`, años, escuela y 127 relaciones. Ficha: bio breve, obras clave, conceptos (con glosario), relaciones tipificadas, hitos, voces, laboratorios y tipo de saber |
| Filtros por **región, época y concepto** | Tabla `pais → region` en `mapa-mundi.json`; `era` de `linea-de-tiempo.json`; conceptos desde los 25 glosarios (id estable `<glosario>/<termino>`) |
| Unificar el mapa y la línea | Un mismo filtro de región/época para mapa mundi, línea de tiempo y series |
| Ficha de concepto | Empezar con 20 (Ubuntu, sombra, apego, ataraxia, amae, ikigai…) |

**Hecho cuando**: cualquier autor o concepto es alcanzable en ≤ 3 clics desde la portada, filtrar por región devuelve el mismo resultado en las tres vistas, y cada ficha de autor tiene al menos fuente primaria y sello.

## Fase 5: portada y cruces

- **Rediseño de portada**: el mandala como emblema en el primer pliegue, sin sacar el consultorio (el hero del terapeuta y los CTA se mantienen). Orden propuesto: hero → mandala y preguntas → «Lo que te habita» → motivos → proceso → recursos → contacto. Prueba A/B simple (con el mandala y sin él) midiendo clics a `/explorar/` y a `/contacto/`.
- **Cruces** `/explorar/<territorio>/<saber>/` solo cuando haya ≥ 8 contenidos.
- **Índice de búsqueda dividido** (base liviana y textos a pedido) para bajar el 1,6 MB inicial.

**Hecho cuando**: el LCP de la portada no empeora, los CTA de terapia siguen en el primer pliegue en móvil, y `/explorar/` recibe al menos un 15 % de los clics de la portada (meta a validar con datos).

## Fase 6: contenido (continuo)

| Hueco medido | Acción |
|---|---|
| 62 artículos sin territorio | Cola de revisión manual; completar `territorios:` |
| 230 artículos sin ruta, serie, mapa de autores ni línea de tiempo | Priorizar los 89 de Contemporánea: asignarlos a una serie, ruta o recorrido |
| `ansiedad-social` sin territorio | Asignar |
| Las rutas solo enlazan 38 artículos distintos | Hacer rutas más variadas o agregar «Para profundizar» por territorio |
| Territorio *Arte de vivir* (Trabajo, hábitos, creatividad) con pocas piezas propias | Planificar 8–10 artículos y 2–3 laboratorios |
| Territorio *El cuerpo que habitamos*: sexualidad y ecopsicología | Revisar si hay contenido; si no, no prometerlo en la tarjeta |

## Fase 7: comparador de filosofías

`/atlas/comparador/`: elegir 2 o 3 filosofías o tradiciones (estoicismo, epicureísmo, taoísmo, Ubuntu, existencialismo) y compararlas frente a una misma pregunta (la pérdida, el deber, la felicidad). Datos: matriz en JSON con fuentes y sello; sin juicio de valor.
**Hecho cuando**: ≥ 6 filosofías, ≥ 5 preguntas, cada celda con cita o referencia, tabla accesible, modo texto sin JavaScript.

## Fase 8: visión a 5 años

Horizonte y no compromiso; depende de recursos y de lo que muestren los datos.

| Año | Objetivo |
|---|---|
| 1 | Taxonomía estable y verificada; menú nuevo; medición de uso de `/explorar/` |
| 2 | Atlas completo con fichas de concepto y comparador; ≥ 150 fichas de autor |
| 3 | Recorridos personales guardados en el dispositivo (sin cuentas), uso sin conexión |
| 4 | Revisión por pares de los sellos; sección de ensayos con firma invitada |
| 5 | Referencia en español de psicologías plurales: datos abiertos (glosarios y línea de tiempo en JSON con licencia clara), versión accesible en lectura fácil |

## Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| La asignación automática etiqueta mal | Muestreo de 60 artículos antes de publicar; `territorios:` manual manda |
| Cambiar el menú baja el SEO de páginas de terapia | No tocar URLs de terapia; mantener Terapia a la vista; monitorear Search Console 4 semanas |
| El mandala es lindo pero no se usa | Lista equivalente siempre; medir; no sacar la navegación actual hasta tener datos |
| Sobrecarga editorial del sello | Reglas por defecto; empezar por lo más visible |
| Confundir autoconocimiento con tratamiento | Mantener avisos, `/ayuda-urgente/` y «Cuándo consultar»; no usar lenguaje diagnóstico |

## Medición

Sin cookies y sin enviar texto de usuario: clics desde `/explorar/`, uso de filtros, profundidad media, búsquedas sin resultado (solo conteo), lecturas por sesión, solicitudes de entrevista tras una ruta. Línea de base: tomarla **antes** de la Fase 3.
