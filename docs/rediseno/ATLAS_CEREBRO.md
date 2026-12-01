# Atlas del Cerebro y la Mente — arquitectura (v1)

URL: `/atlas/cerebro-y-mente/` · 58 fichas en `/atlas/cerebro-y-mente/<id>/` · 15 fenómenos en `/atlas/cerebro-y-mente/fenomenos/<id>/`.

## Decisión tecnológica
- El sitio es un generador estático en Python (`build.py`) con JS sin frameworks. Sumar React/R3F o Three.js (~600 KB) para una primera versión no se justifica.
- **v1: vistas vectoriales SVG interactivas**, generadas por `herramientas/vistas_cerebro.py` → `contenido/cerebro/vistas.json`. Son seis vistas: lateral izquierda, lateral derecha, medial (sagital), superior, coronal y axial. Las regiones son enlaces enfocables, con zoom y desplazamiento.
- Los dibujos son **esquemas didácticos, no a escala**. Respetan la topografía relativa y lo dicen en pantalla. Las estructuras que no están en el plano (hipocampo y amígdala en la vista medial) se muestran punteadas, como proyección.
- **v2 (3D, hecho):** `herramientas/modelo_cerebro_3d.py` toma los OBJ de BodyParts3D 4.0 y agrupa 37 piezas con los ids del Atlas. Simplifica las mallas, las orienta en ejes anatómicos (+x izquierda, +y arriba, +z adelante) y genera `assets/modelos/cerebro.glb` (2,1 MB, 113 mil triángulos) y `contenido/cerebro/modelo3d.json`, que guarda el mapa id → nodos y marca las correspondencias aproximadas. El visor `assets/js/cerebro-3d.js` usa three.js r160 copiado en `assets/vendor/three/` porque la CSP solo admite scripts propios. Se descarga recién al tocar «Ver en 3D». Tiene siete vistas rápidas, entre ellas la inferior, la frontal y la posterior, y la medial se arma con un plano de corte. También deja ocultar la corteza y girar el modelo, y comparte la selección, las capas, los fenómenos y los recorridos con el 2D por medio del evento `cz:estado`. Lo que sigue es la idea original de esta fase:
- **Idea original:** cargar Three.js de forma diferida solo al pedir "Ver en 3D", con un modelo segmentado de licencia compatible. Candidato: BodyParts3D (DBCLS, CC BY-SA). Las regiones se mapean a los mismos `id`, así que los datos no cambian.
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

## Recorridos, búsqueda y repaso
- `contenido/cerebro/recorridos.json` tiene cinco recorridos guiados: recuerdo, miedo, movimiento, hábito y palabra. Cada paso trae una vista, las regiones a resaltar y un texto. Se avanza con los botones o con las flechas, y Esc cierra.
- Buscador con lista de las 58 estructuras.
- «Repasá» hace 8 preguntas «¿dónde está…?» sobre las regiones de la vista actual, con las etiquetas ocultas.
- Zoom con Ctrl + rueda, doble clic o pellizco. Botón de pantalla completa.
- En el celular, las capas se eligen en un selector, el panel se abre como hoja inferior y las etiquetas arrancan apagadas.

## Pendiente de revisión humana
- Contenido redactado con asistencia de IA a partir de la bibliografía citada. Conviene una revisión por un profesional antes de difundirlo como material de referencia.
