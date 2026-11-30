# Filosofía y concepto

## 1. Punto de partida

El sitio se llama *Lo que te habita*. La frase ya contiene el concepto: hay algo (emociones, historia, cuerpo, otras voces, preguntas) que vive en una persona y que se puede explorar sin que nadie te lo imponga. El rediseño no inventa una identidad; ordena la que ya está en `manifiesto`, en «El mapa de lo que me habita» y en el enfoque integrativo del consultorio (Jung, psicoanálisis y otras corrientes).

El orden actual responde a cómo se fue construyendo el sitio (por tandas de contenido). El orden nuevo responde a cómo piensa una persona que llega: *me pasa algo → ¿de qué se trata? → ¿qué dicen distintas miradas? → ¿qué puedo probar hoy?*

## 2. Tres dimensiones: Cuerpo, Psique, Sentido

Son el **modelo conceptual**, no un menú. Aparecen como los tres círculos del mandala y como etiqueta suave en los territorios.

| Dimensión | Qué abarca | Se nota en el sitio |
|---|---|---|
| **Cuerpo** | Sensaciones, biología, movimiento, sueño, salud, la tierra que pisamos | Laboratorios de respiración, descanso, cuerpo vivido; test de conciencia corporal |
| **Psique** | Emociones, pensamientos, memoria, inconsciente, sueños, símbolos | Jung, psicoanálisis, DBT, ACT, escalas |
| **Sentido** | Valores, propósito, preguntas existenciales, búsquedas espirituales o laicas | Logoterapia, ikigai, test de sentido y espiritualidad, tradiciones contemplativas |

**Por qué «Sentido» y no «Espíritu».** «Espíritu» presupone una concepción religiosa y deja afuera a quien busca sentido desde lo laico (Frankl, Yalom, los estoicos, el existencialismo). «Sentido» incluye a esa persona y también a quien lo busca en una tradición espiritual, sin decidir por ella. Es además coherente con el trabajo clínico: la pregunta por el sentido aparece en terapia sea cual sea la creencia.

**Lo vincular no es una cuarta dimensión.** Es el tejido que atraviesa las tres: el cuerpo se regula con otros (co-regulación), la psique se forma en vínculos (apego), el sentido se construye en comunidad (Ubuntu: «soy porque somos»). Por eso, en el mandala, el territorio *Vínculos* no ocupa un círculo propio: es un pétalo que toca los tres. En `contenido/territorios.json` figura con `dims: ["psique","cuerpo","sentido"]`.

## 3. Seis territorios

Un territorio responde **de qué experiencia humana trata** algo. No describe la mirada que se usa para pensarla.

| # | Territorio | Cubre | Dimensiones | Preguntas de entrada |
|---|---|---|---|---|
| 1 | **Mundo interior** | emociones, pensamientos, inconsciente, sueños, identidad, autoestima | Psique | ¿Por qué me siento así? ¿Qué me dicen mis sueños? |
| 2 | **El cuerpo que habitamos** | estrés, sueño, respiración, dolor, sexualidad, salud, naturaleza y ecopsicología | Cuerpo | ¿Por qué estoy siempre cansado? ¿Cómo duermo mejor? |
| 3 | **Vínculos** | pareja, familia, apego, crianza, comunicación, grupos, sociedad | Psique, Cuerpo, Sentido | ¿Cómo funcionan mis vínculos? ¿Por qué me cuesta poner límites? |
| 4 | **Ciclos y crisis de la vida** | infancia, adolescencia, maternidades, migración, separaciones, duelo, envejecimiento, muerte | Cuerpo, Sentido | ¿Cómo se atraviesa un duelo? ¿Qué hago con esta crisis? |
| 5 | **Arte de vivir** | filosofías de vida, valores, hábitos, creatividad, trabajo, prácticas cotidianas | Psique, Sentido | ¿Cómo cambio un hábito? ¿Qué puedo aprender de otras filosofías? |
| 6 | **Sentido y espiritualidad** | sentido, existencia, trascendencia, tradiciones contemplativas | Sentido | ¿Cómo encuentro sentido? ¿Qué lugar tiene lo espiritual? |

### Por qué seis y no otros

