# Auditoría UX de loquetehabita.com

Estado auditado: rama `claude/bold-ride-px7m0o`, build de noviembre de 2026. Todo lo que figura con número se midió con scripts sobre `contenido/`, `build.py` y `public/`. Lo que es juicio de diseño está dicho como tal. No hay analítica de uso ni pruebas con personas: las prioridades salen de la estructura, no de la conducta real.

## 1. Veredicto en tres líneas

- El sitio **no tiene un problema de contenido**: tiene 602 artículos, 206 laboratorios, 30 rutas, 25 glosarios con 673 términos, una línea de tiempo de 202 hitos y un mapa de 105 autores. Es una enciclopedia viva de psicología con un consultorio adentro.
- El problema es **encontrabilidad y jerarquía**: casi todo está a mano del buscador y de las listas largas, pero poco está *ordenado por la pregunta con la que llega una persona*.
- La palanca principal es separar dos ejes que hoy están fundidos en `categoria`: de qué **experiencia** trata algo (territorios) y desde qué **mirada** se lo piensa (saberes).

## 2. Qué se midió

| Dato | Valor | Fuente |
|---|---|---|
| Páginas generadas (`index.html`) | 1049; 1046 en `sitemap.xml` | `public/`, `build.py` |
| Validador | 1050 páginas, 0 errores, 0 avisos | `validar.py` |
| Artículos | 602, promedio 1478 palabras | `contenido/blog/*.md` |
| Categorías | 11; **70,1 %** (422) en dos: Psicología contemporánea 238, Historia de la psicología 184 | frontmatter `categoria` |
| Resto | Salud mental 45, Jung 25, Vínculos 21, Desarrollo personal 20, Ansiedad y emociones 16, Evaluación 15, Psicología básica 14, Meditación 14, Eneagrama 10 | idem |
| Laboratorios | 206 (en `LABORATORIOS` de `build.py`), 8 temas de agrupación, 12 enfoques en `laboratorios-mapa.json` | `build.py` |
| Tests / escalas / ejercicios | 8 / 8 / 3 | `contenido/paginas/` |
| Rutas | 30; cada una = 1 pregunta + 5 pasos + cierre (7 pasos visibles) | `rutas.json`, `pagina_ruta()` |
| Destinos de las rutas | 150 pasos, 132 destinos distintos, **solo 38 son artículos** | script |
| Series de psicologías del mundo | 27, con 221 artículos | `series.json` |
| Mapa de autores | 105 autores, 14 escuelas, 127 relaciones | `mapa_autores.json` |
| Línea de tiempo | 202 hitos, 10 eras, 7 regiones | `linea-de-tiempo.json` |
| Mapa mundi | 175 países, 28 series | `mapa-mundi.json` |
| Disparadores («Antes de leer») | 838 archivos (602 artículos más laboratorios y rutas) | `contenido/disparadores/` |
| Artículos sin ruta, serie, mapa de autores ni línea de tiempo | **230 de 602 (38 %)**: 89 de Contemporánea, 34 de Historia, 22 de Salud mental | script |
| Índice de búsqueda | 1734 entradas, 1,6 MB (392 KB comprimido); 673 son términos de glosario (39 %) | `public/buscar.json` |
| `/recursos/` | 525 KB de HTML, 1529 enlaces, sin filtros ni paginación | `public/recursos/` |
| `/recursos/psicologia-contemporanea/` | 170 KB, 582 enlaces | idem |
| Menú | 1 enlace directo + 3 desplegables (10, 8 y 5 entradas = 23) | `NAV`, `build.py:552` |
| Migas de pan | en 1048 páginas, con `BreadcrumbList` | `migas_schema()` |

Estimación de territorios (reproducida con el diccionario de `contenido/territorios.json`, coincidencia de subcadena en título más `palabras_clave`): ~90 % de los artículos cae en al menos un territorio, 62 quedan sin asignar (13 Evaluación, 23 Contemporánea, 17 Historia), y el promedio es de 2 territorios por artículo. Mundo interior ~291, Arte de vivir ~186, Vínculos ~171, Sentido ~150, Cuerpo ~147, Ciclos ~123. Es una primera pasada: hay que revisar a mano los 62 sin territorio.

## 3. Fortalezas (conservar)

