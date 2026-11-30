# Design system

Fuente de verdad: `assets/css/estilos.css` (1551 líneas, sección «Tokens»), `interactivo.css`, `figuras.css` y `oscuro.plantilla.css`. Este documento **describe lo que existe** y define lo nuevo como extensión: el rediseño no reemplaza el sistema «Lo que te habita» («editorial · orgánico · cálido»).

Hallazgo de deuda: el CSS usa tokens en la gran mayoría de las reglas (1031 `var(--` en `estilos.css`, 1440 en `interactivo.css`), pero quedan **119 y 80 colores hexadecimales literales**, entre ellos `#F4A261` y `#A3B18A` fijos en `interactivo.css` (`.rp-petalo`). Todo componente nuevo se escribe solo con tokens.

## 1. Color

### Tokens existentes (`:root`)

| Token | Valor | Uso | Contraste sobre `--beige` |
|---|---|---|---|
| `--beige` | `#F6F1EB` | Fondo (`--fondo`) | — |
| `--papel` | `#FBF8F3` | Tarjetas, secciones alternas | — |
| `--arena` / `--arena-2` | `#ECE3D6` / `#E2D6C5` | Hover, bandas | — |
| `--tinta` | `#26241F` | Texto principal | 13,81:1 |
| `--tinta-suave` | `#4D493F` | Texto secundario (`--texto-2`) | 7,99:1 |
| `--piedra-oscura` | `#6B6862` | Texto terciario | 4,95:1 |
| `--piedra` | `#AFAFAF` | Solo decoración | 1,95:1 (no usar como texto) |
| `--salvia` | `#A3B18A` | Acento, fondos suaves | 2,03:1 (no como texto) |
| `--salvia-profunda` | `#4A5A3C` | **Acción**, enlaces secundarios, `.antetitulo` | 6,63:1 |
| `--salvia-suave` / `--salvia-bruma` | `#DDE3D2` / `#EEF1E8` | Bandas, `.destacado` | — |
| `--bosque` | `#2E3927` | Fondo oscuro (`.seccion--bosque`), hover de acción | 10,8:1 (texto beige encima) |
| `--terracota` | `#F4A261` | Acentos gráficos | **1,84:1: no como texto sobre beige** |
| `--terracota-profunda` | `#9A4E1C` | **Enlaces y texto de acento**, `--foco` | 5,37:1 |
| `--terracota-suave` | `#F9D9BD` | Selección | — |

Roles: `--fondo`, `--texto`, `--texto-2`, `--linea` (`rgba(38,36,31,.14)`), `--accion`, `--accion-hover`, `--foco`.

**Regla de contraste.** Texto normal ≥ 4,5:1 y componentes gráficos ≥ 3:1 (WCAG 2.2 AA). El sitio ya resuelve el problema de los colores de la paleta del dueño con una pareja *base/profunda*: la base (`#F4A261`, `#A3B18A`) se usa para rellenos, y la profunda para texto y bordes. Esa pareja se vuelve **regla de sistema**.

### Colores sugeridos por el dueño: cómo se integran

| Color del dueño | Estado | Decisión |
|---|---|---|
| Salvia `#A3B18A` | Existe (`--salvia`) | Se mantiene |
| Beige `#F6F1EB` | Existe (`--beige`) | Se mantiene |
| Gris `#AFAFAF` | Existe (`--piedra`) | Solo decorativo; texto con `--piedra-oscura` |
| Terracota `#F4A261` | Existe (`--terracota`) | Acento; texto con `--terracota-profunda` |
| Arena | Existe (`--arena`) | Se mantiene |
| Verde profundo | Existe (`--bosque`, `--salvia-profunda`) | Se mantiene |
| **Lavanda** | Nuevo | `--lavanda #B9B1D1` / `--lavanda-profunda #5B5280` |
| **Ocre** | Nuevo | `--ocre #D4A94F` / `--ocre-profundo #765510` |
| **Azul grisáceo** | Nuevo | `--azul #8DA2B0` / `--azul-profundo #3D5666` |

