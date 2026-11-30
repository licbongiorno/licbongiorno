# Atlas del Cerebro y la Mente — arquitectura (v1)

URL: `/atlas/cerebro-y-mente/` · 58 fichas en `/atlas/cerebro-y-mente/<id>/` · 15 fenómenos en `/atlas/cerebro-y-mente/fenomenos/<id>/`.

## Decisión tecnológica
- El sitio es un generador estático en Python (`build.py`) con JS sin frameworks. Sumar React/R3F o Three.js (~600 KB) para una primera versión no se justifica.
- **v1: vistas vectoriales SVG interactivas**, generadas por `herramientas/vistas_cerebro.py` → `contenido/cerebro/vistas.json`. Son seis vistas: lateral izquierda, lateral derecha, medial (sagital), superior, coronal y axial. Las regiones son enlaces enfocables, con zoom y desplazamiento.
- Los dibujos son **esquemas didácticos, no a escala**. Respetan la topografía relativa y lo dicen en pantalla. Las estructuras que no están en el plano (hipocampo y amígdala en la vista medial) se muestran punteadas, como proyección.
- **v2 (3D):** cargar Three.js de forma diferida solo al pedir "Ver en 3D", con un modelo segmentado de licencia compatible. Candidato: BodyParts3D (DBCLS, CC BY-SA). Las regiones se mapean a los mismos `id`, así que los datos no cambian.
- Pendientes de las vistas: frontal, posterior e inferior. La inferior es la que más importa, porque muestra la orbitofrontal, el fusiforme, los cuerpos mamilares y los pares craneales.

## Modelo de datos (`contenido/cerebro/`)
| Archivo | Contenido |
|---|---|
| `vistas.json` | Geometría: contorno, surcos, ventrículos y regiones (`id`, path, etiqueta, recorte, proyección) |
| `estructuras-corteza.json`, `estructuras-subcortical.json` | 58 fichas: ubicación, funciones, conexiones, procesos, psicología, ejemplo, curiosidad, mitos, evidencia graduada, conceptos, artículos, autores y refs |
| `fenomenos.json` | 15 fenómenos y 7 capas (grupos → estructuras, con color) |
| `neuroquimica.json` | 11 neurotransmisores, 6 redes, 6 etapas del desarrollo, 15 autores y 20 términos de glosario |
| `referencias.json` | Bibliografía con id estable (manuales, revisiones y artículos revisados por pares) |

- Ids estables. Las relaciones inversas se calculan en el build: estructura ↔ fenómenos, redes y neurotransmisores, y artículo ↔ estructuras. Cada artículo citado por el atlas muestra "En el cerebro: …" en su caja "Dónde se ubica este tema".
- Niveles de evidencia: `establecido`, `respaldado`, `hipotesis` y `debatido`. Se muestran como sello en cada ficha.

## Experiencia
1. Portada.
2. Explorador: pestañas de vista, capas con leyenda (al elegir un grupo se iluminan sus regiones y se cambia a la vista más útil), panel contextual e índice completo por sistemas (la alternativa accesible al dibujo).
3. "¿Qué querés comprender?": ilumina la red y muestra la explicación.
4. Redes.
5. Neurotransmisores (qué se sabe, qué no y mitos).
6. Desarrollo.
7. Artículos y autores.
8. Glosario.
9. Bibliografía.

## Pendiente de revisión humana
- Contenido redactado con asistencia de IA a partir de la bibliografía citada. Conviene una revisión por un profesional antes de difundirlo como material de referencia.