1. **Rigor técnico y calidad de salida.** El validador revisa títulos, descripciones, canonical, H1 único, JSON-LD, enlaces internos, `alt`, `rel="noopener"` y coherencia FAQ visible = FAQ del schema. Pocas webs de 1000 URL llegan a 0 avisos.
2. **Datos estructurados completos.** `persona_schema`, `consultorio_schema`, `sitio_schema`, `migas_schema`, `faq_schema`, `Article` con `mentions`/`about` (campo `menciona`, 580 de 602 artículos), `DefinedTermSet` en los glosarios.
3. **Estructura de aprendizaje real.** Las rutas (disparador → leer → mirarte → practicar → cierre) y la navegación de serie (`bloque_serie`: «Serie X · n de N», anterior y siguiente) ya enseñan en orden.
4. **Conocimiento conectado.** `bloque_ubicar_articulo` enlaza un artículo con la línea de tiempo y el mapa mundi; `bloque_mapa` con el mapa de autores; `bloque_labs_articulo` con laboratorios.
5. **Glosarios con popover** (`.glosa`, `enlazar_glosario`): definición en el lugar, sin salir del texto.
6. **Fuentes al final** (`.fuentes`, «Fuentes y lecturas») y citas verificadas (`contenido/voces/`, «Voces que nos habitan»).
7. **Mejora progresiva y privacidad.** Sin JavaScript se lee todo; el progreso de rutas y disparadores queda solo en el navegador; la búsqueda corre en el cliente.
8. **Sistema visual propio** con tokens, modo oscuro (`oscuro.plantilla.css`), `prefers-reduced-motion` respetado (43 reglas entre CSS y JS), tipografías autoalojadas y objetivos táctiles de 44–52 px.
9. **Voz consistente**: voseo, honestidad clínica, avisos de límite («no reemplaza una consulta»), salida rápida a urgencias.

## 4. Problemas

| # | Problema | Evidencia | Prioridad |
|---|---|---|---|
| P1 | **Categorías cajón.** «Psicología contemporánea» (descripción: «otros temas de la psicología de hoy») y «Historia de la psicología» concentran el 70 %. No dicen nada sobre qué trata el contenido. | 238 + 184 de 602; `CATEGORIAS` | Alta |
| P2 | **`categoria` mezcla ejes.** Jung es una escuela; Ansiedad, un tema; Evaluación, un tipo de contenido; Eneagrama, un sistema; Meditación, una práctica; Psicología básica, un nivel. Una nota sobre apego en Ainsworth va a «Historia», una sobre apego en pareja a «Vínculos». | frontmatter | Alta |
| P3 | **Sin entrada por pregunta o necesidad.** La puerta de entrada es el motivo de consulta (clínico) o el buscador (si ya sabés qué buscar). `/por-donde-empezar/` y las rutas lo resuelven bien, pero no están en la portada ni en un mapa. | menú, home | Alta |
| P4 | **El Atlas está escondido.** El mapa de autores (`/recursos/mapa-de-la-psicologia/`), el mapa mundi y 23 de los 25 glosarios no figuran en el menú; solo 2 glosarios sí. Lo mejor del sitio se descubre por casualidad. | `NAV` | Alta |
| P5 | **38 % de los artículos sin hilo curado** (ni ruta, ni serie, ni mapa, ni línea de tiempo). Quedan solo en la lista de su categoría. | script | Alta |
| P6 | **Listas inmanejables.** `/recursos/` pesa 525 KB y 1529 enlaces; las categorías grandes, 580. Sin filtros ni orden alternativo. | `public/` | Media-alta |
| P7 | **Búsqueda pobre en facetas.** Filtra solo por 8 tipos; el 39 % del índice son glosarios, que compiten con los artículos. No filtra por territorio, saber, región ni época. Carga 1,6 MB al entrar. | `buscador.js` | Media |
| P8 | **Practicar es un cajón de sastre.** Mezcla orientación («¿Por dónde empiezo?»), catálogo (Laboratorios, Mapa de laboratorios), evaluación (Tests y escalas) y un recorrido propio (El mapa de lo que me habita). Cuatro páginas se superponen: `/por-donde-empezar/`, `/laboratorios/`, `/mapa-de-laboratorios/`, `/recorridos-de-laboratorios/`. | `NAV` | Media |
| P9 | **Migas incoherentes con el menú.** Un laboratorio muestra Inicio › Recursos › Laboratorios › X, pero el menú lo ubica en Practicar. `/laboratorios/` cuelga de Recursos solo en la miga. | `laboratorio-de-ubuntu` | Media |
| P10 | **Estatus epistémico invisible.** Una escala validada, una teoría psicoanalítica, una filosofía estoica y una práctica tibetana se presentan con la misma voz y el mismo diseño. Los tests sí traen aviso; los artículos, no. | fichas | Media |
| P11 | **Terapia desborda.** 10 entradas, cuatro de ellas geográficas (Alta Gracia, Paravachasca, online, online por país) con función SEO local más que de orientación. | `NAV` | Baja-media |
| P12 | **Paleta con acentos sin contraste.** Terracota `#F4A261` sobre beige da 1,84:1; salvia `#A3B18A`, 2,03:1; piedra `#AFAFAF`, 1,95:1. Ya está mitigado con `--terracota-profunda` (5,37:1) y `--salvia-profunda` (6,63:1) para texto, pero no hay regla escrita. | cálculo WCAG | Media |
| P13 | **No hay sello de tipo de saber ni de escuela en la ficha del artículo**, aunque el dato existe en parte (`mapa_autores.json`, `series.json`). | `render_articulo` | Media |
| P14 | **Redundancia entre mapas.** Línea de tiempo (7 regiones), mapa mundi (175 países) y 27 series tienen ejes parecidos (región/época) sin filtros compartidos. | json | Baja-media |

