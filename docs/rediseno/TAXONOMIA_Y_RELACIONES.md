# Taxonomía y relaciones

Modelo de entidades del sitio, mapeado a los archivos reales del repo. La idea central: **casi todas las entidades ya existen como datos**; falta nombrarlas, darles un identificador común y relacionarlas de forma explícita.

## 1. Entidades

| Entidad | Qué es | Dónde vive hoy | Identificador | Estado |
|---|---|---|---|---|
| **Artículo** | Texto explicativo (602) | `contenido/blog/<slug>.md` | slug = nombre de archivo; URL `/recursos/<slug>/` | Existe. Frontmatter: `titulo`, `titulo_seo`, `descripcion`, `resumen`, `categoria`, `palabras_clave`, `respuesta`, `menciona`, `orden`, `estado`, `fecha`, `revision`, `lectura` |
| **Laboratorio** | Práctica interactiva (206) | Lista `LABORATORIOS` en `build.py`; página en `contenido/paginas/laboratorio-*.html`; JS en `assets/js/laboratorio-*.js` | ruta `/laboratorio-…/` | Existe. Campos: `titulo`, `ruta`, `tipo`, `descripcion`; temas en `TEMAS_LAB` (8); enfoques en `laboratorios-mapa.json` (12) |
| **Herramienta** | Práctica de uso inmediato: respiración, meditación, diario, descargable | Hoy son laboratorios (`laboratorio-de-respiraciones`, `laboratorio-de-meditacion`) y `assets/descargas/diario-de-suenos.pdf` | — | **Filtro**, no entidad nueva: campo `herramienta:` en el laboratorio |
| **Test / escala / ejercicio** | Instrumento de autoconocimiento (19) | `contenido/paginas/test-*`, `escala-*`, `ejercicio-*`; motor `test-motor.js` | ruta | Existe |
| **Autor** | Persona de la historia de la psicología (105 en el mapa) | `mapa_autores.json` → `autores[]` (`slug`, `corto`, `anios`, `x`, `escuela`, `origen`, `resumen`); citas en `voces/autores.json` | `slug` = slug del artículo | Existe; falta ficha propia ampliada |
| **Escuela** | Corriente psicológica (14) | `mapa_autores.json` → `escuelas[]` (`id`, `nombre`) | `id` (`jung`, `pa`, `hum`, `cc`…) | Existe |
| **Tradición** | Psicología de un pueblo o cultura (27 series) | `series.json`, `mapa-mundi.json` → `series` (`nombre`, `mapa`, `glosario`, `desc`) | clave (`africana`, `japonesa`…) | Existe |
| **Concepto** | Término técnico o cultural (673) | `glosario-*.json` (25 archivos): `termino`, `original`, `definicion[]` | `termino` + glosario | Existe; sin id estable entre glosarios |
| **Territorio** | Experiencia humana (6) | `contenido/territorios.json` → `territorios[]` (`id`, `nombre`, `dims`, `bajada`, `desc`, `preguntas`, `rutas`, `claves`) | `id` | **Nuevo** (esta tanda) |
| **Pregunta** | Entrada por necesidad (24 hoy) | `territorios.json` → `preguntas` `[texto, url]`; preguntas del `GUIA` (`/por-donde-empezar/`); FAQ del consultorio en `faq.json` (17) | texto | **Nuevo** como entidad; origen mixto |
| **Ruta** | Camino de 7 pasos (30) | `rutas.json` (`clave`, `titulo`, `bajada`, `pasos`, `llevar`, `consultar`) | `clave`; URL `/rutas/<clave>/` | Existe |
| **Época** | Período histórico (10 eras) | `linea-de-tiempo.json` → `eras[]` | `id` (`antiguedad`, `psicoanalisis`…) | Existe |
| **Región** | Zona del mundo (7 en la línea de tiempo; 175 países en el mapa) | `linea-de-tiempo.json` → `hitos[].region`; `mapa-mundi.json` → `paises` | `occidente`, `africa`… | Existe, con dos granularidades |
| **Hito** | Evento fechado (202) | `linea-de-tiempo.json` → `hitos[]` (`anio`, `titulo`, `era`, `region`, `enlaces`) | `hito-<slug del título>` | Existe |
| **Tipo de saber** | Estatus epistémico (5) | — | `evidencia`, `teoria`, `filosofia`, `tradicion`, `contemplativa` | **Nuevo**; frontmatter `tipo_de_saber:` |
| **Disparador** | Pregunta previa a leer | `contenido/disparadores/<slug>.json` (`autor`, `preguntas`, `abierta`) | slug del artículo o `ruta-<clave>` | Existe (838) |
| **Serie** | Orden de lectura de una tradición | `series.json` | clave | Existe (27) |