Contrastes medidos de las parejas nuevas: texto profundo sobre beige 6,31 / 6,08 / 6,87:1 (AA); tinta sobre la base 7,58 / 7,08 / 5,85:1 (AA, para etiquetas dentro de un relleno). **Las bases no alcanzan 3:1 contra el beige** (1,82–2,36): por eso el relleno de un pétalo siempre lleva borde en el color profundo.

### Asignación a dimensiones y territorios

| Elemento | Base | Profunda (texto/borde) |
|---|---|---|
| Círculo **Cuerpo** | terracota | `--terracota-profunda` |
| Círculo **Psique** | lavanda | `--lavanda-profunda` |
| Círculo **Sentido** | azul grisáceo | `--azul-profundo` |
| Mundo interior | lavanda | lavanda-profunda |
| El cuerpo que habitamos | terracota | terracota-profunda |
| Vínculos (toca las tres) | salvia | salvia-profunda |
| Ciclos y crisis | ocre | ocre-profundo |
| Arte de vivir | bosque a baja opacidad | `--bosque` |
| Sentido y espiritualidad | azul grisáceo | azul-profundo |
| Centro «Lo que te habita» | arena | tinta |

Modo oscuro (`oscuro.plantilla.css`): fondo `#1B1A17`; las profundas se reemplazan por variantes claras (lavanda `#C9C2E0`, ocre `#E0BC6E`, azul `#A6BBC8`; 8,75–10,17:1 sobre el fondo oscuro), igual que `--terracota-profunda` pasa a `#F0A46B` y `--salvia-profunda` a `#B3C29A`.

## 2. Tipografía

Autoalojada (`assets/fonts/`, `font-display: swap`). **Ya coincide con la referencia del dueño.**

| Rol | Familia | Archivos | Pesos | Uso |
|---|---|---|---|---|
| `--f-display` | Playfair Display | normal e italic | 400 | Títulos (`h1`–`h3`), énfasis `em` en verde |
| `--f-serif` | Lora | normal e italic | 400–600 (variable) | Cuerpo de texto |
| `--f-sans` | Montserrat | normal | 400–600 (variable) | Interfaz, `.antetitulo`, botones, etiquetas |

Escala: `--t-xs .8125rem`, `--t-sm .9375rem`, `--t-base clamp(1.0625rem…1.1875rem)`, `--t-lg`, `--t-h3`, `--t-h2 clamp(2rem…3.25rem)`, `--t-h1 clamp(2.6rem…5.4rem)`. Interlineado de cuerpo 1,7; títulos 1,12. Medida de lectura `--max-texto: 40rem`.

Recomendaciones sin romper nada: (1) Montserrat no tiene itálica cargada: no usar `font-style: italic` en interfaz; (2) Playfair solo 400: no usar `font-weight: 700` en títulos (el navegador lo sintetiza); (3) las etiquetas en mayúscula (`.antetitulo`, `.articulo-tarjeta__cat`) mantienen `letter-spacing: .14–.16em`; el sello de tipo de saber las imita.

## 3. Espaciado, forma y movimiento

| Token | Valor |
|---|---|
| `--gutter` | `clamp(1rem, 4vw, 3rem)` |
| `--max` / `--max-texto` | 1200px / 40rem |
| `--sec` | `clamp(4.5rem, 3rem + 7vw, 9rem)` (padding de `.seccion`) |
| `--r-s` / `--r-m` / `--r-l` | 10px / 18px / 32px (botones y chips: 999px) |
| `--sombra` / `--sombra-alta` | sombras suaves en dos niveles |
| `--ease` / `--ease-out` / `--dur` | `cubic-bezier(.22,.61,.36,1)` / `(.16,1,.3,1)` / .5s |

