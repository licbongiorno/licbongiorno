---
titulo: Neurociencia computacional: modelos matemáticos del cerebro
titulo_seo: Neurociencia computacional: qué es y qué explica
descripcion: Qué es la neurociencia computacional: McCulloch y Pitts, Hodgkin y Huxley, los tres niveles de Marr, la dopamina como error de predicción y el procesamiento predictivo.
resumen: La neurociencia computacional usa modelos matemáticos para explicar cómo el cerebro procesa información. Repasa sus hitos, la dopamina como error de predicción y el procesamiento predictivo, con matices.
categoria: Psicología contemporánea
palabras_clave: neurociencia computacional, McCulloch y Pitts, Hodgkin y Huxley, David Marr, aprendizaje por refuerzo, dopamina, error de predicción, procesamiento predictivo
fecha: 2026-12-02
fecha_visible: diciembre de 2026
orden: 621
estado: publicado
respuesta: La neurociencia computacional construye modelos matemáticos y simulaciones para explicar cómo las neuronas y los circuitos procesan información. Sus hitos incluyen el modelo de Hodgkin y Huxley (1952) y los tres niveles de análisis de David Marr. Algunas ideas, como la dopamina como señal de error de predicción, tienen buen respaldo con matices; otras, como el procesamiento predictivo, siguen siendo hipótesis en debate.
menciona:
revision: 2026-12-02
---
¿Qué significa «explicar» el cerebro? Se puede describir qué área se enciende cuando alguien ve una cara. Se puede contar qué moléculas intervienen. Pero la neurociencia computacional agrega otra pregunta: qué problema resuelve ese circuito y con qué procedimiento. Es la diferencia entre mirar las piezas de un reloj y entender cómo da la hora.

## Qué estudia (y qué no es)

La neurociencia computacional usa matemática, física e informática para construir modelos de cómo las neuronas, los circuitos y los sistemas procesan información, y los contrasta con datos. Un modelo es una versión simplificada y explícita de una idea, que se puede simular y poner a prueba.

No es lo mismo que la inteligencia artificial, aunque se influyen: la IA busca que una máquina resuelva tareas, y la neurociencia computacional busca entender un cerebro real. Tampoco prueba que «el cerebro es una computadora»: la analogía es una herramienta de trabajo, no una conclusión.

## De dónde viene

- **1943:** Warren McCulloch y Walter Pitts publicaron un modelo de neurona como unidad lógica que suma entradas y «dispara» si superan un umbral. Era muy simplificado, pero mostró que redes de unidades así podían, en principio, calcular funciones lógicas.
- **1949:** Donald Hebb propuso que las conexiones entre neuronas se refuerzan cuando se activan juntas, idea que se resume en «lo que se activa junto, se conecta junto». Ver [Donald Hebb](/recursos/donald-hebb/).
- **1952:** Alan Hodgkin y Andrew Huxley publicaron las ecuaciones que describen cómo se genera el potencial de acción en el axón gigante del calamar, a partir de mediciones de corrientes iónicas. Recibieron el Nobel en 1963, junto con John Eccles. Siguen siendo la base de muchos modelos biofísicos de neuronas.
- **1958:** Frank Rosenblatt presentó el perceptrón, un modelo de red que aprende. **1982:** John Hopfield propuso redes con memoria asociativa.
- **1982:** David Marr, en su libro póstumo *Vision*, planteó que para entender un sistema de procesamiento de información hay que mirar tres niveles.

## Los tres niveles de Marr

1. **Computacional:** ¿qué problema resuelve el sistema y por qué? (Por ejemplo, estimar la profundidad a partir de dos imágenes.)
2. **Algorítmico o representacional:** ¿con qué representaciones y qué procedimiento?
3. **Implementación:** ¿cómo se realiza físicamente, con qué neuronas y circuitos?

La propuesta sirve para ordenar discusiones. Una explicación a un nivel no reemplaza a las otras: saber qué neuronas se activan no dice qué problema se está resolviendo, y viceversa. Hoy se discute si los tres niveles se pueden separar tan limpiamente, pero siguen siendo una referencia habitual.

## Aprendizaje por refuerzo y dopamina

Uno de los puentes más fructíferos entre computación y neurociencia ocurrió con el aprendizaje por refuerzo. Desde Rescorla y Wagner (1972) se sabía que aprendemos cuando lo que ocurre difiere de lo esperado. Richard Sutton y Andrew Barto formalizaron algoritmos de «diferencia temporal» en los que un sistema ajusta sus predicciones según un **error de predicción**: la diferencia entre lo que obtuvo y lo que esperaba.