## 2. Relaciones

| Relación | De → a | Cardinalidad | Dónde se guarda | Estado |
|---|---|---|---|---|
| tiene territorio | Artículo, laboratorio, ruta, test → Territorio | n:m | `territorios:` en frontmatter o `territorios.json` (`claves`, `rutas`) | Nuevo |
| se mira desde | Contenido → Saber (escuela, tradición, filosofía) | n:m | `saberes:` (propuesto); hoy implícito en `mapa_autores`/`series` | Propuesto |
| tiene tipo de saber | Contenido → Tipo de saber | n:1 | `tipo_de_saber:` | Propuesto |
| pertenece a escuela | Autor → Escuela | n:1 (más `origen`) | `mapa_autores.json` | Existe |
| se vincula con | Autor ↔ Autor | n:m con tipo (`formacion`, `influencia`, `ruptura`, `dialogo`, `colaboracion`) | `mapa_autores.json` → `relaciones` (127) | Existe |
| pertenece a tradición | Artículo → Tradición | n:1 | `series.json` (221 artículos) | Existe |
| se ubica en | Hito → Época y Región; País → Tradición | n:1 | `linea-de-tiempo.json`; `mapa-mundi.json` | Existe |
| remite a | Hito → Artículo | n:m | `hitos[].enlaces` (198 artículos enlazados) | Existe |
| define | Concepto → Tradición/escuela | n:1 | `glosario-<x>.json` | Existe (implícito por archivo) |
| se explica en | Concepto → Artículo | n:m | `TERMINOS_GLOSARIO` en `build.py` (enlace automático) | Existe |
| conduce a | Pregunta → Territorio + Ruta + Laboratorio | 1:1:1 | `territorios.json` → `preguntas` | Nuevo |
| recorre | Ruta → pasos (artículo, test, laboratorio) | 1:5 | `rutas.json` → `pasos` | Existe |
| se practica en | Artículo → Laboratorio | n:m | `labs_de_articulo()` (por tema y enlaces) | Existe |
| menciona | Artículo → Entidad externa | n:m | `menciona` + `WIKI` (580 artículos) → `sameAs` en JSON-LD | Existe |

## 3. Metadatos propuestos en el frontmatter

Se agregan **sin romper nada** (todo opcional; lo que falte se completa por regla):

```yaml
territorios: vinculos, ciclos        # 1-3; el primero es el principal (miga y categoría visible)
saberes: psicoanalisis, apego        # ids de escuela, tradición, filosofía o ciencia
tipo_de_saber: teoria                # evidencia | teoria | filosofia | tradicion | contemplativa
```

`categoria` se mantiene. `palabras_clave` sigue alimentando SEO y la asignación automática.

## 4. Regla de asignación de territorios

1. Si el frontmatter trae `territorios:`, manda.
2. Si no, se cuentan coincidencias entre `claves` de cada territorio y `titulo` + `palabras_clave`; se conservan los territorios con puntaje alto (máximo 3).
3. Si no hay coincidencias, el contenido queda **sin territorio** y se lista en una cola de revisión (62 hoy, estimado).
4. Los laboratorios heredan de la ruta que los usa y de `TEMAS_LAB`.

## 5. Ejemplo A: de Jung al laboratorio de la sombra

