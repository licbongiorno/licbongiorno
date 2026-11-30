# Arquitectura de información

## 1. Principios

1. **Dos caminos, un solo contenido.** Se puede entrar por *territorios* (qué experiencia) o por *preguntas* (qué me pasa). Ambos desembocan en las mismas páginas; no hay copias.
2. **Dos ejes independientes.** Territorios (experiencia) y Saberes (mirada). Hoy ambos están en `categoria`; se separan sin tocar las URLs existentes.
3. **Nada se mueve de lugar, todo gana puertas.** Los 602 artículos siguen en `/recursos/<slug>/`. Cambia cómo se llega.
4. **Máximo tres clics** desde la portada hasta cualquier contenido relevante (sección 7).
5. **El mandala no es la única navegación.** Siempre hay una lista equivalente en HTML.
6. **Progresivo.** Sin JavaScript se navega todo (hoy ya ocurre así).

## 2. Los dos caminos

```
Portada
 ├─ Camino A · Territorios   → /explorar/  → /explorar/<territorio>/ → artículo, ruta o laboratorio
 └─ Camino B · Preguntas     → /explorar/#preguntas → ruta (/rutas/<clave>/) → pasos (artículo → test → laboratorio)
```

| | Camino A: Territorios | Camino B: Preguntas |
|---|---|---|
| Para quién | Quien explora: «quiero entender mejor mi cuerpo» | Quien llega con algo concreto: «¿por qué repito patrones?» |
| Entrada | Mandala de tres círculos y seis pétalos | Lista de ~18–24 preguntas, agrupadas por territorio |
| Página destino | `/explorar/<territorio>/` | Una ruta existente (30 en `rutas.json`) |
| Qué reúne | Artículos, rutas y laboratorios del territorio | Disparador, 5 pasos y cierre |
| Cierre | Subtemas y saberes | «Cuándo consultar» y pedido de entrevista |

Cada pregunta es una tripleta **territorio + ruta + laboratorio**: «¿Por qué me cuesta poner límites?» → Vínculos → `/rutas/decir/` → `/laboratorio-de-asertividad/`. En `territorios.json` cada territorio ya trae 4 preguntas con su destino (24 en total); la meta es llegar a 30, una por ruta.

## 3. Ejes y facetas

| Eje | Cardinalidad | Fuente de datos | Dónde se ve |
|---|---|---|---|
| **Territorio** | 1..n por contenido | `territorios.json` + frontmatter `territorios:` | `/explorar/`, filtros de `/recursos/`, buscador |
| **Saber (escuela / filosofía / tradición / ciencia)** | 0..n | `mapa_autores.json` (escuelas), `series.json` y `mapa-mundi.json` (tradiciones); frontmatter `saberes:` | Atlas, fichas, filtros |
| **Tipo de saber** | 1 por contenido | frontmatter `tipo_de_saber:` (nuevo) | Sello en la ficha, filtro |
| **Formato** | 1 | tipo de página (artículo, laboratorio, test, escala, ejercicio, glosario, voces) | Buscador (ya existe: 8 tipos) |
| **Necesidad práctica** | 1 por laboratorio | `TEMAS_LAB` (8 temas) y propuesta de 6 necesidades | Practicar |
| **Región y época** | 0..1 | `linea-de-tiempo.json`, `mapa-mundi.json` | Atlas |

La categoría actual (`categoria`) **se conserva** como dato secundario y para las URLs `/recursos/<categoria>/`. Deja de ser la forma principal de navegar.

## 4. Menú principal

Hoy: `Sobre mí · Terapia ▾ (10) · Aprender ▾ (8) · Practicar ▾ (5)` en `NAV` (`build.py:552`).

Propuesto:

| Sección | Contenido | Cambios respecto de hoy |
|---|---|---|
| **Explorar** (nuevo) | Mandala (`/explorar/`), los seis territorios, preguntas, ¿Por dónde empiezo? | Absorbe `/por-donde-empezar/` |
| **Aprender** | **Atlas de saberes**: escuelas y autores (`/recursos/mapa-de-la-psicologia/`), psicologías del mundo, línea de tiempo, glosarios; **Rutas**; Artículos; Voces | El Atlas pasa a estar a la vista |
| **Practicar** | Laboratorios y herramientas **por necesidad**: calmarme, entenderme, vincularme, decidir, crear, reflexionar; Tests y escalas; Para descargar | Se ordena por necesidad, no por catálogo |
| **Terapia** | Igual, con las cuatro entradas geográficas agrupadas | Pulido |
| **Sobre mí** | Igual | Sin cambios |

**Herramientas no es una sección.** Es un **filtro dentro de Practicar**: «Tipo de herramienta» con respiraciones, meditaciones, diarios y descargables. Razón: no existe un conjunto de contenido distinto de los laboratorios; se trata de una forma de agrupar lo mismo.