## 5. Oportunidades

- Un **mandala** como emblema y puerta (Cuerpo, Psique, Sentido; seis territorios) más una **lista equivalente** accesible.
- **Preguntas** como segunda puerta: cada una lleva a un territorio, una ruta y un laboratorio ya existentes. No hay que escribir contenido nuevo para empezar.
- **Dos ejes** (territorios y saberes) sobre el contenido actual, sin renombrar URLs ni duplicar páginas.
- **Atlas de saberes** reuniendo escuelas, autores, tradiciones, línea de tiempo y glosarios, con filtros que ya tienen datos (escuela, región, época).
- **Tipo de saber** como sello, para que el sitio sea honesto con la diferencia entre evidencia y tradición.
- **Practicar por necesidad** (calmarme, entenderme, vincularme, decidir, crear, reflexionar) usando los 8 `TEMAS_LAB` y los 12 enfoques que ya existen.

## 6. Qué conservar, mejorar, fusionar y crear

| Acción | Elemento |
|---|---|
| **Conservar tal cual** | URLs de los 602 artículos y 206 laboratorios; rutas; series; glosarios y popover; disparadores; validador; schema; modo oscuro; voces; tests y escalas |
| **Mejorar** | Portada (sumar mandala y preguntas sin quitar el consultorio); `/recursos/` (filtros por territorio, saber y tipo); buscador (facetas y peso menor de glosarios); migas (alinear con el menú); fichas de autor; menú Terapia (agrupar lo geográfico); contraste documentado |
| **Fusionar** | `/laboratorios/`, `/mapa-de-laboratorios/` y `/recorridos-de-laboratorios/` en una sola entrada «Laboratorios» con tres vistas (por necesidad, por enfoque, por recorrido); `/por-donde-empezar/` con `/explorar/` (preguntas) |
| **Crear** | `/explorar/` y seis `/explorar/<territorio>/` (ya hecho); Atlas de saberes; sello de tipo de saber; campo `saberes:` y `tipo_de_saber:` en el frontmatter; comparador de filosofías (fase tardía) |
| **Retirar del menú, no del sitio** | Categorías «Psicología contemporánea» e «Historia de la psicología» como entrada principal: pasan a ser filtros secundarios |

## 7. Prioridades

| Prioridad | Qué | Por qué |
|---|---|---|
| Alta | Territorios + preguntas + mandala (P1, P2, P3) | Resuelve el 70 % de cajones sin tocar URLs |
| Alta | Atlas visible en el menú (P4) | Expone lo más distintivo del sitio |
| Alta | Revisar los 62 sin territorio y los 230 sin hilo (P5) | Calidad de la asignación automática |
| Media | Filtros en `/recursos/` y buscador con facetas (P6, P7) | Escala |
| Media | Sello de tipo de saber (P10, P13) | Honestidad epistémica |
| Media | Reordenar Practicar y alinear migas (P8, P9) | Coherencia |
| Baja | Menú Terapia, comparador de filosofías (P11, P14) | Pulido |

## 8. Lo que no se pudo medir

Tiempo de carga real, Core Web Vitals, uso del buscador, tasa de rebote por categoría, recorrido real de las personas. Antes de la fase 3 conviene instalar analítica sin cookies (o revisar la actual) y medir cuántas personas usan `/explorar/` frente al menú.