```
Autor      carl-gustav-jung (escuela: jung «Psicología analítica», origen: pa)
  │ se vincula con → Freud (ruptura, 1907-1913), von Franz (formación)   [mapa_autores.relaciones]
  ├─ Artículo   /recursos/carl-gustav-jung/            categoria: Historia de la psicología
  ├─ Concepto   sombra → /glosario-junguiano/          (popover .glosa en los artículos)
  ├─ Artículo   /recursos/la-sombra-segun-jung/        categoria: Jung y psicología analítica
  ├─ Territorio Mundo interior (principal) · Sentido
  ├─ Tipo       Teoría y escuela clínica
  ├─ Ruta       /rutas/jung/  (carl-gustav-jung → laboratorio-recorrido-junguiano → la-sombra-segun-jung → laboratorio-de-sombra-y-arquetipos → laboratorio-de-suenos)
  └─ Laboratorio /laboratorio-de-sombra-y-arquetipos/   tema: Jung y autoconocimiento
```

Se ve el problema actual: *la misma persona* está en «Historia de la psicología» (su biografía) y en «Jung y psicología analítica» (sus ideas). Con ejes separados, ambos artículos comparten saber (analítica) y territorio (Mundo interior) y se enlazan sin depender de la categoría.

## 6. Ejemplo B: de Ubuntu a vínculos

```
Tradición  africana (27 series; 10 artículos)  → /recursos/mapa-de-la-psicologia-africana/
  ├─ Concepto  Ubuntu → /glosario-de-psicologia-africana/   «una persona es una persona a través de otras personas»
  ├─ Artículos /recursos/botho-hunhu-y-seriti/ · /recursos/la-persona-en-la-filosofia-akan/ · /recursos/ujamaa-y-harambee/ · /recursos/sankofa/
  ├─ Hito      Línea de tiempo, región africa (24 hitos)
  ├─ Territorio Vínculos (principal) · Sentido
  ├─ Tipo      Tradición cultural o espiritual
  └─ Laboratorio /laboratorio-de-ubuntu/  (tema: Vínculos)
        └─ Ruta  /rutas/soledad/  («Soledad y conexión»): la-soledad → laboratorio-de-soledad-y-conexion → laboratorio-del-encuentro → laboratorio-de-ubuntu → laboratorio-mi-mapa-de-vinculos
```

Observaciones: (a) la ruta ya existe, pero `territorios.json` la ubica en Vínculos, pero ningún dato la une con los artículos de la tradición africana; (b) el concepto Ubuntu vive en el glosario pero **no tiene una ficha propia**; es un candidato a «ficha de concepto» enlazada desde glosario, artículos y laboratorio; (c) el vínculo entre los artículos de la serie africana y Vínculos es *semántico*, hoy no figura en ningún dato: con `territorios:` queda explícito; (d) el sello «Tradición cultural» evita que el laboratorio se lea como técnica clínica.

## 7. Identificadores y consistencia

| Problema actual | Propuesta |
|---|---|
| Cada entidad usa su convención (slug, clave, id, `x`) | Prefijo lógico en los datos, sin tocar URLs: `autor:`, `escuela:`, `tradicion:`, `territorio:`, `ruta:`, `lab:` |
| Los glosarios no comparten id de concepto | `id` = `<glosario>/<termino-slug>` |
| Región en dos granularidades (7 vs. 175 países) | Tabla `pais → region` en `mapa-mundi.json` y usarla en el Atlas |
| `categoria` es texto libre | Mantenerla, validar que sea una de las 11 |

## 8. Validaciones nuevas para `validar.py`

1. `territorios:` solo con ids de `territorios.json`.
2. Cada ruta aparece en al menos un territorio (hoy falta `ansiedad-social`).
3. Cada laboratorio tiene un tema y, a futuro, una necesidad.
4. Todo artículo tiene al menos un territorio o está en la cola de revisión.
5. `tipo_de_saber` dentro de los cinco valores permitidos.
