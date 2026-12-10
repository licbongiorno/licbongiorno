/* Laboratorios de apego: hacia un apego seguro, apego ansioso, apego evitativo, apego temeroso y desorganizado,
   y seguridad en la pareja. Requiere lab-base.js. Nada se envía a ningún servidor. */
(function () {
  "use strict";
  var LAB = window.LAB;
  if (!LAB) return;

  /* Hacia un apego seguro: ¿qué estrategia es? (Mikulincer y Shaver: hiperactivación y desactivación). */
  var OPS_EST = ["Hiperactivación (ansiosa)", "Desactivación (evitativa)", "Las dos a la vez", "Seguridad"];
  LAB.quiz("estrategias-apego", [
    { t: "Le mandé tres mensajes seguidos porque no me contestaba. Después me dio vergüenza.", r: 0, ops: OPS_EST, e: "Insistir para recuperar la cercanía es una estrategia de hiperactivación: la alarma sube el volumen para que el otro responda." },
    { t: "Cuando me dijo que me extrañaba, sentí ganas de cambiar de tema.", r: 1, ops: OPS_EST, e: "Incomodarse con la cercanía y desviar la conversación es desactivación: bajar el volumen de la necesidad para no sentirla." },
    { t: "Lo quiero cerca, pero cuando se acerca lo empujo. Y cuando se va, lo busco desesperada.", r: 2, ops: OPS_EST, e: "Acercarse y alejarse a la vez es típico del estilo temeroso: el deseo de cercanía y el miedo a ser herido conviven." },
    { t: "Me angustió que no llamara. Se lo dije tranquilo al otro día y me explicó qué había pasado.", r: 3, ops: OPS_EST, e: "La seguridad no es no angustiarse: es poder decir lo que pasó sin atacar y confiar en que el vínculo aguanta la conversación." },
    { t: "No necesito a nadie. Siempre me arreglé solo.", r: 1, ops: OPS_EST, e: "La autosuficiencia extrema suele ser una forma de no exponerse a que el otro falle. Bowlby la llamó autosuficiencia compulsiva." },
    { t: "Reviso a qué hora se conectó y a quién le puso «me gusta».", r: 0, ops: OPS_EST, e: "Vigilar señales de amenaza es hiperactivación. Alivia un rato y alimenta la alarma." },
    { t: "Estoy cansada, ¿me abrazás un rato? Después sigo con lo mío.", r: 3, ops: OPS_EST, e: "Pedir directo, recibir y volver a la propia vida: refugio seguro y base segura en una sola frase." },
    { t: "Después del mejor fin de semana juntos, empecé a notarle todos los defectos.", r: 1, ops: OPS_EST, e: "Buscar defectos justo después de un momento de intimidad es una forma frecuente de desactivación: pone distancia sin decirlo." },
    { t: "Si me deja, me muero. Pero tampoco me animo a contarle lo que siento de verdad.", r: 2, ops: OPS_EST, e: "Necesitar mucho al otro y a la vez esconderse es la combinación de ansiedad y evitación altas." },
    { t: "Me fui de la discusión, pero le avisé: «Necesito una hora, vuelvo y lo hablamos».", r: 3, ops: OPS_EST, e: "Tomar distancia no es evitación si se avisa y se vuelve. La seguridad incluye poder alejarse sin romper el lazo." }
  ]);

  /* Apego ansioso: ¿conducta de protesta o pedido directo? */
  var OPS_PRO = ["Conducta de protesta", "Pedido directo"];
  LAB.quiz("protesta-o-pedido", [
    { t: "No le contesto en todo el día, así siente lo que es esperar.", r: 0, ops: OPS_PRO, e: "Castigar con el silencio busca que el otro reaccione, pero no le dice qué necesitás. El pedido directo sería: «Me angustia no saber de vos; ¿me escribís si vas a tardar?»." },
    { t: "Me ayuda mucho que me escribas una línea cuando salís del trabajo.", r: 1, ops: OPS_PRO, e: "Es concreto, posible y no acusa. Al otro le resulta fácil decir que sí." },
    { t: "Subo una foto con un amigo para que vea que no lo necesito.", r: 0, ops: OPS_PRO, e: "Provocar celos es una protesta: pretende acercar al otro mostrándole que puede perderte. Suele generar distancia o pelea." },
    { t: "Bueno, si tanto te molesto, me voy.", r: 0, ops: OPS_PRO, e: "Amenazar con irse sin querer irse es una prueba: «si me quiere, me va a frenar». Desgasta la confianza de los dos." },
    { t: "Hoy estoy insegura y necesito un poco más de cariño. No es por algo que hayas hecho.", r: 1, ops: OPS_PRO, e: "Nombra el estado propio, pide y no culpa. Es una forma segura de pedir confirmación." },
    { t: "Llevar la cuenta: «yo te escribí cuatro veces esta semana y vos una».", r: 0, ops: OPS_PRO, e: "Llevar el registro de quién da más convierte el vínculo en una deuda. La necesidad de fondo, sentirse importante, queda sin decirse." },
    { t: "Me gustaría que el domingo sea nuestro día. ¿Te parece?", r: 1, ops: OPS_PRO, e: "Propone algo claro y abierto a la respuesta del otro." },
    { t: "Llamo diez veces seguidas hasta que atiende.", r: 0, ops: OPS_PRO, e: "Es una protesta de alta intensidad. Antes de llamar de nuevo, sirven los pasos para bajar la alarma." }
  ]);

  LAB.azarLista("frases-ancla", [
    "Esto que siento es mi alarma de apego. Es real, y no es una prueba.",
    "Un silencio no es un abandono. Es un silencio.",
    "Puedo esperar una hora sin escribir. Ya lo hice antes.",
    "Mi valor no depende de que me contesten rápido.",
    "Si necesito algo, lo puedo pedir con palabras, sin pruebas.",
    "Estoy acá, conmigo. No me voy a dejar sola en esto.",
    "La ansiedad sube y baja como una ola. Esta también va a bajar.",
    "Lo que sé: no contestó. Lo que imagino: todo lo demás.",
    "Merezco un vínculo que me dé calma, no uno que me tenga en vilo.",
    "Puedo cuidarme ahora y hablarlo mañana, cuando esté en calma."
  ]);

  /* Apego evitativo: ¿qué estrategia de distancia es? */
  var OPS_DES = ["Buscar defectos", "Idealizar a otro (o al pasado)", "Retirarse sin avisar", "Minimizar lo que siento", "Paso hacia la seguridad"];
  LAB.quiz("estrategias-distancia", [
    { t: "Justo cuando la relación se pone seria, me empieza a molestar cómo mastica.", r: 0, ops: OPS_DES, e: "Encontrar defectos cuando aumenta la cercanía es una manera de bajar la intimidad sin tener que decir que da miedo." },
    { t: "Con mi ex era distinto: ahí sí había algo especial.", r: 1, ops: OPS_DES, e: "Idealizar un vínculo pasado o imposible mantiene un pie afuera del vínculo presente." },
    { t: "No contesto durante días cuando la cosa se pone intensa. Después vuelvo como si nada.", r: 2, ops: OPS_DES, e: "Retirarse sin aviso deja al otro en la incertidumbre y suele activarle la alarma. Avisar y volver cambia todo." },
    { t: "No me pasa nada, estoy bien. No es para tanto.", r: 3, ops: OPS_DES, e: "Minimizar es la estrategia más silenciosa. Los estudios muestran que el cuerpo sí se activa, aunque la persona diga que no siente." },
    { t: "Me cuesta decirlo, pero me puso contento que me esperaras.", r: 4, ops: OPS_DES, e: "Nombrar una emoción positiva de cercanía, aunque cueste, es un paso concreto hacia la seguridad." },
    { t: "Necesito estar solo esta tarde. Mañana a la noche te llamo y hablamos.", r: 4, ops: OPS_DES, e: "Pedir espacio con aviso y con regreso: la autonomía no tiene por qué ser huida." },
    { t: "Prefiero no presentarle a mis amigos. Por las dudas.", r: 2, ops: OPS_DES, e: "Mantener los mundos separados es una forma de no comprometerse del todo. Vale preguntarse: ¿por las dudas de qué?" },
    { t: "Cuando llora, me quedo helado y no sé qué hacer. Le dije: «No sé qué decirte, pero me quedo acá».", r: 4, ops: OPS_DES, e: "No hace falta saber qué decir. Quedarse, aunque sea en silencio, es lo que el otro necesita." }
  ]);

  LAB.azarLista("dosis-cercania", [
    "Contale a alguien cercano algo que te pasó hoy, aunque sea chico.",
    "Respondé un mensaje afectuoso con algo más que un emoji.",
    "Decí «te extrañé» si lo sentiste, aunque sea un poco.",
    "Pedí una ayuda concreta que podrías resolver solo.",
    "Quedate cinco minutos más en un abrazo, notando qué te pasa en el cuerpo.",
    "Preguntá «¿cómo estás de verdad?» y escuchá la respuesta entera.",
    "Contá un recuerdo de tu infancia que casi nunca contás.",
    "Cuando sientas ganas de irte, avisá en lugar de desaparecer.",
    "Agradecé algo que te hizo bien, en voz alta y mirando a los ojos.",
    "Dejá que alguien te cuide un rato cuando estés enfermo o cansado."
  ]);

  /* Apego temeroso y desorganizado: anclajes para volver al presente. */
  LAB.azarLista("anclas-presente", [
    "Nombrá cinco cosas que ves, cuatro que podés tocar y tres que escuchás.",
    "Apoyá los pies en el piso y empujá suave. Notá que el suelo te sostiene.",
    "Decite la fecha de hoy, dónde estás y qué edad tenés.",
    "Agarrá algo frío o tibio y concentrate en la temperatura.",
    "Mirá alrededor despacio y encontrá tres cosas de un mismo color.",
    "Exhalá más largo de lo que inhalás, cinco veces.",
    "Poné una mano en el pecho y otra en la panza. Sentí cómo suben y bajan.",
    "Decite: «Eso fue antes. Ahora estoy en otro lugar y con otras personas».",
    "Escuchá el sonido más lejano que puedas, y después el más cercano.",
    "Mové despacio los dedos de las manos y de los pies."
  ]);

  /* Seguridad en la pareja: ¿se gira hacia, en contra o lejos? (Gottman: respuesta a los intentos de conexión). */
  var OPS_GIR = ["Girar hacia", "Girar en contra", "Girar lejos"];
  LAB.quiz("girar-hacia", [
    { t: "Ella: «Mirá ese pájaro». Él levanta la vista: «¡Qué lindo! ¿Qué es?».", r: 0, sinComillas: true, ops: OPS_GIR, e: "Responder a un pequeño intento de conexión, aunque sea trivial, es girar hacia. Gottman observó que las parejas estables lo hacen mucho más." },
    { t: "Él: «Hoy tuve un día horrible». Ella, sin mirar el celular: «Ajá».", r: 2, sinComillas: true, ops: OPS_GIR, e: "Ignorar el intento es girar lejos. No es un ataque, pero deja al otro solo con su pedido." },
    { t: "Ella: «¿Vamos a caminar?». Él: «¿Ahora? Siempre con tus ideas raras».", r: 1, sinComillas: true, ops: OPS_GIR, e: "Responder con fastidio o burla es girar en contra. Duele más que el silencio." },
    { t: "Él: «Me duele la cabeza». Ella: «¿Querés que apague la luz y te traigo agua?».", r: 0, sinComillas: true, ops: OPS_GIR, e: "Responder a la necesidad que hay detrás del comentario es la base del refugio seguro." },
    { t: "Ella: «Te extraño cuando viajás». Él: «Bueno, es trabajo, ¿qué querés que haga?».", r: 1, sinComillas: true, ops: OPS_GIR, e: "Escuchar un pedido de cercanía como una acusación lleva a defenderse. Girar hacia sería: «Yo también te extraño. ¿Hacemos una videollamada a la noche?»." },
    { t: "Él: «¿Viste lo que pasó en el partido?». Ella: «No lo vi, pero contame, te noto contento».", r: 0, sinComillas: true, ops: OPS_GIR, e: "No hace falta compartir el interés: alcanza con interesarse por el otro." }
  ]);

  LAB.azarLista("rituales-conexion", [
    "Seis segundos de beso o abrazo al despedirse y al reencontrarse.",
    "Veinte minutos al final del día para contarse cómo estuvieron, sin resolver nada.",
    "Un mensaje a media tarde que no sea logística.",
    "Una caminata semanal sin pantallas.",
    "Preguntarse cada domingo: «¿Qué necesitás de mí esta semana?».",
    "Decir una cosa concreta que el otro hizo bien, todos los días.",
    "Una cita mensual, aunque sea en casa, con algo distinto.",
    "Antes de dormir, una frase: «Lo mejor de hoy fue…».",
    "Acordar una palabra clave para pedir pausa cuando una discusión se calienta.",
    "Despedirse siempre, aunque estén enojados: «Me voy enojado, pero te quiero»."
  ]);
})();
