/* Laboratorios de paz: paz interior, paz en los vínculos, calma en la tormenta y cultura de paz.
   Requiere lab-base.js. Nada se envía a ningún servidor. */
(function () {
  "use strict";
  var LAB = window.LAB;
  if (!LAB) return;

  /* Paz interior: ¿paz o imitación? */
  var OPS_PAZ = ["Paz", "Anestesia", "Evitación", "Resignación"];
  LAB.quiz("paz-o-imitacion", [
    { t: "Estoy triste por lo que pasó, y aun así puedo cocinar, hablar con alguien y dormir. La tristeza está, pero no me lleva puesto.", r: 0, ops: OPS_PAZ, e: "La paz convive con emociones difíciles. No pide que la tristeza desaparezca, sino que haya lugar para ella y para vivir." },
    { t: "Desde que me separé no siento nada. Ni pena ni bronca. Estoy tranquilo, supongo.", r: 1, ops: OPS_PAZ, e: "Dejar de sentir se parece a la calma, pero es ausencia. A veces es una protección necesaria por un tiempo; si se prolonga, conviene mirarla." },
    { t: "No abro los mensajes de mi hermano: así no me altero.", r: 2, ops: OPS_PAZ, e: "Evitar trae alivio inmediato y suele agrandar el problema. La paz evitativa necesita vigilancia constante." },
    { t: "Total, en este trabajo nunca nada va a cambiar. Para qué hacerme problema.", r: 3, ops: OPS_PAZ, e: "La resignación se disfraza de aceptación. La aceptación reconoce lo que no depende de vos y sigue haciendo lo que sí." },
    { t: "Le dije que no a algo que no quería hacer. Me incomodó, pero después me sentí más liviano.", r: 0, ops: OPS_PAZ, e: "La paz verdadera a veces pasa por una incomodidad breve. Lo que deja es descanso, no deuda." },
    { t: "Prefiero ceder siempre: si yo cedo, en casa no hay peleas.", r: 2, ops: OPS_PAZ, e: "Es pacificación: se evita el conflicto visible al precio del resentimiento. Ver «La falsa paz»." },
    { sinComillas: true, t: "«Ya lo solté, todo pasa por algo», dice al día siguiente de que lo despidieran.", r: 1, ops: OPS_PAZ, e: "Puede ser bypass espiritual: usar una idea de paz para no sentir el golpe. Soltar suele venir después de sentir, no en lugar de sentir." },
    { t: "Me enojé, lo dije sin insultar, y después pudimos seguir hablando.", r: 0, ops: OPS_PAZ, e: "Expresar un enojo de manera cuidada no rompe la paz: la protege de lo que se acumula callado." }
  ]);

  LAB.azarLista("gatha", [
    "Inspirando, calmo mi cuerpo. Espirando, sonrío.",
    "Inspirando, sé que estoy inspirando. Espirando, sé que estoy espirando.",
    "Inspirando, vuelvo a este momento. Espirando, suelto lo que no me toca cargar.",
    "Inspirando, siento los pies en el suelo. Espirando, aflojo los hombros.",
    "Inspirando, reconozco lo que siento. Espirando, le hago lugar.",
    "Inspirando, recibo este día. Espirando, no le pido que sea perfecto."
  ]);

  /* Paz en los vínculos: los cuatro jinetes y sus antídotos (Gottman). */
  var OPS_JIN = ["Crítica", "Desprecio", "Actitud defensiva", "Evasión", "Antídoto"];
  LAB.quiz("jinetes", [
    { t: "Vos nunca pensás en nadie más que en vos.", r: 0, ops: OPS_JIN, e: "Ataca a la persona en vez de quejarse de una conducta. El antídoto es el arranque suave: «Me sentí sola con lo de la cena. ¿Podemos repartirlo?»." },
    { sinComillas: true, t: "Con una sonrisa irónica: «Ay, sí, claro, el señor perfecto se olvidó otra vez».", r: 1, ops: OPS_JIN, e: "El sarcasmo y la superioridad son desprecio, el predictor más fuerte de separación en los estudios de Gottman. Antídoto: una cultura de aprecio." },
    { t: "¿Y yo qué iba a saber? Si vos tampoco me avisaste nada.", r: 2, ops: OPS_JIN, e: "Contraatacar o justificarse es defensividad. Antídoto: asumir aunque sea una parte, «tenés razón en que no pregunté»." },
    { sinComillas: true, t: "Él mira el celular, no contesta y se va a otra habitación en medio de la discusión.", r: 3, ops: OPS_JIN, e: "La evasión suele aparecer cuando alguien está desbordado. Antídoto: avisar y pedir una pausa, «necesito veinte minutos y volvemos a hablar»." },
    { t: "Estoy muy alterado y no quiero decir algo que lastime. ¿Podemos seguir en media hora?", r: 4, ops: OPS_JIN, e: "Es el antídoto de la evasión: una pausa avisada, con hora de regreso." },
    { t: "Me dolió que contaras eso delante de tus amigos. Necesito que lo hablemos entre nosotros primero.", r: 4, ops: OPS_JIN, e: "Es un arranque suave: habla de un hecho, de lo que sintió y de lo que necesita, sin atacar a la persona." },
    { t: "Gracias por haberte ocupado de los chicos hoy; sé que estabas cansado.", r: 4, ops: OPS_JIN, e: "Es cultura de aprecio, el antídoto del desprecio: notar y decir lo que el otro hace bien." },
    { t: "Sí, me fui de tono. Lo que te dije de tu madre estuvo de más.", r: 4, ops: OPS_JIN, e: "Asumir responsabilidad, aunque sea parcial, es el antídoto de la actitud defensiva, y funciona como intento de reparación." }
  ]);

  LAB.azarLista("reparacion", [
    "Perdón, me fui de tono. Empiezo de nuevo.",
    "Tenés razón en esto: …",
    "Me estoy poniendo a la defensiva. Dame un segundo.",
    "No quiero ganar esta discusión: quiero que estemos bien.",
    "Esto es importante para mí. ¿Podemos bajar un cambio?",
    "Entiendo que para vos fue así. Contame más.",
    "Necesito una pausa. Vuelvo en veinte minutos y seguimos.",
    "Te quiero, aunque ahora esté enojado.",
    "¿Qué necesitarías de mí en este momento?",
    "Hagamos una tregua y lo retomamos mañana con mate.",
    "Me doy cuenta de que te lastimé. Lo siento.",
    "Estamos del mismo lado, aunque no lo parezca."
  ]);

  /* Calma en la tormenta: ¿esto calma o agita? */
  var OPS_CAL = ["Calma", "Agita", "Depende"];
  LAB.quiz("calma-o-agita", [
    { t: "Calmate, no es para tanto.", r: 1, ops: OPS_CAL, e: "Minimiza lo que la persona siente y le exige un estado que no puede alcanzar. Suele sumar enojo o vergüenza." },
    { t: "Estoy acá. No me voy a ir.", r: 0, ops: OPS_CAL, e: "Ofrece presencia y seguridad, dos de los elementos que Hobfoll y colaboradores señalan como centrales después de una situación crítica." },
    { t: "Te asustaste mucho. Tiene sentido, fue muy fuerte.", r: 0, ops: OPS_CAL, e: "Nombrar y validar la emoción ayuda a bajarla. Es lo que Bion describió como contener: recibir y devolver algo pensable." },
    { t: "Todo va a salir bien, vas a ver.", r: 2, ops: OPS_CAL, e: "Puede tranquilizar si es creíble, pero si no lo es suena vacío. Más honesto: «no sé cómo va a salir, pero estoy con vos en esto»." },
    { t: "¿Querés que te traiga un vaso de agua y nos sentamos un rato?", r: 0, ops: OPS_CAL, e: "Algo pequeño, concreto y con una opción. La calma también es práctica." },
    { t: "Lo que tenés que hacer es…", r: 1, ops: OPS_CAL, e: "Dar soluciones antes de escuchar suele hacer sentir a la persona no escuchada. Primero escuchar; después, si lo pide, ayudar a pensar." },
    { sinComillas: true, t: "No decir nada, sentarse al lado y respirar despacio.", r: 0, ops: OPS_CAL, e: "La corregulación muchas veces es no verbal: un cuerpo más lento invita al otro a bajar el ritmo." },
    { t: "Yo también estoy desesperado, no sé qué vamos a hacer.", r: 2, ops: OPS_CAL, e: "Ser honesto sobre lo propio acerca, pero si se suma desesperación a la desesperación, el desborde crece. Se puede decir «a mí también me asusta» sin perder el ritmo propio." }
  ]);

  LAB.azarLista("frases-calma", [
    "Estoy acá.",
    "Tenés razón en estar así.",
    "Vamos de a un paso.",
    "No tenés que resolverlo ahora.",
    "Respiremos juntos un momento.",
    "Contame. Te escucho.",
    "¿Qué necesitás en este momento?",
    "No sé cómo va a salir, pero no estás solo en esto.",
    "Lo que sentís tiene sentido.",
    "Podemos pedir ayuda juntos."
  ]);

  /* Cultura de paz: violencia directa, estructural o cultural (Galtung). */
  var OPS_GAL = ["Directa", "Estructural", "Cultural"];
  LAB.quiz("galtung", [
    { sinComillas: true, t: "Un grupo de alumnos golpea a un compañero a la salida de la escuela.", r: 0, ops: OPS_GAL, e: "Hay un agresor y una víctima visibles: es violencia directa." },
    { sinComillas: true, t: "En un barrio no hay centro de salud cerca y las personas llegan tarde a sus diagnósticos.", r: 1, ops: OPS_GAL, e: "Nadie golpea a nadie, pero una estructura desigual limita la vida de las personas: violencia estructural." },
    { sinComillas: true, t: "Un chiste que se repite en la oficina sobre que «las mujeres no saben manejar plata».", r: 2, ops: OPS_GAL, e: "Ideas y símbolos que hacen parecer normal la desigualdad: violencia cultural, que legitima las otras dos." },
    { sinComillas: true, t: "Un vecino amenaza a otro por un problema con la medianera.", r: 0, ops: OPS_GAL, e: "La amenaza es violencia directa, aunque no llegue a los golpes." },
    { sinComillas: true, t: "Un sistema de premios en el trabajo hace que siempre ganen los mismos y que los demás compitan por migajas.", r: 1, ops: OPS_GAL, e: "Es una estructura que reparte de manera desigual las oportunidades. Deutsch mostró además que la competencia destructiva engendra más competencia." },
    { sinComillas: true, t: "La idea de que «los hombres no lloran» y que pedir ayuda es de débiles.", r: 2, ops: OPS_GAL, e: "Es un mandato cultural que puede legitimar el sufrimiento callado y la violencia. La cultura de paz trabaja también sobre estas creencias." }
  ]);

  LAB.azarLista("gestos-paz", [
    "Saludá por su nombre a alguien que suele pasar desapercibido.",
    "Escuchá una opinión distinta a la tuya hasta el final, sin preparar la respuesta.",
    "Proponé una tarea que se pueda hacer en equipo en lugar de competir.",
    "Corregí con calma un chiste que humilla a alguien.",
    "Agradecé a alguien que hace un trabajo invisible.",
    "Si hubo una pelea, ofrecé reparar algo concreto.",
    "Preguntale a alguien con quien tenés un conflicto qué necesitaría.",
    "Sumate a un proyecto común de tu barrio, escuela o trabajo.",
    "Antes de compartir una noticia que enoja, chequeá si es cierta.",
    "Cuidá un espacio compartido como si fuera tuyo."
  ]);
})();
