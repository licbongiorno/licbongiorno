# Sitemap

Convenciones: sin marca = existe hoy en `public/`; **(nuevo)** = creado en esta tanda (Fase 6 inicial); **(propuesto)** = no existe, es parte del plan. Las URLs de contenido existente **no cambian**. Cantidades medidas en el repo. Donde hay cientos de páginas se muestra un patrón y ejemplos reales, no la lista completa (la lista completa está en `/mapa-del-sitio/`).

## 1. Árbol por sección del menú propuesto

```
/                                          Portada (propuesto: sumar mandala y preguntas)
│
├── EXPLORAR  (nuevo menú)
│   ├── /explorar/                         (nuevo) mandala + entrada por preguntas (#preguntas)
│   ├── /explorar/mundo-interior/          (nuevo) Territorio 1
│   ├── /explorar/cuerpo/                  (nuevo) Territorio 2 · «El cuerpo que habitamos»
│   ├── /explorar/vinculos/                (nuevo) Territorio 3
│   ├── /explorar/ciclos/                  (nuevo) Territorio 4 · «Ciclos y crisis de la vida»
│   ├── /explorar/arte-de-vivir/           (nuevo) Territorio 5
│   ├── /explorar/sentido/                 (nuevo) Territorio 6 · «Sentido y espiritualidad»
│   └── /por-donde-empezar/                existe · se integra con /explorar/ (redirección, propuesto)
│
├── APRENDER
│   ├── /atlas/                            (propuesto) Atlas de saberes: puerta única
│   │   ├── Escuelas y autores   → /recursos/mapa-de-la-psicologia/        105 autores, 14 escuelas
│   │   ├── Psicologías del mundo → /psicologias-del-mundo/                27 series, 175 países
│   │   ├── Línea de tiempo       → /linea-de-tiempo-de-la-psicologia/     202 hitos, 10 eras
│   │   ├── Glosarios             → ver §2                                 25 glosarios, 673 términos
│   │   └── Voces                 → /recursos/voces-que-nos-habitan/       citas verificadas
│   ├── /rutas/                            índice de 30 rutas (ver §3)
│   ├── /recursos/                         Artículos: 602 (ver §4)
│   └── /recursos/#para-descargar          existe · Diario de sueños (PDF en assets/descargas/)
│
├── PRACTICAR
│   ├── /laboratorios/                     catálogo de 206 laboratorios
│   │   ├── /mapa-de-laboratorios/         por enfoque y por tema (existe)
│   │   └── /recorridos-de-laboratorios/   19 recorridos (existe)
│   ├── /practicar/<necesidad>/            (propuesto) calmarme · entenderme · vincularme · decidir · crear · reflexionar
│   ├── /tests/                            8 tests, 8 escalas, 3 ejercicios (ver §5)
│   ├── /el-mapa-de-lo-que-me-habita/      recorrido en nueve estaciones (existe)
│   └── /recursos/psicoquiz/               PsicoQuiz (existe)
│
├── TERAPIA
│   ├── /terapia-junguiana/  /enfoque/  /motivos-de-consulta/  /primera-consulta/
│   ├── /preguntas-frecuentes/  /opiniones/
│   └── Modalidades y lugares: /psicologo-alta-gracia/  /psicologo-valle-de-paravachasca/  /terapia-online/  /terapia-online-por-pais/
│
├── SOBRE MÍ  →  /sobre-mi/
│
└── Transversales: /contacto/  /buscar/  /mapa-del-sitio/  /ayuda-urgente/  /privacidad/  /opiniones/
```

## 2. Glosarios (25 en total)

Cada uno tiene su página y alimenta el popover `.glosa` en los artículos.

