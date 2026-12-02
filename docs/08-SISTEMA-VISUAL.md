# Sistema visual: ilustraciones propias por artículo

El sistema vive en `ilustraciones.py`. `build.py` lo usa para las portadas y las miniaturas, y `herramientas/generar_og_articulos.js` para las imágenes que se comparten en redes.

## Por qué existe (auditoría, diciembre de 2026)

- **Los artículos no tenían imagen propia.** Ninguno de los 702 la tenía. La portada llevaba el mismo ensō decorativo en todos, y las tarjetas de listados eran solo texto.
- **Las imágenes para redes eran todas iguales.** Había 480 JPG con la misma plantilla y la misma foto, sin relación con el tema del artículo. Los otros 222 artículos usaban la imagen de inicio.
- **No había ninguna diferencia visual entre disciplinas.**

## Principios

1. **El concepto antes que el adorno.** Cada imagen parte del concepto central del artículo, su *motivo*: apego, sinapsis, microbiota, duelo… Tiene una sola forma protagonista, un acento terracota y mucho aire.
2. **Identidad común y personalidad por disciplina.** La base es salvia #A3B18A, beige #F6F1EB, gris #AFAFAF y terracota #F4A261. Cada disciplina suma su paleta y una textura de fondo propia.
3. **Ningún artículo repite imagen.** Una semilla derivada del slug varía la composición, las cantidades, el velo de fondo y los acentos. `python3 ilustraciones.py stats` verifica que los 702 SVG sean distintos.
4. **Rigor.** Cada imagen declara su tipo con una leyenda visible:
   - **Ilustración conceptual:** una metáfora visual. No representa anatomía ni datos.
   - **Esquema simplificado:** neurona (soma, dendritas, axón con mielina), sinapsis, doble hélice dextrógira con surcos mayor y menor, genograma en notación estándar, curva normal teórica con desvíos, cladograma ilustrativo. No están a escala.
   - **Figura perceptiva:** el triángulo de Kanizsa.
   - **Figura simbólica:** el eneagrama, con su geometría tradicional exacta (triángulo 3-6-9 y figura 1-4-2-8-5-7). Se aclara que es un símbolo y no un modelo científico. Cada eneatipo resalta su número y sus dos líneas.
5. **Lo que se evita:**
   - cerebros flotantes;
   - personas meditando como sinónimo de psicología;
   - fotos de stock e iconografía médica genérica;
   - estética infantil o de IA;
   - datos inventados: las barras de la curva normal tienen la altura exacta de la densidad teórica.

## Disciplinas

| id | personalidad visual |
|---|---|
| psicologia | formas orgánicas en capas, curvas de nivel |
| neuro | punteado regular, redes |
| biologia | estipulado celular, verde oliva |
| filosofia | trama de líneas finas, piedra |
| sociales | grafo tenue, malva |
| antropologia | guardas de motivos repetidos, ocre |
| arquitectura | líneas de fuga, perspectiva, luz |
| alimentacion | estipulado cálido |
| arte | manchas y pinceladas |
| espiritualidad | fondo nocturno con estrellas |
| historia | lámina de archivo: doble filete y papel sepia |
| evaluacion | papel milimetrado |
| salud, comunicacion | ondas suaves |
| tecnologia | píxeles dispersos |
| naturaleza | curvas de nivel verdes |

La disciplina se asigna en este orden:

1. frontmatter `disciplina:`;
2. el área en `contenido/disciplinas.json`, si el artículo es un campo;
3. la categoría (Historia, Meditación, Evaluación, Eneagrama);
4. un puntaje de palabras clave;
5. `psicologia`, si ninguna de las anteriores alcanza.

## Motivos

Hay unos 48 motivos en `MOTIVOS`, cada uno con sus disparadores, su tipo, su descripción para el texto alternativo y si va en fondo oscuro. Se eligen por palabras clave del título (peso 3), las palabras clave (2) y el resumen (1).

Hay dos formas de corregir un motivo mal elegido:

- `AJUSTES` en `ilustraciones.py`, con el prefijo del slug y el motivo. Por ejemplo, «Terapia Gestalt» no es percepción.
- `motivo:` en el frontmatter del artículo.

El texto alternativo se puede reemplazar con `ilustracion_alt:`.

## Formatos según la función

| formato | tamaño | uso |
|---|---|---|
| `portada` | 1600×800 (2:1; en móvil se recorta a 3:2) | SVG inline en la cabecera del artículo, con leyenda de tipo. No hace pedidos extra ni provoca saltos de diseño. |
| `mini` | 600×400 (3:2) | `/assets/img/ilus/<slug>.svg` en tarjetas de listados, relacionados y el mapa de disciplinas. Con `loading="lazy"`, dimensiones fijas y `alt` vacío, porque el título de la tarjeta ya nombra el artículo. |
| `og` | panel de 600×630 | Imagen para redes de 1200×630: ilustración, disciplina, título y firma en texto. |
| `cuadro` | 800×800 | Ilustración interna. Se escribe `{{ilustracion:motivo}}` o `{{ilustracion:motivo\|disciplina}}` en un párrafo propio del markdown. |

En modo oscuro, las ilustraciones claras bajan levemente el brillo (`oscuro.plantilla.css`).

## Tareas habituales

- **Artículo nuevo:** `python3 build.py` crea su portada y su miniatura. Para la imagen de redes, `node herramientas/generar_og_articulos.js`, que solo genera las que faltan.
- **Cambio en el sistema** (paletas o motivos): `node herramientas/generar_og_articulos.js --todo`, unos 30 segundos.
- **Revisar el reparto y la unicidad:** `python3 ilustraciones.py stats`.