- **Ciclos y crisis de la vida reemplaza a «Naturaleza y existencia».** Esa etiqueta era vaga y se superponía con Sentido. Lo que realmente agrupaba (duelo, muerte, vejez, migración, crianza) es una experiencia reconocible: *atravesar una etapa o una pérdida*. Es además la mayor demanda clínica que tiene el consultorio.
- **Naturaleza se reparte.** Como cuerpo y tierra, va a *El cuerpo que habitamos* (ecopsicología, ritmos, salud). Como práctica cotidiana y modo de vivir, va a *Arte de vivir*.
- **Vínculos se mantiene como territorio completo** porque es el que más consultas y búsquedas concentra y el más transversal.
- **Seis es el máximo que cabe en un mandala legible** (pétalos de ~60°) y en una grilla móvil de tarjetas sin scroll infinito. Más de seis obliga a jerarquizar otra vez.
- **Se evitó un territorio «Trabajo»**: queda en Arte de vivir hasta que el contenido lo justifique (hoy hay pocas piezas).

### Cómo se cruzan

Un contenido puede tener **varios territorios**. Un artículo sobre duelo migratorio es Ciclos y Vínculos; uno sobre insomnio y rumiación es Cuerpo y Mundo interior. Se marcan con el campo `territorios:` del frontmatter (o por la asignación automática de `territorios.json`). **Nunca se duplica la página**: es una sola URL que aparece en varias vistas.

Los pares que más se cruzan son los que el mandala dibuja como superposiciones:

| Cruce | Ejemplo real |
|---|---|
| Cuerpo × Psique | Ansiedad y respiración: `/laboratorio-respirar-volver-al-presente/` |
| Psique × Sentido | Sombra, mito personal, logoterapia: `/laboratorio-mito-personal/` |
| Cuerpo × Sentido | Meditación y tradiciones contemplativas: `/recursos/meditacion-zen-zazen/` |
| Los tres | Duelo: `/rutas/duelo/` |

## 4. Saberes: desde dónde se mira

El segundo eje no es de experiencia sino de **mirada**. Un mismo territorio se puede mirar desde varios saberes.

| Familia de saberes | Datos que ya existen |
|---|---|
| Escuelas psicológicas | 14 escuelas en `mapa_autores.json` (psicoanálisis, analítica, humanista, cognitivo-conductual, sistémica, desarrollo y apego, corporal, transpersonal…) |
| Filosofía | Estoicos, existencialistas, Sócrates, el cuidado de sí; laboratorios `/laboratorio-estoico/`, `/laboratorio-epicureo/` |
| Tradiciones culturales y espirituales | 27 series de «Psicologías del mundo» y 25 glosarios |
| Ciencia | Escalas validadas, psicología positiva, neurociencia, evidencia clínica |

Un contenido tiene varios saberes: *La sombra según Jung* es analítica, y también dialoga con tradiciones.

## 5. Estatus epistémico: tipo de saber

Hay cosas que se sabe por evidencia, otras que son teorías clínicas, otras filosofías y otras tradiciones que no pretenden ser ciencia. Tratarlas igual confunde. Cada ficha llevará un sello:

| Sello | Qué dice | Ejemplos |
|---|---|---|
| **Evidencia científica** | Hay estudios que la respaldan, con sus límites | GAD-7, PHQ-9, terapia cognitiva |
| **Teoría y escuela clínica** | Un marco clínico con tradición, sin pretensión experimental total | Psicoanálisis, psicología analítica, Gestalt |
| **Filosofía** | Una forma de pensar la vida, no una técnica | Estoicismo, existencialismo |
| **Tradición cultural o espiritual** | Un saber de un pueblo o una tradición, con sus propios criterios | Ubuntu, Naikan, sufismo |
| **Práctica contemplativa** | Una práctica transmitida, con evidencia parcial | Zazen, vipassana, metta |

Reglas: el sello **no ranquea** (la tradición no es «menos»); explica con qué criterio leer. Es obligatorio en artículos y laboratorios nuevos, y se completa por lotes en los existentes. Los tests y escalas ya traen su aviso propio.

## 6. Tono

- **Voseo rioplatense**, cercano pero no confianzudo: «Podés empezar por acá», no «Usted debe».
- **Honesto con los límites.** Nada de promesas de curación; «esto no reemplaza una consulta» donde corresponde, con acceso a `/ayuda-urgente/`.
- **Pluralista y no sincrético.** Se presenta cada saber en sus propios términos y se dice desde dónde habla. No se afirma que «todas las tradiciones dicen lo mismo».
- **Invitación, no diagnóstico.** Los tests y laboratorios ofrecen una foto o un ejercicio, no una etiqueta.
- **Sobrio visualmente.** El mandala es un emblema, no esoterismo: se dibuja con formas geométricas simples y no con simbología religiosa específica.

## 7. Qué no hace este concepto

No rebautiza el consultorio, no mueve las URLs de los artículos, no obliga a leer en orden, no reemplaza la búsqueda, no es una clasificación de las personas (no hay «tipos de usuario»), y no oculta el contenido clínico.