Breakpoints en uso: 480, 520, 560, 640, 760, 860, 900, 1080 px (el de la cabecera). Los componentes nuevos usan **640, 900 y 1080**. `scroll-padding-top: 96px` evita que la cabecera pegajosa tape el foco (WCAG 2.4.11).

## 4. Componentes existentes (clases reales)

| Familia | Clases | Notas |
|---|---|---|
| Estructura | `.contenedor`, `.contenedor--texto`, `.seccion`, `--papel`, `--salvia`, `--bosque`, `--ajustada`, `.dividido` | Alternan fondos |
| Cabecera y menú | `.cabecera`, `.nav`, `.nav__item--sub`, `.nav__desplegar`, `.nav__sub`, `.menu-boton`, `.menu-movil`, `.menu-movil__grupo` (`<details>`), `.buscar-boton`, `.tema-boton` | Desplegables con `aria-expanded` |
| Acciones | `.boton`, `--secundario`, `--claro`, `--chico`, `--whatsapp`; `.enlace-flecha` | `min-height` 52px (44px en chico) |
| Tarjetas | `.motivo`, `.articulo-tarjeta` (+ `__cat`), `.rasgo`, `.hub-motivo`, `.lab-catalogo__item`, `.vo-tarjeta`, `.opinion` | Borde `--linea`, radio `--r-m`, hover `translateY(-3px)` |
| Filtros | `.lab-filtros`, `.lab-filtro` (`aria-pressed`), `.buscador-filtro`, `.buscador-filtros` | Pastilla de 44px |
| Orientación | `.migas`, `.antetitulo`, `.indice-articulo`, `.progreso-lectura`, `.serie-nav`, `.mapa-caja`, `.recorrido`, `.ruta-progreso` | `.mapa-caja` = «Ubicalo en la historia» |
| Contenido | `.prosa`, `.destacado`, `.respuesta-breve`, `.disparador`, `.faq`, `.fuentes`, `.glosa` (popover), `.enlace-glosario`, `.autor-caja`, `.cita-jung` | |
| Confianza y cierre | `.cta`, `.franja-confianza`, `.urgencia`, `.emergencia`, `.consentimiento` | |
| Interactivos | `.rp-*` (laboratorios), `.test-*`, `.vo-*` (voces), `.lt-*` (línea de tiempo), `.viz-*` | Prefijos por módulo |
| Decoración | `.mandala-anillo`, `.mandala-centro`, `.orbitas`, `.onda`, `.umbral` | Los `.mandala-*` actuales son **decorativos** (SVG de fondo); el mandala interactivo usa nombres distintos para no pisarlos |

## 5. Componentes nuevos

### 5.1 Mandala (`/explorar/`, portada fase 5)

- SVG con tres círculos que se solapan (Cuerpo, Psique, Sentido) y seis pétalos, uno por territorio; centro «Lo que te habita».
- Clases: `.mandala`, `.mandala__circulo` (`--cuerpo`, `--psique`, `--sentido`), `.mandala__petalo` (`--<territorio>`), `.mandala__centro`, `.mandala__lista` (alternativa en HTML).
- **Cada pétalo es un `<a href="/explorar/<id>/">` real** dentro del SVG, con `aria-label` («Vínculos: pareja, familia, apego…»), `<title>` y `tabindex` natural.
- Foco por teclado: anillo `--foco` de 2px más un trazo de 3px en el pétalo; orden de tabulación horario desde Mundo interior.
- Estados: reposo (relleno al 28 %, borde profundo 1,5px) · hover/foco (relleno 55 %, el nombre sube a `--tinta`) · actual (`aria-current`) · deshabilitado: no hay.
- `prefers-reduced-motion: reduce`: sin entrada animada ni pulso; el cambio de estado es instantáneo.
- Móvil (< 640px): el SVG se oculta y se muestra `.mandala__lista` como **tarjetas verticales** (una por territorio, objetivos ≥ 56px). En escritorio la lista queda visible debajo del SVG, como equivalente accesible.
- Sin JavaScript funciona completo (los enlaces son estáticos).