Navegación móvil: sigue el patrón actual (`menu-movil`, `<details>` por grupo), con cinco grupos.

### Megamenú

Un megamenú solo en escritorio (≥1080 px, el corte actual de la cabecera), nunca en móvil.

| Columna | Aprender (ejemplo) |
|---|---|
| 1 | Atlas de saberes: Escuelas y autores · Psicologías del mundo · Línea de tiempo · Glosarios |
| 2 | Rutas de aprendizaje (3 destacadas + «Ver las 30») |
| 3 | Artículos por territorio (seis enlaces a `/explorar/<territorio>/`) |

Reglas de accesibilidad: abre con click o Enter/Espacio (`aria-expanded`, como `.nav__desplegar` hoy), no con *hover* solamente; Esc cierra y devuelve el foco; máximo 3 columnas y 12 enlaces.

## 5. Búsqueda

Hoy (`buscador.js`): carga `/buscar.json` (1734 entradas, 1,6 MB), filtra por 8 tipos, limita 60 resultados en «Todos» y 200 por tipo.

| Mejora | Detalle | Fase |
|---|---|---|
| Faceta **territorio** | Chips con los seis | 3 |
| Faceta **saber / tipo de saber** | Escuela, tradición, filosofía, ciencia | 4 |
| **Peso menor a glosarios** (39 % del índice) | Ordenar artículos y laboratorios primero; glosarios agrupados al final | 3 |
| Sugerencias por pregunta | «¿Por qué me siento así?» → ruta | 3 |
| Separar el índice | `buscar-base.json` (títulos y descripciones) + `buscar-texto.json` (cuerpos), cargado a pedido | 5 |
| Campo de búsqueda visible en `/explorar/` | Además del ícono de la cabecera (atajo `/`) | 3 |

Se mantiene que **nada se envía a un servidor**.

## 6. Filtros en listados

| Listado | Filtros propuestos |
|---|---|
| `/recursos/` | Territorio · Tipo de saber · Formato · Escuela · Duración de lectura |
| `/recursos/<categoria>/` | Territorio · Tipo de saber |
| `/laboratorios/` | Ya tiene filtros (`.lab-filtros`); sumar **Necesidad** y **Territorio** |
| `/psicologias-del-mundo/` | Región · Época · Concepto (glosario) |
| `/tests/` | Territorio · Tipo (test / escala / ejercicio) |

Los filtros se resuelven del lado del cliente con `data-*` en el HTML estático. Sin JavaScript la lista se ve entera.

## 7. Migas de pan y profundidad

Hoy: artículos `Inicio › Recursos › <Categoría> › Título`; laboratorios `Inicio › Recursos › Laboratorios › Título`.

| Tipo de página | Miga propuesta |
|---|---|
| Territorio | Inicio › Explorar › *Territorio* |
| Artículo | Inicio › Explorar › *Territorio principal* › Título (la categoría pasa a línea secundaria) |
| Laboratorio | Inicio › Practicar › *Necesidad* › Título |
| Ruta | Inicio › Aprender › Rutas › Título |
| Autor / escuela | Inicio › Aprender › Atlas › Autor |
| Glosario | Inicio › Aprender › Glosarios › Tradición |

La miga usa el **territorio principal** (el primero de `territorios:`), pero el artículo conserva su URL `/recursos/…`; el `BreadcrumbList` cambia en consecuencia.

**Profundidad máxima de 3 clics** desde la portada:

| Destino | Camino |
|---|---|
| Artículo de un territorio | Portada → `/explorar/<territorio>/` → artículo (2) |
| Laboratorio por pregunta | Portada → `/explorar/` → ruta → laboratorio (3) |
| Autor del Atlas | Portada → Aprender › Atlas → autor (2–3) |
| Glosario | Portada → Aprender › Glosarios → tradición (2) |
| Test | Portada → Practicar › Tests → test (2) |

Control: `validar.py` puede calcular la profundidad por BFS desde `/` y avisar de lo que supere 3 (ver `PLAN_IMPLEMENTACION.md`).

## 8. Enlazado interno y hubs

- **Hubs por territorio**: cada `/explorar/<territorio>/` reúne rutas, laboratorios, artículos y saberes del territorio con tope visible (12 artículos y «ver todos»), así se evita repetir los 1500 enlaces de `/recursos/`.
- **Bloques cruzados** en el artículo: «Ubicalo en la historia y en el mapa» (existe), «Laboratorios relacionados» (existe), **«Territorios de este texto»** (nuevo, 1–3 chips) y **sello de tipo de saber** (nuevo).
- **Mapa del sitio** (`/mapa-del-sitio/`, 1073 enlaces): se mantiene como respaldo para SEO y accesibilidad; no es navegación primaria.