| Grupo | URL |
|---|---|
| Clínicos | `/glosario-junguiano/`, `/glosario-clinico/`, `/glosario-fiorini/`, `/glosario-de-la-psicologia-occidental/` |
| Asia | `/glosario-de-psicologia-japonesa/`, `/glosario-de-psicologia-china/`, `/glosario-de-psicologia-coreana/`, `/glosario-de-psicologia-india/`, `/glosario-de-psicologia-budista-tibetana/`, `/glosario-de-psicologias-del-sudeste-asiatico/` |
| Medio Oriente | `/glosario-de-psicologia-islamica-medieval/`, `/glosario-de-psicologia-sufi/`, `/glosario-de-psicologia-persa/`, `/glosario-de-psicologia-judia/` |
| Europa y Antigüedad | `/glosario-de-psicologia-griega-antigua/`, `/glosario-de-psicologia-rusa/`, `/glosario-de-psicologia-del-antiguo-egipto/` |
| América | `/glosario-de-psicologia-latinoamericana/`, `/glosario-de-psicologia-mesoamericana/`, `/glosario-de-psicologia-de-los-pueblos-originarios/`, `/glosario-de-psicologias-del-caribe-y-brasil/` |
| África, Oceanía, Ártico | `/glosario-de-psicologia-africana/`, `/glosario-de-psicologia-aborigen-australiana/`, `/glosario-de-psicologias-del-pacifico/`, `/glosario-de-psicologias-del-artico/` |

## 3. Rutas (30), agrupadas por territorio

URLs `/rutas/<clave>/`. Una ruta puede aparecer en más de un territorio (según `territorios.json`).

| Territorio | Rutas |
|---|---|
| Mundo interior | `emociones`, `ansiedad`, `animo`, `pensamientos`, `autoestima`, `perfeccionismo`, `jung`, `psicoanalisis`, `miedos` |
| Cuerpo | `estres`, `dormir`, `panico`, `dolor`, `consumos` |
| Vínculos | `apego`, `pareja`, `decir`, `familia`, `vinculos-que-danan`, `soledad`, `separacion`, `crianza` |
| Ciclos | `duelo`, `crisis`, `nuevas-etapas`, `trauma`, `cuidar`, `separacion`, `crianza` |
| Arte de vivir | `sabidurias`, `perfeccionismo`, `sentido` |
| Sentido | `sentido`, `jung`, `sabidurias`, `duelo` |
| Sin territorio explícito en el JSON | `ansiedad-social` (revisar: Mundo interior o Vínculos) |

## 4. Artículos (`/recursos/<slug>/`, 602)

Hoy se agrupan por 11 categorías (`/recursos/<categoria>/`), que se conservan como listados secundarios:

| Categoría | URL | Artículos |
|---|---|---|
| Psicología contemporánea | `/recursos/psicologia-contemporanea/` | 238 |
| Historia de la psicología | `/recursos/historia-de-la-psicologia/` | 184 |
| Salud mental | `/recursos/salud-mental/` | 45 |
| Jung y psicología analítica | `/recursos/jung-y-psicologia-analitica/` | 25 |
| Vínculos y relaciones | `/recursos/vinculos-y-relaciones/` | 21 |
| Desarrollo personal | `/recursos/desarrollo-personal/` | 20 |
| Ansiedad y emociones | `/recursos/ansiedad-y-emociones/` | 16 |
| Evaluación psicológica | `/recursos/evaluacion-psicologica/` | 15 |
| Psicología básica | `/recursos/psicologia-basica/` | 14 |
| Meditación y respiración | `/recursos/meditacion-y-respiracion/` | 14 |
| Eneagrama | `/recursos/eneagrama/` | 10 |

Subconjuntos que ya tienen navegación propia:

| Subconjunto | Patrón | Ejemplos reales |
|---|---|---|
| Mapas de psicologías del mundo (22 en `/recursos/`) | `/recursos/mapa-de-la-psicologia-<tradicion>/` | `-africana`, `-japonesa`, `-india`, `-griega-antigua`, `-latinoamericana` |
| Series (27, 221 artículos) | `series.json`, navegación «Serie X · n de N» | africana: `friendship-bench`, `botho-hunhu-y-seriti`, `la-persona-en-la-filosofia-akan`, `sankofa` |
| Autores (105 en el mapa) | `/recursos/<autor>/` | `carl-gustav-jung`, `carl-rogers`, `viktor-frankl`, `john-bowlby` |
| Voces | `/recursos/voces-que-nos-habitan/`, `/autores/`, `/temas/<tema>/` | 112 entradas en el índice de búsqueda |