### 5.2 Tarjeta de territorio (`.territorio-tarjeta`)

| Parte | Clase | Contenido |
|---|---|---|
| Contenedor | `.territorio-tarjeta` + `--<id>` | Base de `.motivo`; filete superior de 4px en el color del territorio |
| Dimensiones | `.territorio-tarjeta__dims` | Hasta 3 puntos de color (Cuerpo, Psique, Sentido) con `aria-label` en texto |
| Título | `h3` | `--f-display` |
| Bajada | `p` | `bajada` de `territorios.json` |
| Cuentas | `.territorio-tarjeta__cuentas` | «147 artículos · 5 rutas · 18 laboratorios» |
| Enlace | `a::after` cubre la tarjeta (patrón de `.articulo-tarjeta`) | |

### 5.3 Sello de tipo de saber (`.sello-saber`, fase 2)

Píldora de `--f-sans`, `.72rem`, mayúsculas, `letter-spacing: .14em`, `border: 1px solid` profundo, fondo `--papel`. Una por contenido, junto a `.antetitulo`.

| Variante | Texto | Color de borde y texto | Ícono (decorativo) |
|---|---|---|---|
| `--evidencia` | Evidencia científica | `--azul-profundo` | gráfico |
| `--teoria` | Teoría y escuela clínica | `--lavanda-profunda` | libro |
| `--filosofia` | Filosofía | `--ocre-profundo` | columna |
| `--tradicion` | Tradición cultural o espiritual | `--terracota-profunda` | hoja |
| `--contemplativa` | Práctica contemplativa | `--salvia-profunda` | círculo |

El significado **nunca depende solo del color**: siempre lleva texto. El sello es un `<a>` hacia una página corta «Qué significa este sello» (propuesta fase 2). No es un ranking: las cinco variantes tienen el mismo peso visual.

### 5.4 Otros

`.chip-territorio` (chip pequeño en la ficha del artículo, con el color del territorio); `.faceta` y `.faceta--activa` (reutiliza `.lab-filtro`, `aria-pressed`); `.necesidad-tarjeta` (calmarme, entenderme, vincularme, decidir, crear, reflexionar).

## 6. Estados y accesibilidad

| Estado | Regla |
|---|---|
| Hover | Cambio de fondo o elevación ≤ 3px; nunca única señal |
| Foco | `:focus-visible { outline: 2px solid var(--foco); outline-offset: 3px }` (ya global); en SVG, trazo equivalente |
| Activo / `aria-current` | Subrayado o fondo `--salvia-bruma` + texto |
| Seleccionado / `aria-pressed` | Fondo `--salvia-profunda`, texto beige (ya en `.lab-filtro`) |
| Deshabilitado | Opacidad .55 más texto explicativo, nunca solo atenuar |
| Movimiento | Todo bajo `@media (prefers-reduced-motion: no-preference)`; con *reduce*, cambios instantáneos |

Criterios WCAG 2.2 AA a verificar en cada pieza nueva: 1.4.3 contraste de texto, 1.4.11 contraste de componentes (≥ 3:1: bordes de pétalos), 1.4.10 reflow a 320px sin scroll horizontal, 2.1.1 teclado, 2.4.7 y 2.4.11 foco visible y no tapado, 2.5.8 objetivo mínimo 24px (el sistema usa 44px), 1.3.1 estructura (lista equivalente), 1.1.1 alternativa textual del SVG, 4.1.2 nombre y rol (`aria-label`, `aria-current`).

## 7. Cómo se valida

1. `python3 validar.py`: enlaces internos, `alt`, H1 único. Agregar chequeo de que `/explorar/` contiene los seis enlaces de territorio.
2. Contraste: script de tokens (las parejas de la sección 1) en CI.
3. Revisión manual: tabulación completa, 200 % de zoom, modo oscuro, `prefers-reduced-motion`, lector de pantalla.