En los años noventa, Wolfram Schultz registró neuronas dopaminérgicas del cerebro medio en monos. Observó que respondían a una recompensa inesperada, dejaban de hacerlo cuando era totalmente predecible y disminuían su actividad si la recompensa esperada no llegaba. En 1997, Schultz, Peter Dayan y Read Montague mostraron que ese patrón se parecía mucho al error de predicción de los algoritmos de diferencia temporal.

Es un resultado sólido y muy influyente, pero con matices importantes:

- Es una descripción de *una* función de la dopamina, no «la» función. La dopamina también interviene en el movimiento (el déficit en la enfermedad de Parkinson), la motivación, la atención y la novedad.
- Las neuronas dopaminérgicas no son un grupo uniforme: hallazgos posteriores muestran poblaciones con respuestas distintas.
- Hablar de «la molécula del placer» es un neuromito. Ver [la dopamina no es el placer](/recursos/neuromito-la-dopamina-es-el-placer/).

## Procesamiento predictivo: una hipótesis

Una familia de ideas propone que el cerebro es, básicamente, una máquina que predice: genera expectativas sobre lo que va a percibir y se ajusta con los errores. Un modelo temprano de Rajesh Rao y Dana Ballard (1999) lo aplicó a la corteza visual. Karl Friston lo generalizó con el «principio de energía libre», y filósofos como Andy Clark lo difundieron (Clark, 2013, en *Behavioral and Brain Sciences*). Ver [Karl Friston](/recursos/karl-friston/) y [Anil Seth](/recursos/anil-seth/).

Es una hipótesis atractiva con alcance muy amplio: percepción, atención, emoción, incluso trastornos como la psicosis o el autismo se han interpretado con ella. Pero esa amplitud es también su problema. Quienes la critican señalan que puede ser difícil de refutar (casi cualquier resultado se puede reformular en términos de predicción) y que las pruebas directas de que el cerebro implemente esos cálculos son todavía limitadas. Conviene tomarla como marco de investigación, no como hecho establecido.

## Qué se discute hoy

- **Cuánto detalle modelar:** simulaciones de gran escala, como las promovidas por proyectos europeos y estadounidenses, generaron debate sobre si simular mucho equivale a entender mucho.
- **Redes artificiales y cerebro:** algunas redes profundas se parecen a la corteza visual en ciertos aspectos, pero aprenden de maneras muy distintas. La semejanza parcial no prueba un mecanismo común.
- **Salud mental computacional:** hay interés en usar modelos para entender depresión, adicciones o psicosis. Es un campo prometedor y todavía mayormente de investigación, sin aplicaciones clínicas de rutina establecidas.

## En la vida cotidiana

La idea del error de predicción ayuda a entender por qué la sorpresa enseña (lo que ya esperabas no te cambia) y por qué una recompensa que se vuelve predecible pierde fuerza. No convierte a nadie en una máquina de recompensas: las personas tenemos historia, valores y contexto. Tampoco alcanza para decidir tratamientos individuales.

## Cuándo consultar

Este es un campo de investigación básica, no una práctica clínica. Si lo que te trajo hasta acá es una dificultad de atención, de ánimo o de memoria, la puerta es una consulta con un profesional de la salud mental o un médico; [neuropsicología](/recursos/neuropsicologia/) puede ser una orientación.

## Preguntas frecuentes

### ¿El cerebro funciona como una computadora?
Procesa información, pero no del modo en que una computadora digital convencional. La analogía es útil para construir modelos, no es una descripción literal.

### ¿La dopamina es la molécula del placer?
No. Participa en el aprendizaje por recompensa, la motivación y el movimiento. Una de sus funciones mejor estudiadas es señalar errores de predicción, pero no se reduce a eso.

## Para seguir leyendo

- Marr, D. (1982). *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*. W. H. Freeman.
- Hodgkin, A. L. y Huxley, A. F. (1952). «A quantitative description of membrane current and its application to conduction and excitation in nerve». *Journal of Physiology*, 117(4), 500-544.
- Schultz, W., Dayan, P. y Montague, P. R. (1997). «A neural substrate of prediction and reward». *Science*, 275(5306), 1593-1599.
- Dayan, P. y Abbott, L. F. (2001). *Theoretical Neuroscience*. MIT Press.
- Sutton, R. S. y Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2.ª ed.). MIT Press.