## 5. Laboratorios, tests y herramientas

| Tipo | Cantidad | Patrón | Ejemplos |
|---|---|---|---|
| Laboratorios | 206 | `/laboratorio-…/` | `/laboratorio-de-sombra-y-arquetipos/`, `/laboratorio-de-ubuntu/`, `/laboratorio-de-asertividad/`, `/laboratorio-de-respiraciones/`, `/laboratorio-de-sentido/` |
| Tests | 8 | `/test-de-…/` | `/test-de-estilos-de-apego/`, `/test-de-fortalezas/`, `/test-de-sentido-y-espiritualidad/`, `/test-de-conciencia-corporal/`, `/test-de-eneagrama/`, `/test-de-tipos-psicologicos/`, `/test-de-mecanismos-de-defensa/`, `/test-de-afrontamiento-del-estres/` |
| Escalas | 8 | `/escala-de-…/` | `/escala-de-ansiedad-gad-7/`, `/escala-de-animo-phq-9/`, `/escala-de-estres-percibido/`, `/escala-de-autocompasion/` |
| Ejercicios | 3 | `/ejercicio-…/` | `/ejercicio-desiderativo/`, `/ejercicio-frases-incompletas/`, `/ejercicio-persona-bajo-la-lluvia/` |
| Índice | 1 | `/indice-de-bienestar-who-5/` | existe |

En el menú propuesto, **Herramientas** no tiene URL propia: es el filtro «Tipo de herramienta» en `/laboratorios/` y en las vistas `/practicar/<necesidad>/`.

## 6. Páginas de terapia y motivos

| Tipo | URLs |
|---|---|
| Servicios | `/terapia-junguiana/`, `/psicoterapia-para-adultos/`, `/psicologo-para-adolescentes/`, `/terapia-para-adultos-mayores/`, `/terapia-online/` |
| Lugar | `/psicologo-alta-gracia/`, `/psicologo-valle-de-paravachasca/`, `/terapia-online-por-pais/` |
| Motivos (14 en `motivos.json`, con página propia) | `/ansiedad-y-ataques-de-panico/`, `/depresion/`, `/estres-y-agotamiento/`, `/duelo-y-perdidas/`, `/autoestima/`, `/crisis-vitales/`, `/dificultades-vinculares/`, `/separaciones-complicadas/`, `/trauma/` |
| Proceso | `/primera-consulta/`, `/preguntas-frecuentes/`, `/opiniones/`, `/contacto/`, `/ayuda-urgente/` |

## 7. Páginas propuestas (resumen)

| URL | Qué es | Fase |
|---|---|---|
| `/atlas/` | Puerta del Atlas con filtros por región, época y concepto | 4 |
| `/atlas/comparador/` | Comparador de filosofías | 7 |
| `/practicar/<necesidad>/` (6) | Laboratorios y herramientas por necesidad | 3 |
| `/explorar/<territorio>/<saber>/` | Cruce territorio × saber, solo si hay ≥ 8 contenidos | 5 |
| `/recursos/?territorio=` | Filtros en el listado (sin URL nueva indexable) | 3 |
| Redirecciones | `/por-donde-empezar/` → `/explorar/#preguntas` (301) cuando `/explorar/` lo absorba | 3 |

## 8. Reglas de URL

1. Las URLs existentes **no se renombran**. Si algo cambia, 301.
2. Los territorios usan su `id` de `territorios.json`, sin tildes y en minúsculas.
3. Los filtros viajan por parámetro (`?territorio=vinculos`) y no se indexan: la página canónica es la lista sin filtro.
4. Una página con un territorio principal y varios secundarios tiene **una sola URL**; los secundarios la enlazan.
