/* Estaciones ampliadas de duelo, pareja, sueños, desarrollo y apego, y estrés.
   Requiere lab-base.js. Nada se envía a ningún servidor. */
(function () {
  "use strict";
  var LAB = window.LAB;
  if (!LAB) return;

  /* ---------- Duelo ---------- */
  LAB.quiz("duelo-mitos", [
    { t: "El duelo pasa por cinco etapas, siempre en el mismo orden.", r: "a", e: "Es un mito. Elisabeth Kübler-Ross describió esas etapas en personas que iban a morir, y ella misma aclaró que no son una secuencia fija. El duelo va y viene." },
    { t: "Para hacer bien el duelo hay que soltar y dejar atrás a quien murió.", r: "a", e: "La investigación sobre vínculos continuos muestra que mantener un lazo con quien murió, transformado, es frecuente y puede ser sano." },
    { t: "Al año ya debería estar mejor.", r: "a", e: "No hay un plazo universal. Lo que importa es si, con el tiempo, el dolor deja lugar a la vida." },
    { t: "Algunos días voy a estar bien y otros muy mal, aunque haya pasado tiempo.", r: "b", e: "Es así. El modelo de doble proceso describe justamente esa oscilación entre el dolor y la vida que sigue." },
    { t: "Si no lloro, es que no lo quería.", r: "a", e: "Cada persona tiene su forma de doler. Hay quien llora mucho y quien canaliza el duelo haciendo cosas." },
    { t: "Es mejor no hablarles a los chicos de la muerte, para protegerlos.", r: "a", e: "Los chicos se dan cuenta. Una verdad dicha con palabras simples y compañía los protege más que el silencio." },
    { t: "Distraerme a veces también es parte del duelo.", r: "b", e: "Sí. Tomar distancia del dolor por momentos es parte del proceso, no una forma de negarlo." }
  ]);
  LAB.quiz("duelo-acompanar", [
    { t: "Todo pasa por algo.", r: "b", e: "Aunque se diga con cariño, puede sentirse como si el dolor no tuviera lugar." },
    { t: "No sé qué decirte. Estoy acá.", r: "a", e: "Reconocer que no hay palabras y quedarse cerca suele ayudar más que cualquier frase." },
    { t: "Ya está en un lugar mejor.", r: "b", e: "Puede servir si la persona lo cree, pero muchas veces cierra la conversación." },
    { t: "¿Querés contarme cómo era?", r: "a", e: "Invitar a hablar de quien murió suele ser un regalo: muchos dejan de nombrarlo por miedo a hacer doler." },
    { t: "Tenés que ser fuerte por tus hijos.", r: "b", e: "Agrega una exigencia. Mostrar el dolor también enseña a los hijos que se puede sentir y seguir." },
    { t: "El jueves te llevo la comida, ¿te parece?", r: "a", e: "Las ayudas concretas, con día y hora, suelen valer más que el «avisame si necesitás algo»." }
  ]);

  /* ---------- Pareja ---------- */
  var JIN = ["Crítica", "Desprecio", "Actitud defensiva", "Evasión"];
  LAB.quiz("jinetes", [
    { t: "Nunca pensás en nadie más que en vos. Sos un egoísta.", ops: JIN, r: 0, e: "Ataca a la persona en lugar de la conducta. El antídoto es un planteo suave: hablar de lo que siento y necesito." },
    { sinComillas: true, t: "Pone los ojos en blanco y dice con sarcasmo: «Ah, claro, vos sí que hacés todo perfecto».", ops: JIN, r: 1, e: "El desprecio, con burla o superioridad, fue el mejor predictor de separación en la investigación de Gottman. El antídoto es cultivar el aprecio." },
    { t: "Yo no llegué tarde, el que me hizo salir tarde fuiste vos.", ops: JIN, r: 2, e: "Se defiende devolviendo la culpa. El antídoto es asumir aunque sea una parte de la responsabilidad." },
    { sinComillas: true, t: "En medio de la discusión, se queda callado, mira el celular y no responde.", ops: JIN, r: 3, e: "La evasión suele aparecer cuando la persona está desbordada. El antídoto es pedir una pausa y calmarse, para volver a hablar." },
    { t: "Siempre dejás todo tirado, sos un desastre.", ops: JIN, r: 0, e: "«Siempre» y «sos» convierten un hecho en un defecto de carácter." },
    { t: "Bueno, qué querés que haga, si yo trabajo todo el día.", ops: JIN, r: 2, e: "Una excusa que no escucha el reclamo. Probá: «Tenés razón en que se me pasó; ¿cómo lo resolvemos?»." }
  ]);
  var OFE = ["Hacia", "Lejos", "En contra"];
  LAB.quiz("ofertas", [
    { sinComillas: true, t: "Ella dice: «Mirá ese pájaro». Él levanta la vista y dice: «Uh, qué lindo».", ops: OFE, r: 0, e: "Responde a la oferta de conexión, aunque sea con un gesto mínimo." },
    { sinComillas: true, t: "Él dice: «Hoy tuve un día raro». Ella sigue mirando la tele sin contestar.", ops: OFE, r: 1, e: "La oferta queda sin respuesta. Muchas veces no es mala intención: es distracción. Pero se acumula." },
    { sinComillas: true, t: "Ella dice: «¿Viste que llegó la boleta de la luz?». Él contesta: «¿Y qué querés, que la pague yo como siempre?».", ops: OFE, r: 2, e: "Responde con hostilidad a una oferta neutra." },
    { sinComillas: true, t: "Él le muestra una foto en el celular. Ella dice: «Ahora no puedo, pero a la noche me contás».", ops: OFE, r: 0, e: "Aunque no pueda en ese momento, reconoce la oferta y propone volver. Eso también es girar hacia el otro." }
  ]);
  LAB.azarLista("mapas-del-amor", [
    "¿Qué es lo que más le preocupa a tu pareja en este momento?",
    "¿Cuál fue el mejor momento de la infancia de tu pareja?",
    "¿Qué sueño tiene tu pareja que todavía no cumplió?",
    "¿Quién es la persona que más le molesta en el trabajo a tu pareja, y por qué?",
    "¿Qué gesto le hace bien a tu pareja cuando tiene un mal día?",
    "¿Qué haría tu pareja con un mes libre?",
    "¿Cuál es la comida que más reconforta a tu pareja?",
    "¿Qué le da miedo del futuro a tu pareja?",
    "¿De qué está orgullosa tu pareja que casi nunca cuenta?",
    "¿Qué amistad es hoy la más importante para tu pareja?",
    "¿Qué canción emociona a tu pareja?",
    "¿Qué le gustaría a tu pareja que cambiara en la relación?"
  ]);

  /* ---------- Sueños ---------- */
  LAB.quiz("freud-jung-suenos", [
    { t: "El sueño es la realización disfrazada de un deseo reprimido.", r: "a", e: "Es la tesis central de La interpretación de los sueños (1900)." },
    { t: "El sueño no oculta: muestra la situación del inconsciente tal como es.", r: "b", e: "Jung pensaba que el sueño se expresa en imágenes porque ese es su lenguaje, no para engañar a la conciencia." },
    { t: "Detrás del contenido manifiesto hay un contenido latente que hay que descifrar.", r: "a", e: "Para Freud, el trabajo del sueño (condensación, desplazamiento) disfraza el contenido latente." },
    { t: "El sueño compensa la actitud unilateral de la conciencia.", r: "b", e: "La función compensatoria es una de las ideas centrales de Jung sobre los sueños." },
    { t: "Hay que amplificar la imagen con mitos, cuentos y paralelos culturales.", r: "b", e: "La amplificación es el método junguiano. Freud prefería la asociación libre de la persona." },
    { t: "Lo más importante son las asociaciones libres de quien soñó, a partir de cada elemento.", r: "a", e: "Es el método freudiano. Jung también usaba las asociaciones personales, pero se quedaba cerca de la imagen." }
  ]);

  /* ---------- Desarrollo y apego ---------- */
  var cajaApego = document.querySelector("[data-apego-ejes]");
  if (cajaApego) {
    var ans = cajaApego.querySelector("#ap-ansiedad"), evi = cajaApego.querySelector("#ap-evitacion"), sal = cajaApego.querySelector("[data-apego-salida]"), punto = cajaApego.querySelector("[data-apego-punto]");
    var TEXTOS = {
      seguro: ["Baja ansiedad y baja evitación", "Se parece a lo que Bartholomew y Horowitz llamaron apego seguro: comodidad con la cercanía y con la autonomía, confianza en que el otro va a estar."],
      preocupado: ["Alta ansiedad y baja evitación", "Se parece al patrón preocupado: búsqueda de cercanía con miedo a no ser querido, mucha atención a las señales del otro."],
      rechazante: ["Baja ansiedad y alta evitación", "Se parece al patrón evitativo o rechazante: valoración fuerte de la independencia y cierta incomodidad con la dependencia mutua."],
      temeroso: ["Alta ansiedad y alta evitación", "Se parece al patrón temeroso: deseo de cercanía y, al mismo tiempo, miedo a ser lastimado, que lleva a acercarse y alejarse."]
    };
    var calc = function () {
      var a = +ans.value, e = +evi.value;
      var k = a < 5 ? (e < 5 ? "seguro" : "rechazante") : (e < 5 ? "preocupado" : "temeroso");
      sal.innerHTML = "<strong>" + TEXTOS[k][0] + ".</strong> " + TEXTOS[k][1] + " Es una orientación para pensarte, no un diagnóstico, y el apego cambia con los vínculos.";
      punto.style.left = (e * 10) + "%";
      punto.style.bottom = (a * 10) + "%";
    };
    ans.addEventListener("input", calc);
    evi.addEventListener("input", calc);
    calc();
  }
  LAB.quiz("funcion-reflexiva", [
    { t: "Llora porque es un caprichoso.", r: "b", e: "Le atribuye un rasgo fijo, sin preguntarse qué le pasa." },
    { t: "Creo que llora porque está cansado y no sabe cómo decirlo.", r: "a", e: "Busca el estado mental detrás de la conducta. Arietta Slade llama a esto función reflexiva parental." },
    { t: "Lo hace para provocarme.", r: "b", e: "Interpreta la conducta del chico solo en relación con uno, y con mala intención." },
    { t: "Me enojé con ella porque me hizo acordar a cuando mi mamá me retaba.", r: "a", e: "Reconoce cómo la propia historia influye en la reacción. También es función reflexiva." },
    { t: "Quizás se portó así en el cumpleaños porque había mucha gente y se asustó.", r: "a", e: "Considera el contexto y una emoción posible, sin dar nada por seguro." }
  ]);

  /* ---------- Estrés ---------- */
  var AF = ["Centrado en el problema", "Centrado en la emoción", "Evitación"];
  LAB.quiz("afrontamiento", [
    { sinComillas: true, t: "Tiene mucho trabajo atrasado. Arma una lista, prioriza y le pide ayuda a un compañero.", ops: AF, r: 0, e: "Actúa sobre la situación que genera el estrés." },
    { sinComillas: true, t: "Le diagnosticaron una enfermedad crónica. Va a un grupo de pacientes para hablar de cómo se siente.", ops: AF, r: 1, e: "Cuando la situación no se puede cambiar, regular la emoción es lo más útil." },
    { sinComillas: true, t: "Se le acumulan las deudas. No abre los sobres del banco y se queda hasta tarde con series.", ops: AF, r: 2, e: "Alivia un rato, pero el problema crece. La evitación sostenida suele empeorar el estrés." },
    { sinComillas: true, t: "Discutió con su jefe. Sale a caminar para calmarse y después escribe qué quiere decirle.", ops: AF, r: 1, e: "Primero regula la emoción; después puede pasar al problema. Las dos formas se combinan." },
    { sinComillas: true, t: "Se mudó y no conoce a nadie. Se anota en un taller del barrio.", ops: AF, r: 0, e: "Busca resolver la falta de vínculos con una acción concreta." }
  ]);

  /* ---------- Psicoterapia breve focalizada (Fiorini): intervenciones del terapeuta ---------- */
  var INT = ["Preguntar", "Clarificar", "Señalar", "Interpretar", "Sugerir"];
  LAB.quiz("intervenciones-fiorini", [
    { t: "¿Qué pasó exactamente la noche en que empezó el insomnio?", ops: INT, r: 0, e: "Una pregunta que busca datos concretos de la situación." },
    { t: "Entonces, si entiendo bien, lo que más te angustia no es el trabajo nuevo, sino dejar a tu equipo de antes.", ops: INT, r: 1, e: "Reformula lo dicho para ordenarlo y volverlo más claro." },
    { t: "Noto que cada vez que hablás de tu padre bajás la voz.", ops: INT, r: 2, e: "Llama la atención sobre algo observable, sin explicarlo, y deja que la persona lo piense." },
    { t: "Quizás el insomnio aparece porque crecer en el trabajo se te vive como traicionar a tu viejo grupo, como cuando dejaste el barrio.", ops: INT, r: 3, e: "Propone un sentido no evidente, que conecta el síntoma con un conflicto y con la historia." },
    { t: "¿Y si esta semana probás hablar con tu jefe antes de que se acumule la tensión?", ops: INT, r: 4, e: "Propone una actitud o una acción concreta, algo frecuente en las terapias breves, con un terapeuta activo." }
  ]);

  var MOT = ["Un síntoma", "Una crisis", "Un fracaso adaptativo"];
  LAB.quiz("motivo-fiorini", [
    { t: "Hace dos meses empecé a tener taquicardia y miedo a salir sola a la calle.", ops: MOT, r: 0, e: "Un síntoma que perturba y que aparece en primer plano." },
    { t: "Mi pareja se fue de casa el viernes y no sé cómo seguir.", ops: MOT, r: 1, e: "Algo se rompió de golpe: una crisis." },
    { t: "Me jubilé hace un año y no encuentro qué hacer con mis días.", ops: MOT, r: 2, e: "Dificultad para acomodarse a un cambio de etapa." },
    { t: "Desde hace semanas no puedo concentrarme para estudiar.", ops: MOT, r: 0, e: "Una inhibición, un síntoma que traba una función." },
    { t: "Me mudé por trabajo a otra ciudad y no logro armar una vida acá.", ops: MOT, r: 2, e: "No poder adaptarse a una nueva exigencia." },
    { t: "Ayer murió mi padre de manera inesperada.", ops: MOT, r: 1, e: "Un acontecimiento que irrumpe: una crisis, y el comienzo de un duelo." }
  ]);
  var PLA = ["Grupal", "Caracterológico", "Contexto social"];
  LAB.quiz("situacion-fiorini", [
    { t: "En mi familia siempre fui la que resuelve los problemas de todos.", ops: PLA, r: 0, e: "Un rol en el grupo de pertenencia." },
    { t: "Me cuesta muchísimo decir que no; prefiero cargar con todo.", ops: PLA, r: 1, e: "Un rasgo propio, una manera estable de estar." },
    { t: "Con la inflación, tuve que tomar un segundo trabajo.", ops: PLA, r: 2, e: "Un determinante económico, más allá de la persona." },
    { t: "En la oficina me ubicaron como el que nunca se queja.", ops: PLA, r: 0, e: "El lugar asignado en un grupo." },
    { t: "Necesito que todo esté bajo control antes de relajarme.", ops: PLA, r: 1, e: "Un rasgo de carácter que se pone en juego." },
    { t: "En mi pueblo se espera que las mujeres se casen antes de los treinta.", ops: PLA, r: 2, e: "Un mandato cultural del contexto." }
  ]);
  var FUN = ["Básica", "Defensiva", "Integradora"];
  LAB.quiz("funciones-fiorini", [
    { t: "Antes de la entrevista de trabajo, imagina qué le pueden preguntar.", ops: FUN, r: 0, e: "Anticipación, una función básica." },
    { t: "Dice que no le afecta la separación y cambia rápido de tema.", ops: FUN, r: 1, e: "Una forma de neutralizar la angustia: algo cercano a la negación." },
    { t: "Puede contar su historia de vida y encontrarle un hilo.", ops: FUN, r: 2, e: "Sintetizar y dar coherencia: una función integradora." },
    { t: "Recuerda con detalle lo que le dijo el médico.", ops: FUN, r: 0, e: "Memoria y atención, funciones básicas." },
    { t: "Explica con argumentos impecables por qué no le importa no haber sido invitado.", ops: FUN, r: 1, e: "Una racionalización, al servicio de no sentir." },
    { t: "Sostiene un proyecto a cinco años, aunque hoy esté cansada.", ops: FUN, r: 2, e: "Organizar la vida en torno a un proyecto: una función integradora." }
  ]);
  var ONCE = ["Interrogar", "Proporcionar información", "Confirmar o rectificar", "Clarificar", "Recapitular", "Señalar", "Interpretar", "Sugerir", "Intervención directiva", "Operación de encuadre", "Metaintervención"];
  LAB.quiz("intervenciones-fiorini-11", [
    { t: "¿Qué te dijo exactamente tu hermano esa noche?", ops: ONCE, r: 0, e: "Pide datos precisos del relato." },
    { t: "Los ataques de pánico son muy frecuentes y no producen un infarto, aunque se sientan así.", ops: ONCE, r: 1, e: "Da información que la persona no tenía." },
    { t: "No es cierto que nunca hayas podido terminar nada: terminaste la carrera trabajando.", ops: ONCE, r: 2, e: "Rectifica una idea de la persona sobre sí misma y muestra un punto ciego." },
    { t: "O sea: lo que te angustia no es la mudanza en sí, sino dejar sola a tu madre.", ops: ONCE, r: 3, e: "Despeja el relato y recorta lo significativo." },
    { t: "En estas cuatro sesiones vimos tu relación con tu jefe, con tu padre y con tu pareja, y en las tres aparece el miedo a decepcionar.", ops: ONCE, r: 4, e: "Resume de manera sintética lo trabajado a lo largo del tiempo." },
    { t: "Te reíste justo cuando nombraste a tu ex.", ops: ONCE, r: 5, e: "Muestra algo sin explicarlo y deja que la persona lo piense." },
    { t: "Tal vez llegás tarde a todo lo que te importa porque llegar a tiempo sería admitir cuánto lo deseás.", ops: ONCE, r: 6, e: "Propone un sentido no evidente, ligado a un conflicto." },
    { t: "¿Qué te parece si probás contarle a tu amiga lo que te pasó?", ops: ONCE, r: 7, e: "Propone una acción posible, sin imponerla." },
    { t: "Esta semana, antes de dormir, anotá tres cosas que te preocupan y dejá el celular fuera del cuarto.", ops: ONCE, r: 8, e: "Indica una tarea concreta de manera explícita." },
    { t: "Como acordamos, vamos a trabajar unas veinte sesiones sobre el tema de tu separación.", ops: ONCE, r: 9, e: "Recuerda las condiciones del trabajo: tiempo y foco." },
    { t: "Te hago tantas preguntas sobre los detalles porque ahí suele esconderse lo importante.", ops: ONCE, r: 10, e: "Explica el sentido de las intervenciones anteriores." }
  ]);
  var TOP = ["Lo dado", "El límite", "El caos creador", "Lo posible"];
  LAB.quiz("topica-fiorini", [
    { t: "Hace quince años que trabaja en lo mismo, de la misma manera, y le sale de memoria.", ops: TOP, r: 0, e: "Formas constituidas, conocidas: lo dado." },
    { t: "Quiere renunciar; cada vez que lo piensa siente vértigo y, a la vez, una extraña alegría.", ops: TOP, r: 1, e: "El borde de lo dado: ansiedad y placer al mismo tiempo." },
    { t: "Después de la separación, nada tiene su lugar: horarios, amigos, ideas sobre sí mismo.", ops: TOP, r: 2, e: "Las formas se desarman: un espacio abierto en muchas direcciones." },
    { t: "Empieza a imaginar una forma de vivir que antes no se le había ocurrido.", ops: TOP, r: 3, e: "Emerge una forma nueva: lo posible." },
    { t: "La novela que escribió hace años hoy le parece algo ajeno, una parte de su pasado.", ops: TOP, r: 0, e: "Lo creado se vuelve, con el tiempo, algo dado." },
    { t: "En el taller de pintura rompe todas sus reglas y no sabe qué va a salir.", ops: TOP, r: 2, e: "Desarmar las formas: el caos creador." }
  ]);
  var FM = ["Forma sin movimiento", "Movimiento sin forma", "Oscilar en el límite"];
  LAB.quiz("forma-movimiento-fiorini", [
    { t: "Revisa tres veces que la puerta esté cerrada y no puede salir sin su rutina.", ops: FM, r: 0, e: "Orden y repetición: forma rígida." },
    { t: "Empieza un proyecto nuevo cada mes, con entusiasmo, y ninguno llega a término.", ops: FM, r: 1, e: "Mucha intensidad, sin que algo tome forma." },
    { t: "Quiere viajar sola; arma la valija, se acerca al aeropuerto y vuelve a casa.", ops: FM, r: 2, e: "Acercarse al borde y retroceder." },
    { t: "Tiene todo planificado al detalle y siente que su vida está quieta.", ops: FM, r: 0, e: "Forma sin movimiento." },
    { t: "Pasa de un vínculo intenso a otro, sin poder quedarse.", ops: FM, r: 1, e: "Movimiento sin forma." }
  ]);

  var FAM = ["Psicométrica", "Proyectiva"];
  LAB.quiz("familias-psicodiagnostico", [
    { t: "Una escala de inteligencia con subpruebas cronometradas y puntajes comparados con baremos.", ops: FAM, r: 0, e: "Estandarizada y comparada con una población de referencia: psicométrica." },
    { t: "Una serie de manchas de tinta sobre las que se pregunta qué podría ser.", ops: FAM, r: 1, e: "Es el Rorschach: un estímulo ambiguo, sin respuestas correctas." },
    { t: "Un cuestionario de personalidad con cientos de afirmaciones para responder verdadero o falso.", ops: FAM, r: 0, e: "Consignas fijas y puntuación estandarizada: psicométrico." },
    { t: "Dibujar una casa, un árbol y una persona.", ops: FAM, r: 1, e: "El HTP es una técnica proyectiva gráfica." },
    { t: "Láminas con escenas ambiguas, sobre las que se pide contar una historia.", ops: FAM, r: 1, e: "El TAT: la historia que se arma habla de quien la cuenta." },
    { t: "Una prueba de matrices en la que hay que completar la figura que falta.", ops: FAM, r: 0, e: "Las matrices progresivas miden razonamiento y tienen respuestas correctas." },
    { t: "Completar frases que empiezan, por ejemplo, con «Mi mayor miedo…».", ops: FAM, r: 1, e: "Las frases incompletas son una técnica proyectiva verbal." }
  ]);
  LAB.quiz("mitos-psicodiagnostico", [
    { t: "Con un solo test se puede saber cómo es una persona.", r: "a", e: "Mito. Se usa una batería, y las conclusiones salen de integrar varias técnicas con la entrevista." },
    { t: "En las técnicas proyectivas no hay respuestas correctas ni incorrectas.", r: "b", e: "Verdad. Lo que importa es cómo responde cada persona, no si acierta." },
    { t: "Conviene buscar en internet las láminas y practicar los dibujos antes de ir.", r: "a", e: "Mito. Prepararse así no ayuda y puede invalidar los resultados. Es mejor responder con naturalidad." },
    { t: "Dibujar mal es una mala señal.", r: "a", e: "Mito. En las técnicas gráficas no se evalúa la habilidad artística." },
    { t: "En una evaluación clínica, tenés derecho a una devolución comprensible.", r: "b", e: "Verdad. La entrevista de devolución es parte del proceso." },
    { t: "Estar nervioso arruina la evaluación.", r: "a", e: "Mito. Los nervios son esperables, y el profesional los tiene en cuenta al interpretar." },
    { t: "Las técnicas psicométricas comparan tus resultados con los de una población de referencia.", r: "b", e: "Verdad. Para eso se usan los baremos." },
    { t: "Lo que digas en la evaluación puede contarse libremente a cualquiera.", r: "a", e: "Mito. Está protegido por el secreto profesional, con los límites que fija la ley." }
  ]);
  var ALMA = ["Razón", "Ánimo (thymós)", "Deseo"];
  LAB.quiz("alma-tripartita-platon", [
    { t: "Sabe que tiene que rendir un examen, arma un plan de repasos y lo sigue.", ops: ALMA, r: 0, e: "Planificar y buscar lo conveniente: la parte racional, el auriga." },
    { t: "Se indigna ante una injusticia en el trabajo y quiere decir algo ya.", ops: ALMA, r: 1, e: "La indignación y el coraje son del ánimo, el caballo noble." },
    { t: "A las tres de la mañana siente ganas de comerse el postre.", ops: ALMA, r: 2, e: "Un apetito: el caballo que tira para su lado." },
    { t: "Antes de contestar un mensaje enojado, se pregunta qué le conviene de verdad.", ops: ALMA, r: 0, e: "Detenerse a evaluar es función de la razón." },
    { t: "Siente el orgullo herido cuando lo critican delante de otros.", ops: ALMA, r: 1, e: "El honor y el orgullo se asocian con el thymós." },
    { t: "Tiene sed después de caminar y quiere agua.", ops: ALMA, r: 2, e: "Un apetito corporal, es decir, el deseo." }
  ]);
  var W_PRES = ["Solo está presente", "La atención lo toma"];
  LAB.quiz("apercepcion-wundt", [
    { t: "Mientras leés, el ruido del tránsito suena de fondo y no registrás nada de él.", r: "a", e: "Está en el campo de la conciencia, pero la atención no lo toma." },
    { t: "De pronto decidís seguir la conversación de la mesa de al lado y entender lo que dicen.", r: "b", e: "La atención lo toma y lo organiza: es apercepción." },
    { t: "Comparás dos sonidos con cuidado para decidir cuál es más agudo.", r: "b", e: "Una atención activa que organiza lo percibido." },
    { t: "En el borde de tu campo visual hay colores que no mirás directamente.", r: "a", e: "Están presentes, pero no en el foco de la atención." },
    { t: "Te concentrás en cómo se siente el contacto de la silla con la espalda.", r: "b", e: "Antes estaba presente; ahora la atención lo toma." }
  ]);
  var W_DOS = ["Se estudia en el laboratorio", "Se estudia a través de la cultura"];
  LAB.quiz("dos-psicologias-wundt", [
    { t: "Cuánto tarda alguien en apretar un botón al oír un sonido.", ops: W_DOS, r: 0, e: "Un proceso simple, medible con aparatos." },
    { t: "El origen y la evolución del lenguaje.", ops: W_DOS, r: 1, e: "Wundt lo estudió en la Psicología de los pueblos." },
    { t: "Los mitos de una comunidad.", ops: W_DOS, r: 1, e: "Los mitos son parte de la psicología de los pueblos." },
    { t: "Qué intensidad tiene una luz para un observador.", ops: W_DOS, r: 0, e: "Una sensación simple, estudiable con un estímulo controlado." },
    { t: "Las costumbres y el arte de un pueblo.", ops: W_DOS, r: 1, e: "Procesos superiores que se entienden por la cultura." },
    { t: "Cómo cambia el tiempo de reacción según la tarea.", ops: W_DOS, r: 0, e: "Una medida de laboratorio." }
  ]);
  var IM8 = ["Lingüística", "Lógico-matemática", "Espacial", "Musical", "Corporal-cinestésica", "Interpersonal", "Intrapersonal", "Naturalista"];
  LAB.quiz("ocho-inteligencias-gardner", [
    { t: "Escribir un cuento que emociona a quien lo lee.", ops: IM8, r: 0, e: "Manejo de las palabras." },
    { t: "Encontrar el patrón en una serie de números.", ops: IM8, r: 1, e: "Razonamiento y patrones." },
    { t: "Imaginar cómo quedaría un mueble en un cuarto antes de comprarlo.", ops: IM8, r: 2, e: "Pensar en imágenes y en el espacio." },
    { t: "Escuchar una canción y reconocer cuándo una nota desafina.", ops: IM8, r: 3, e: "Percibir tonos y melodías." },
    { t: "Bailar siguiendo un ritmo con precisión.", ops: IM8, r: 4, e: "Usar el cuerpo con habilidad." },
    { t: "Notar que un amigo está mal aunque diga que no.", ops: IM8, r: 5, e: "Comprender a los demás." },
    { t: "Reconocer qué te motiva y qué límites tenés.", ops: IM8, r: 6, e: "Conocerse a uno mismo." },
    { t: "Identificar especies de aves por su canto y su forma.", ops: IM8, r: 7, e: "Reconocer y clasificar elementos de la naturaleza." }
  ]);
  LAB.quiz("mitos-inteligencias", [
    { t: "Gardner publicó su teoría en 1983 y, con el tiempo, su lista llegó a ocho inteligencias.", r: "b", e: "Verdad. Las ocho son las que se mencionan habitualmente." },
    { t: "La teoría de las inteligencias múltiples está comprobada empíricamente.", r: "a", e: "Mito. Tiene poco respaldo empírico y es muy criticada." },
    { t: "Enseñar a cada alumno según su estilo de aprendizaje (visual, auditivo, kinestésico) mejora el aprendizaje.", r: "a", e: "Mito. Las revisiones no encontraron evidencia sólida de eso." },
    { t: "Gardner aclaró que las inteligencias múltiples no son estilos de aprendizaje.", r: "b", e: "Verdad. Son capacidades en distintos dominios, no maneras de aprender." },
    { t: "Un cuestionario online puede decirte qué tipo de inteligencia tenés.", r: "a", e: "Mito. Esos cuestionarios no están validados para eso." },
    { t: "Reconocer talentos variados en los alumnos es un aporte valioso de la teoría.", r: "b", e: "Verdad. Es su aporte más reconocido, aun con las críticas." },
    { t: "Las capacidades cognitivas suelen estar relacionadas entre sí.", r: "b", e: "Verdad. Es uno de los hallazgos que dificulta pensarlas como independientes." }
  ]);
  var VIA = ["Eclecticismo técnico", "Integración teórica", "Factores comunes", "Integración asimilativa"];
  LAB.quiz("vias-integracion", [
    { t: "Un terapeuta elige, para cada problema, la técnica con mejor respaldo, sin importar de qué escuela venga.", ops: VIA, r: 0, e: "Elegir técnicas según la evidencia, sin una teoría que las una." },
    { t: "Un equipo construye un marco nuevo que articula dos teorías a nivel conceptual.", ops: VIA, r: 1, e: "Combinar teorías en un marco unificado." },
    { t: "Un profesional prioriza construir una buena alianza, dar esperanza y mostrar empatía, que se dan en todas las terapias.", ops: VIA, r: 2, e: "Trabajar sobre los ingredientes compartidos." },
    { t: "Una terapeuta trabaja desde su enfoque de base y suma con criterio una técnica de regulación de otro enfoque.", ops: VIA, r: 3, e: "Asimilar técnicas de otros desde un eje propio." },
    { t: "Alguien usa un poco de cada cosa según el día, sin eje ni criterio.", ops: VIA.concat(["Ninguna: es mezclar sin criterio"]), r: 4, e: "Eso no es integrar: falta eje teórico y criterio clínico." }
  ]);
  var ETA = ["Precontemplación", "Contemplación", "Preparación", "Acción", "Mantenimiento"];
  LAB.quiz("etapas-cambio-prochaska", [
    { t: "Dice que no tiene problema con el alcohol y que su familia exagera.", ops: ETA, r: 0, e: "No considera un cambio." },
    { t: "Sabe que fumar le hace mal, piensa en dejarlo, pero cada vez se convence de que todavía no es momento.", ops: ETA, r: 1, e: "Ambivalencia: ve razones a favor y en contra." },
    { t: "Eligió una fecha, pidió un turno y avisó en su casa que va a empezar.", ops: ETA, r: 2, e: "Decisión y planificación." },
    { t: "Hace tres semanas que dejó el cigarrillo y cambió sus rutinas.", ops: ETA, r: 3, e: "Cambios visibles en la conducta y el entorno." },
    { t: "Hace un año que sostiene el cambio y se prepara para las situaciones de riesgo.", ops: ETA, r: 4, e: "Sostener el cambio y prevenir recaídas." },
    { t: "Tuvo una recaída y se pregunta qué aprender para la próxima vez.", ops: ETA, r: 4, e: "En el modelo, las recaídas son parte del proceso de mantenimiento." }
  ]);
  LAB.quiz("naturaleza-mitos", [
    { t: "Estar en la naturaleza cura la depresión.", r: "a", e: "Los estudios sugieren beneficios sobre la rumiación y el ánimo, sobre todo a corto plazo y en personas sanas (Bratman y colaboradores, 2015). No curan trastornos ni reemplazan un tratamiento." },
    { t: "Ver un paisaje desde la ventana se asoció con una recuperación más rápida en pacientes operados.", r: "b", e: "Es lo que encontró Ulrich en 1984, con registros de un hospital. Como no fue un ensayo al azar, hay que tomarlo como una pista." },
    { t: "Hay una dosis comprobada de 120 minutos semanales de naturaleza que todos deberían cumplir.", r: "a", e: "White y colaboradores (2019) encontraron esa asociación en una encuesta de casi 20.000 personas, pero es un estudio observacional y los propios autores advierten que no es un umbral ni una indicación." },
    { t: "Según la teoría de los Kaplan, la naturaleza ayuda a que descanse la atención que exige esfuerzo.", r: "b", e: "Es la teoría de la restauración de la atención (1989). Una revisión de 2016 (Ohly y colaboradores) le encontró apoyo en algunas medidas de atención y no en otras." },
    { t: "La biofilia es un hecho demostrado de nuestra biología.", r: "a", e: "Wilson la propuso en 1984 como hipótesis. Kellert y Wilson reunieron en 1993 ensayos a favor y en contra. Sigue siendo debatida y difícil de probar." },
    { t: "El «trastorno por déficit de naturaleza» es un diagnóstico clínico.", r: "a", e: "Richard Louv popularizó la expresión en 2005 y él mismo aclaró que no es un diagnóstico médico. No figura en los manuales clínicos." },
    { t: "La jardinería se asoció con menos síntomas de depresión y ansiedad en un metaanálisis.", r: "b", e: "Soga, Gaston y Yamaura (2017) reunieron 22 estudios y encontraron esa asociación. Detectaron sesgo de publicación, aunque el efecto se sostuvo al corregirlo." },
    { t: "Ver u oír pájaros en la vida diaria se asoció con mejor bienestar momentáneo.", r: "b", e: "Hammoud y colaboradores (2022) lo encontraron con una aplicación de celular en 1.292 personas. La muestra era autoseleccionada: es una asociación, no una prueba de causa." },
    { t: "Tener un animal de compañía mejora la salud mental de cualquier persona.", r: "a", e: "Herzog (2011) sostuvo que el «efecto mascota» general es todavía una hipótesis. Brooks y colaboradoras (2018) encontraron beneficios para algunas personas y también la carga del cuidado y el dolor de la pérdida." },
    { t: "Los experimentos de Harlow mostraron que las crías buscaban consuelo además de comida.", r: "b", e: "Las crías de macaco preferían la madre de tela a la de alambre que daba leche, sobre todo ante la amenaza (1958). Hoy esos métodos no serían éticamente aceptables." },
    { t: "Llorar la muerte de un animal es exagerado.", r: "a", e: "El duelo por un animal puede ser profundo. Kenneth Doka llamó duelo no reconocido a las pérdidas que el entorno no habilita a llorar." },
    { t: "Duelo ecológico, solastalgia y ecoansiedad son lo mismo.", r: "a", e: "El duelo ecológico mira lo perdido (Cunsolo y Ellis, 2018); la solastalgia, el cambio del propio lugar mientras uno sigue ahí (Albrecht y colaboradores, 2007); la ecoansiedad, la preocupación por el futuro. Ninguno es un diagnóstico." },
    { t: "Preocuparse por el clima siempre es un síntoma.", r: "a", e: "Clayton (2020) señala que puede ser una respuesta proporcionada a una amenaza real. Conviene consultar cuando paraliza o afecta el sueño, el trabajo o los vínculos." },
    { t: "La esperanza que reconoce la gravedad del problema se asoció con más acción ambiental que la esperanza basada en la negación.", r: "b", e: "Es lo que encontró Maria Ojala (2012) en jóvenes: la esperanza constructiva se asoció con más conducta proambiental." }
  ]);
  LAB.quiz("separacion-mitos", [
    { t: "Si estoy en desacuerdo con la cuota alimentaria, no me queda más que aceptarla.", r: "a", e: "En general existen vías legales para pedir que se revise, sobre todo si cambian las circunstancias. Cómo y cuándo depende de cada caso y lo orienta un abogado o abogada. Lo que depende de vos es usar esos canales y no otros." },
    { t: "Perdonar significa reconciliarse.", r: "a", e: "Worthington distingue las dos cosas: el perdón depende de uno; la reconciliación, de los dos. Se puede perdonar sin volver a confiar, y sin dejar de reclamar lo que corresponde." },
    { t: "La culpa a veces informa algo, y a veces sólo castiga.", r: "b", e: "La culpa por un acto concreto puede llevar a reparar. Cuando se vuelve un juicio sobre uno mismo («soy malo»), Tangney y Dearing la describen como vergüenza, que suele llevar a esconderse más que a reparar." },
    { t: "Sentir bronca durante una separación quiere decir que algo anda mal en mí.", r: "a", e: "El enojo es una respuesta esperable ante lo que se vive como un agravio (Lazarus, 1991). La dificultad aparece cuando decide por uno lo que se hace o se dice." },
    { t: "Extrañar una casa o unos animales es un duelo menor que no debería doler tanto.", r: "a", e: "Pauline Boss describió cómo las pérdidas sin cierre ni reconocimiento social pueden doler mucho y prolongarse. El tamaño de un duelo no lo fija una regla externa." },
    { t: "Que los hijos queden en medio del conflicto entre los padres suele afectarlos.", r: "b", e: "La investigación sobre divorcio, como la de Robert Emery, señala el conflicto entre los padres, sobre todo cuando los hijos quedan en el medio, como uno de los riesgos más estudiados para ellos." },
    { t: "En la terapia de aceptación y compromiso, aceptar el malestar es resignarse.", r: "a", e: "Aceptar, en ACT, es dejar de pelear con lo que se siente para poder actuar según lo que importa. No implica dejar de reclamar ni de cambiar lo que se puede cambiar." }
  ]);
  LAB.quiz("conflicto-mitos", [
    { t: "Si no respondo nunca, el conflicto se apaga.", r: "a", e: "Depende. A veces el silencio total hace que la otra parte escale para obtener una respuesta, y hay temas (los chicos, los horarios) que necesitan contestación. Por eso se recomiendan respuestas breves y concretas, sin entrar en la pelea." },
    { t: "Si hay violencia, lo mejor es confrontar para que se termine.", r: "a", e: "La seguridad va primero. Confrontar en el momento puede aumentar el riesgo. Lo prudente es alejarse, pedir ayuda (911 si hay peligro) y canalizar el reclamo por la vía legal, con un abogado o abogada." },
    { t: "Documentar lo que pasa puede ayudar en un proceso legal.", r: "b", e: "Un registro con fechas, hechos, testigos y mensajes originales puede ser útil. Qué sirve como prueba y cómo presentarla lo orienta tu abogado o abogada." },
    { t: "Los hijos tienen que ver el conflicto para que entiendan lo que pasa.", r: "a", e: "La investigación sobre divorcio, como la de Robert Emery, señala que quedar en medio del conflicto entre los padres es uno de los riesgos más estudiados para los hijos. Pueden recibir una explicación según su edad sin ser testigos ni mensajeros." },
    { t: "La violencia en la pareja puede venir de cualquiera de las partes.", r: "b", e: "Puede ejercerla una mujer o un varón, y puede sufrirla una mujer o un varón. Lo que la define es el uso del miedo, el daño o el control para imponerse, no el género de quien la ejerce." }
  ]);
  LAB.quiz("fortalezas-mitos", [
    { t: "Las fortalezas son rasgos fijos que no cambian.", r: "a", e: "Peterson y Seligman (2004) las definieron como relativamente estables, no inmutables: disposiciones que se pueden cultivar. Cuánto cambian con ejercicios es otra pregunta, y los efectos de las intervenciones fueron más modestos de lo que se anunció al principio (Mongrain y Anselmo-Matthews, 2012)." },
    { t: "Usar más una fortaleza siempre mejora la vida.", r: "a", e: "Depende del contexto y de la dosis. Grant y Schwartz (2011) propusieron que muchas cualidades positivas tienen un punto a partir del cual sus efectos se vuelven negativos. La bondad sin límites puede terminar en desgaste; la prudencia, en evitación." },
    { t: "Un test mide de forma definitiva cuáles son tus fortalezas.", r: "a", e: "Mito a medias. Hay cuestionarios publicados, como el VIA-IS, pero son autorreportes: registran cómo se describe una persona, no lo que hace. El test de este sitio, además, es de elaboración propia y no está validado. Sirve para pensar, no para medir." },
    { t: "Los análisis estadísticos confirman que las 24 fortalezas se agrupan en seis virtudes.", r: "a", e: "Las seis virtudes son una propuesta teórica basada en tradiciones culturales. Con más de un millón de respuestas, McGrath (2015) encontró que los datos se ordenan mejor en tres grandes factores. La clasificación sigue siendo útil como mapa, no como estructura demostrada." },
    { t: "La esperanza, la vitalidad, la gratitud, el amor y la curiosidad estuvieron entre las fortalezas más asociadas con la satisfacción vital.", r: "b", e: "Es lo que encontraron Park, Peterson y Seligman (2004) con más de cinco mil adultos que respondieron por internet. Es una correlación de autorreporte: no prueba que esas fortalezas causen la satisfacción." },
    { t: "Hacer actos de bondad se asoció con más bienestar en quien los hace.", r: "b", e: "Curry y colaboradores (2018) reunieron 27 estudios y encontraron ese efecto, de tamaño pequeño a mediano. Ayudar a otros hace bien, pero no es un tratamiento." }
  ]);
  LAB.quiz("terapias-corporales-mitos", [
    { t: "Reich explicó la coraza muscular con una energía orgónica comprobada.", r: "a", e: "Wilhelm Reich (1933) describió la coraza muscular como una defensa corporal, y ese es un aporte clínico. Su hipótesis posterior de una «energía orgónica» no tiene respaldo científico." },
    { t: "El cuerpo guarda los recuerdos traumáticos como un archivo que se abre con un masaje.", r: "a", e: "El cuerpo participa de la experiencia traumática, por ejemplo en la activación y en los patrones defensivos que describen Ogden, Minton y Pain (2006). Eso no significa que almacene recuerdos como un archivo que se pueda abrir tocándolo." },
    { t: "Hacer temblar el cuerpo libera el trauma, como propone el TRE.", r: "a", e: "La liberación por temblores neurogénicos es una hipótesis de David Berceli, sin consenso sobre su mecanismo. Los estudios disponibles son pequeños y exploratorios: no permiten afirmar que el temblor trate el trauma." },
    { t: "La sensación corporal puede dar información que todavía no tiene palabras.", r: "b", e: "Verdad, con cautela. Eugene Gendlin (1978) la llamó sensación sentida (felt sense) y creó el focusing para escucharla. Es una de las líneas del campo con investigación propia, aunque no todo lo que se siente es una verdad sobre uno." },
    { t: "El método Feldenkrais es una psicoterapia.", r: "a", e: "Moshe Feldenkrais (1972) propuso una práctica de movimiento y aprendizaje, sin interpretar conflictos ni historia personal. Se usa como complemento; la revisión de Hillier y Worley (2015) encontró resultados prometedores con evidencia de calidad limitada." },
    { t: "Si hay trauma o desborde emocional, conviene trabajar con un profesional formado.", r: "b", e: "El trabajo corporal puede activar recuerdos y emociones intensas. Ogden y Fisher (2015) insisten en regular la activación y en poder pausar, algo que requiere formación específica." },
    { t: "Una buena terapia corporal puede prometer descargas o curaciones rápidas.", r: "a", e: "Una buena práctica no promete eso. Incluso en métodos más estudiados, como Feldenkrais, la revisión de Hillier y Worley (2015) pidió leer los resultados con cautela por el riesgo de sesgo de muchos estudios." }
  ]);
  LAB.quiz("focusing-mitos", [
    { t: "Para hacer focusing hay que seguir los seis pasos en un orden estricto.", r: "a", e: "Gendlin describió los seis pasos en Focusing (1978), pero los presentaba como un andamiaje: se usan mientras ayudan, y se pueden saltear o repetir." },
    { t: "La sensación sentida es lo mismo que una emoción.", r: "a", e: "Es más amplia y más difusa: la impresión corporal de toda una situación, todavía sin palabras. Una emoción precisa, como el miedo o la bronca, puede ser parte de ella." },
    { t: "Gendlin desarrolló el focusing a partir de investigar qué pasaba en las terapias que producían cambios.", r: "b", e: "Gendlin trabajó con Carl Rogers y estudió las sesiones de psicoterapia. Observó que el cambio se asociaba con la manera en que las personas se referían a lo que sentían, y de ahí salió el focusing." },
    { t: "Si no aparece ninguna sensación, el ejercicio fracasó.", r: "a", e: "Muchas veces la sensación tarda en formarse, o aparece apenas. Notar que no aparece nada también es una experiencia, y se puede volver a intentar otro día." },
    { t: "Existe una escala para estudiar cuánto se refiere una persona a su experiencia sentida.", r: "b", e: "Es la Escala de Experiencing, desarrollada por Klein, Gendlin y colaboradores. Se usó para investigar los procesos de cambio en la psicoterapia (Hendricks, 2002)." },
    { t: "El focusing reemplaza el tratamiento de un trauma.", r: "a", e: "Puede ser un recurso dentro de una terapia, pero escuchar una sensación ligada a un trauma puede desbordar. En ese caso conviene trabajar con un profesional formado." }
  ]);
  LAB.quiz("tono-mitos", [
    { t: "La teoría polivagal es un hecho establecido de la neurofisiología.", r: "a", e: "Stephen Porges la propuso en 1995 y se usa mucho en psicoterapias corporales y del trauma. Su base neurofisiológica está fuertemente cuestionada: Grossman (2023) sostiene que sus cinco premisas básicas son insostenibles o muy improbables. El debate sigue abierto." },
    { t: "El EMDR tiene respaldo en guías de tratamiento para el estrés postraumático.", r: "b", e: "La Organización Mundial de la Salud (2013) lo recomienda, junto con la terapia cognitivo-conductual centrada en el trauma, para el TEPT en adultos. Se hace con un terapeuta formado." },
    { t: "En el EMDR, el movimiento de los ojos es lo único que produce el efecto.", r: "a", e: "Lee y Cuijpers (2013) encontraron un efecto adicional moderado de los movimientos oculares, pero advirtieron que la calidad de los estudios no era óptima. Un metaanálisis de 2020 no pudo confirmarlo. Si el movimiento ocular es un ingrediente activo sigue en discusión, aunque el tratamiento completo tiene respaldo." },
    { t: "La técnica Alexander se probó en un ensayo grande en dolor de espalda.", r: "b", e: "Little y colaboradores (2008) estudiaron a 579 pacientes con dolor de espalda crónico o recurrente, de 64 consultorios de Inglaterra. Seis lecciones seguidas de ejercicio fueron casi tan eficaces como 24 lecciones." },
    { t: "La eutonía es una psicoterapia.", r: "a", e: "Es una educación corporal: trabaja el tono, el contacto y la conciencia de la piel y del apoyo. No hay ensayos controlados conocidos; su respaldo es pedagógico y de práctica." },
    { t: "Gerda Alexander, creadora de la eutonía, y F. M. Alexander, de la técnica Alexander, eran parientes.", r: "a", e: "No tenían parentesco. Comparten el apellido y el interés por el cuerpo, pero son dos propuestas distintas: Gerda Alexander (1908-1994) era una docente alemana-danesa de rítmica; F. M. Alexander (1869-1955), un actor australiano." },
    { t: "La psicomotricidad nació en la medicina francesa a comienzos del siglo XX.", r: "b", e: "El neurólogo Ernest Dupré introdujo el término en el discurso médico en 1905, según Calmels (2003), al estudiar las relaciones entre motricidad y psiquismo." }
  ]);
  LAB.quiz("espiritualidad-mitos", [
    { t: "Espiritualidad y religión son lo mismo.", r: "a", e: "Se superponen, pero no son idénticas: hay quienes viven la espiritualidad dentro de una religión, otros por fuera y otros no la viven. La psicología de la religión estudia estas formas sin jerarquizarlas." },
    { t: "Toda experiencia mística es un síntoma.", r: "a", e: "William James (1902) las describió como experiencias humanas con rasgos propios. Una categoría como «Problema religioso o espiritual» (V62.89 del DSM-IV) no es un trastorno: es un motivo de atención clínica." },
    { t: "Toda experiencia extraordinaria es evolución espiritual.", r: "a", e: "No necesariamente. Ante una experiencia que desorganiza conviene descartar episodios maníacos, psicóticos o disociativos, y causas médicas o por sustancias." },
    { t: "El afrontamiento religioso puede ayudar o pesar.", r: "b", e: "Pargament y colaboradores (1998) distinguieron un afrontamiento positivo y uno negativo, y cada uno se asoció de forma distinta con la salud y la adaptación." },
    { t: "En estudios rigurosos predominó una relación inversa entre religiosidad o espiritualidad y depresión.", r: "b", e: "Bonelli y colaboradores (2012) encontraron esa relación en 119 de los 178 estudios más rigurosos (67 %). Los autores advierten que no está resuelto si para cada persona funciona como recurso o como carga." },
    { t: "Fowler propuso que todas las personas llegan a la sexta etapa de la fe.", r: "a", e: "James Fowler (1981) describió seis etapas, pero no todos las atraviesan todas, y las edades son aproximadas. Tampoco son un ranking de personas." },
    { t: "Usar la meditación para no sentir nunca bronca o tristeza es lo que Welwood llamó bypass espiritual.", r: "b", e: "John Welwood acuñó el término en 1984 para describir el uso de ideas y prácticas espirituales para esquivar asuntos emocionales y personales pendientes." },
    { t: "Las constelaciones familiares demostraron que los representantes perciben lo que sienten personas que no conocen.", r: "a", e: "No hay respaldo científico para esa idea. Un ensayo de Weinhold y colaboradores (2013) encontró mejoras con seminarios conducidos por psicoterapeutas formados, lo que no prueba el mecanismo que propuso Hellinger." },
    { t: "En un ensayo publicado en 2021, la psilocibina no fue mejor que un antidepresivo en el resultado principal.", r: "b", e: "Carhart-Harris y colaboradores compararon psilocibina con escitalopram en depresión, ambos con apoyo psicoterapéutico, y no hubo diferencia en la medida principal. La investigación es prometedora pero más modesta de lo que se difunde." }
  ]);
  LAB.quiz("corporal-mitos", [
    { t: "Wilhelm Reich describió la coraza muscular como una defensa frente a ciertas emociones.", r: "b", e: "Es su aporte clínico en Análisis del carácter (1933): tensiones crónicas que protegen de sentir y limitan la respiración." },
    { t: "La energía orgónica de Reich es un hallazgo comprobado.", r: "a", e: "Fue una hipótesis posterior de Reich que no tiene respaldo científico. Conviene separarla de su aporte sobre la defensa corporal." },
    { t: "En la bioenergética de Alexander Lowen, el apoyo en los pies tiene un lugar central.", r: "b", e: "Lowen (Bioenergetics, 1975) trabaja con la respiración, la expresión emocional y el arraigo o apoyo en el suelo (grounding)." },
    { t: "La sensación sentida de Gendlin es una emoción ya definida, como el miedo o la bronca.", r: "a", e: "Gendlin (Focusing, 1978) la describió como una impresión corporal global de una situación, todavía sin palabras. Una emoción puede ser parte de ella." },
    { t: "Aflojar una tensión muscular libera siempre un recuerdo traumático guardado ahí.", r: "a", e: "El cuerpo participa de la experiencia emocional, pero no guarda recuerdos como un archivo que se abre al tocarlo." },
    { t: "Si una práctica corporal te desborda, conviene parar y volver al apoyo y a lo que te rodea.", r: "b", e: "Trabajar con el cuerpo puede movilizar emociones fuertes. Detenerse es parte del trabajo, y si se repite, conviene hacerlo con un profesional formado." }
  ]);
  LAB.quiz("transpersonal-mitos", [
    { t: "Stanislav y Christina Grof llamaron emergencia espiritual a una crisis en la que el crecimiento se vuelve caótico y abrumador.", r: "b", e: "Es la idea central de Spiritual Emergency (1989), una compilación que editaron con aportes de varios autores." },
    { t: "El DSM-IV incluyó el «problema religioso o espiritual» como un trastorno mental.", r: "a", e: "Desde 1994 es un motivo de atención clínica, no un trastorno. Lo propusieron Lukoff, Lu y Turner (1992)." },
    { t: "Toda experiencia extraordinaria es una señal de evolución espiritual.", r: "a", e: "No necesariamente. Conviene descartar episodios maníacos, psicóticos o disociativos y causas médicas o por sustancias, sin patologizar tampoco de entrada." },
    { t: "La respiración holotrópica es adecuada para cualquier persona.", r: "a", e: "Se desaconseja con embarazo, enfermedad cardiovascular, epilepsia o antecedentes de psicosis, trastorno bipolar o crisis de pánico, entre otros. Puede movilizar material intenso." },
    { t: "Para Assagioli, la desidentificación consiste en reconocer que tenés partes sin reducirte a ninguna de ellas.", r: "b", e: "Es uno de los ejercicios centrales de la psicosíntesis: «tengo emociones, pero no soy solo mis emociones»." },
    { t: "Usar ideas espirituales para no sentir el dolor o la bronca es una forma de crecimiento.", r: "a", e: "John Welwood llamó a eso bypass espiritual (1984): esquivar con lo espiritual asuntos emocionales pendientes." }
  ]);
  LAB.quiz("mejor-version-mitos", [
    { t: "Tu mejor versión es la que nunca se equivoca.", r: "a", e: "No. Una mejor versión es una dirección más fiel a lo que te importa, con errores incluidos. Pensarla como una versión sin fallas es la puerta al perfeccionismo." },
    { t: "Escribir sobre tu mejor yo posible se asoció con más bienestar.", r: "b", e: "King (2001) lo halló en estudiantes. La revisión de Carrillo y colaboradores (2019) mostró efectos pequeños a moderados: ayuda, pero no transforma la vida." },
    { t: "El perfeccionismo socialmente prescrito aumentó entre 1989 y 2016.", r: "b", e: "Curran y Hill (2019) encontraron un aumento del 33 % en estudiantes universitarios de Estados Unidos, Canadá y Reino Unido. El mecanismo cultural no fue probado." },
    { t: "Un valor se cumple y se tacha como una meta.", r: "a", e: "En ACT (Hayes, Strosahl y Wilson, 1999), un valor es una dirección que nunca se cumple del todo, como ir hacia el oeste. Las metas sí se alcanzan y se tachan." },
    { t: "Ser más exigente con uno mismo es el mejor camino para mejorar.", r: "a", e: "Neff (2003) propuso la autocompasión, es decir, amabilidad con uno mismo ante el error, como una actitud sana hacia uno mismo, sin que exigirse más sea el camino." },
    { t: "Los yo posibles incluyen también el yo que tememos ser.", r: "b", e: "Markus y Nurius (1986) los describieron como versiones imaginadas que expresan esperanzas y también miedos." },
    { t: "La distancia con el «debería» se asocia con ansiedad.", r: "b", e: "Higgins (1987) la asoció con agitación y ansiedad; la distancia con el ideal, con desánimo y tristeza." }
  ]);
  LAB.quiz("afrontamiento-mitos", [
    { t: "Hay una estrategia de afrontamiento que sirve para todo.", r: "a", e: "Bonanno y Burton (2013) criticaron esa idea, la «falacia de la eficacia uniforme». Lo que ayuda depende de la situación, y por eso proponen la flexibilidad." },
    { t: "Cuando algo no se puede cambiar, regular lo que sentís también es afrontar.", r: "b", e: "Lazarus y Folkman (1984) distinguieron el afrontamiento centrado en el problema del centrado en la emoción. Los dos son necesarios, y el segundo cobra peso cuando la situación no se puede cambiar." },
    { t: "Rumiar un problema ayuda a resolverlo.", r: "a", e: "En el metaanálisis de Aldao, Nolen-Hoeksema y Schweizer (2010), la rumiación se asoció con más síntomas. Es una asociación, no una causa, y según Bonanno y Burton depende del contexto." },
    { t: "El alcohol alivia al principio y suele empeorar las cosas después.", r: "b", e: "Es una de las trampas frecuentes del afrontamiento: tapar con sustancias da un alivio rápido y suele costar más adelante." },
    { t: "Evitar todo lo que te angustia es la forma más segura de cuidarte.", r: "a", e: "Evitar alivia en el momento, pero en la investigación de Aldao y colaboradores (2010) se asoció con más síntomas. Conviene mirar qué te cuesta después." },
    { t: "Darte cuenta de si una estrategia funciona y cambiarla es parte de afrontar bien.", r: "b", e: "Es el tercer componente de la flexibilidad según Bonanno y Burton (2013): la respuesta a la retroalimentación." },
    { t: "El estrés depende solo de lo que pasa, no de cómo lo evaluamos.", r: "a", e: "Para Lazarus y Folkman (1984), el estrés depende de la evaluación que hace la persona: qué está en juego y qué recursos cree tener." }
  ]);
  LAB.quiz("ikigai-mitos", [
    { t: "El diagrama de los cuatro círculos es el concepto japonés original de ikigai.", r: "a", e: "No: viene del diagrama del propósito del astrólogo español Andrés Zuzunaga, y Marc Winn lo rebautizó «ikigai» en un blog de 2014. Sirve para reflexionar, pero no representa el concepto japonés." },
    { t: "En Japón, el ikigai suele estar en lo cotidiano: vínculos, roles y pequeñas alegrías.", r: "b", e: "Así lo entiende la tradición que popularizó Mieko Kamiya: lo que hace que la vida valga la pena, no necesariamente una gran misión." },
    { t: "Tu ikigai tiene que ser tu trabajo.", r: "a", e: "No necesariamente. Puede estar en el trabajo, pero también en la familia, la comunidad o una actividad por gusto." },
    { t: "Mieko Kamiya popularizó el concepto a partir de su trabajo con pacientes en un sanatorio.", r: "b", e: "En Ikigai ni tsuite (1966) partió de su experiencia con pacientes con lepra en Nagashima Aiseien, donde notó en muchos una sensación de falta de sentido." },
    { t: "Un estudio con 43.391 adultos japoneses (Ohsaki) demostró que tener ikigai alarga la vida.", r: "a", e: "Sone y colaboradores (2008) hallaron que quienes dijeron no tener ikigai tuvieron un riesgo de muerte 1,5 veces mayor, pero es una asociación medida con una sola pregunta, no una prueba de causa." },
    { t: "Sin una gran misión, no se puede tener ikigai.", r: "a", e: "Es justo lo contrario de lo que sugiere el concepto: las pequeñas cosas que dan vida cuentan, y pueden cambiar a lo largo de las etapas." }
  ]);
  LAB.quiz("fobias-mitos", [
    { t: "Evitar lo que te da miedo es la mejor manera de superarlo.", r: "a", e: "Evitar alivia enseguida, pero mantiene el miedo: nunca comprobás que podías tolerarlo. La exposición gradual es lo que tiene respaldo." },
    { t: "La exposición es un tratamiento con respaldo para las fobias específicas.", r: "b", e: "En el metaanálisis de Wolitzky-Taylor y colaboradores (2008), con 33 ensayos aleatorizados, la exposición tuvo efectos grandes frente a no tratar y superó al placebo y a otras psicoterapias." },
    { t: "La exposición consiste en enfrentar de golpe lo que más miedo da.", r: "a", e: "Suele hacerse de forma gradual y voluntaria, con una jerarquía de situaciones de menor a mayor, empezando por la que menos miedo da." },
    { t: "Una sola sesión intensiva de exposición, con un terapeuta, puede ayudar en algunas fobias.", r: "b", e: "Öst (1989) describió un tratamiento de una sesión intensiva de exposición para fobias específicas." },
    { t: "Tener una fobia significa ser débil o exagerado.", r: "a", e: "Es una forma de ansiedad frecuente que no depende de la voluntad ni del carácter, y tiene tratamiento." },
    { t: "En la fobia a la sangre conviene consultar antes de practicar, porque puede producir desmayo.", r: "b", e: "A diferencia de otras fobias, puede bajar la presión y provocar un desmayo. Conviene consultar a un profesional antes de exponerte." },
    { t: "Si la ansiedad sube durante la práctica, hay que irse enseguida.", r: "a", e: "Irse en el pico alivia pero refuerza la evitación. La ansiedad sube, llega a un máximo y baja; quedarse un rato más ayuda a aprenderlo, siempre dentro de lo tolerable." }
  ]);
  LAB.quiz("decisiones-mitos", [
    { t: "Buscar siempre la mejor opción posible hace que quedes más conforme con lo que elegís.", r: "a", e: "Schwartz y colaboradores (2002) encontraron lo contrario: quienes maximizan informaron más arrepentimiento y menos satisfacción que quienes eligen una opción suficientemente buena." },
    { t: "Tener muchas opciones siempre paraliza.", r: "a", e: "Un metaanálisis de Scheibehenne, Greifeneder y Todd (2010) encontró que, en promedio, el efecto de la sobrecarga de opciones fue cercano a cero, con mucha variación según las condiciones." },
    { t: "Pensamos de dos maneras: una rápida e intuitiva y otra lenta y deliberada.", r: "b", e: "Es la distinción que Daniel Kahneman difundió en Pensar rápido, pensar despacio (2011). Las dos son útiles, según el tipo de decisión." },
    { t: "Para decidir bien hace falta tener toda la información.", r: "a", e: "Casi nunca se tiene toda. Alcanza con información suficiente para el tipo de decisión, sobre todo si es reversible y se puede revisar." },
    { t: "Tus valores pueden servir como criterio cuando las opciones parecen empatadas.", r: "b", e: "La terapia de aceptación y compromiso propone usar los valores como dirección: preguntarte qué opción te acerca a lo que te importa." },
    { t: "Si una decisión sale mal, significa que la decidiste mal.", r: "a", e: "Una buena decisión puede tener un mal resultado por factores que no dependían de vos. Conviene evaluar cómo decidiste con lo que sabías en ese momento." }
  ]);
  LAB.quiz("pantallas-mitos", [
    { t: "Está demostrado que el uso de tecnología es la causa principal del malestar adolescente.", r: "a", e: "Orben y Przybylski (2019) encontraron una asociación negativa pero chica: el uso de tecnología explicó como máximo el 0,4 % de la variación en el bienestar de más de 355.000 adolescentes." },
    { t: "Limitar las redes sociales durante unas semanas se asoció con menos soledad en un experimento.", r: "b", e: "Hunt y colaboradores (2018): estudiantes que limitaron las redes a unos 30 minutos por día durante tres semanas informaron menos soledad y depresión que el grupo control." },
    { t: "El debate sobre redes y salud mental adolescente está cerrado.", r: "a", e: "Jonathan Haidt (2024) sostiene que los smartphones causaron un aumento de problemas en adolescentes; Candice Odgers (2024), en Nature, objetó que confunde correlación con causa. Sigue abierto." },
    { t: "Importa más cómo y para qué usás las pantallas que solo la cantidad de horas.", r: "b", e: "La comparación, lo que se desplaza (sueño, movimiento, encuentros) y el para qué suelen decir más que el número de horas." },
    { t: "Usar el celular antes de dormir no tiene ninguna relación con el descanso.", r: "a", e: "Lo que se desplaza importa: el tiempo de pantalla nocturno puede quitarle tiempo al sueño. Más en el laboratorio de insomnio." },
    { t: "Notar tu uso sin culparte es un buen primer paso para cambiarlo.", r: "b", e: "La autoobservación sin juicio permite ver patrones. La culpa suele llevar a esconder el uso más que a cambiarlo." }
  ]);
  LAB.quiz("apuestas-mitos", [
    { t: "Si venís perdiendo, es más probable que la próxima apuesta salga ganadora.", r: "a", e: "En los juegos de azar cada resultado es independiente del anterior. «Perseguir» las pérdidas es justamente una de las señales del trastorno por juego." },
    { t: "El DSM-5 (2013) incluyó el juego como un trastorno adictivo, el primero sin sustancia.", r: "b", e: "Lo trasladó a la categoría de trastornos relacionados con sustancias y trastornos adictivos, como «trastorno por juego»." },
    { t: "Con suficiente análisis y experiencia se puede controlar el resultado de un juego de azar.", r: "a", e: "Es la ilusión de control: la sensación de influir en algo que depende del azar. La publicidad suele alimentarla." },
    { t: "Ganar de vez en cuando, sin saber cuándo, es lo que más hace que se siga jugando.", r: "b", e: "Es el refuerzo intermitente: los premios impredecibles mantienen la conducta más que los premios fijos." },
    { t: "Las encuestas sobre adolescentes y apuestas online miden adicción.", r: "a", e: "Miden uso (haber apostado o conocer a alguien que lo hizo), no adicción, y no son comparables entre sí." },
    { t: "Se puede tener un problema con el juego aunque no se apueste todos los días.", r: "b", e: "Lo que cuenta es la pérdida de control y el daño, como no poder dejar, mentir para ocultarlo o endeudarse, no solo la frecuencia." },
    { t: "Dar plata a un hijo para saldar una deuda de juego, sin hablar, resuelve el problema.", r: "a", e: "Alivia el momento pero deja intacto lo que sostiene el juego. Conviene hablar sin humillar, poner límites con los medios de pago y consultar." }
  ]);
  LAB.quiz("cuidar-mitos", [
    { t: "Quien cuida bien no se siente cansado ni enojado.", r: "a", e: "La sobrecarga, la culpa, el enojo y la ambivalencia son esperables y no hablan de cuidar mal." },
    { t: "Quienes cuidan muestran, en promedio, más estrés y depresión que quienes no cuidan.", r: "b", e: "Pinquart y Sörensen (2003), 84 artículos: la diferencia fue mayor en lo psicológico que en la salud física." },
    { t: "Pedir ayuda es una señal de que no se quiere a la persona.", r: "a", e: "Repartir tareas y aceptar ayuda hace sostenible el cuidado, y suele mejorar también la calidad de lo que se da." },
    { t: "Se puede sentir duelo por alguien que todavía está vivo.", r: "b", e: "Es el duelo anticipado: tristeza por lo que ya cambió o se va perdiendo. Es habitual y no es traición." },
    { t: "Descansar es egoísta cuando la otra persona te necesita.", r: "a", e: "Los descansos, aunque sean breves, permiten seguir cuidando sin enfermarte. Cuidarte es parte del cuidado." },
    { t: "El estudio de la «carga» del cuidador tiene su origen en trabajos como el de Zarit (1980).", r: "b", e: "Zarit, Reever y Bach-Peterson (1980) estudiaron los sentimientos de carga en familiares de adultos mayores con deterioro." }
  ]);
  LAB.quiz("act-mitos", [
    { t: "Para la ACT, el objetivo es que los pensamientos difíciles desaparezcan.", r: "a", e: "No hace falta que los pensamientos se vayan. La ACT propone hacerles lugar y, con eso a cuestas, moverte hacia lo que te importa." },
    { t: "La defusión no discute si un pensamiento es cierto: cambia la relación con él.", r: "b", e: "Cuando estamos fusionados con un pensamiento lo vivimos como una verdad. La defusión cambia esa relación." },
    { t: "Aceptar significa resignarse a cualquier sufrimiento.", r: "a", e: "Aceptar no significa tolerar situaciones de maltrato ni resignarse a un sufrimiento que tiene solución. Si algo te daña, la prioridad es cuidarte y pedir ayuda." },
    { t: "Los valores son direcciones que se viven, no metas que se cumplen.", r: "b", e: "Los valores no se «cumplen»: se viven. Por eso se trabajan con acciones pequeñas que vayan en esa dirección." },
    { t: "En la metáfora de la cuerda, hay que ganarle la pelea al monstruo.", r: "a", e: "Soltar la cuerda no es ganar: el monstruo sigue ahí, pero tus manos quedan libres para hacer otra cosa." },
    { t: "Hay que esperar a que se vaya el miedo para dar un paso hacia lo que te importa.", r: "a", e: "El ejercicio propone hacer una acción pequeña aunque aparezca el miedo, llevando esos pensamientos y emociones con vos." }
  ]);
  LAB.quiz("autocompasion-lab-mitos", [
    { t: "Tratarte con amabilidad te vuelve más vago y complaciente.", r: "a", e: "Según las investigaciones de Kristin Neff, la autocompasión no vuelve a las personas más vagas ni complacientes: se asocia con más motivación para mejorar y menos miedo al fracaso." },
    { t: "La autocompasión es tenerse lástima o conformarse con poco.", r: "a", e: "Es acortar la distancia entre cómo te hablás y cómo le hablarías a un amigo, sin tenerse lástima ni conformarse con poco." },
    { t: "Para Neff, la autocompasión reúne amabilidad con uno mismo, humanidad compartida y atención plena.", r: "b", e: "Por separado ayudan; cuando se superponen, aparece la autocompasión." },
    { t: "Pensar «a nadie más le pasa esto» es una muestra de humanidad compartida.", r: "a", e: "Es lo contrario: la humanidad compartida recuerda que equivocarse y sufrir es parte de la experiencia humana. No estás solo." },
    { t: "La autoestima que depende de ser siempre el mejor es frágil.", r: "b", e: "La que se apoya en tratarse bien es mucho más estable." },
    { t: "Si al tratarte con amabilidad aparece una tristeza vieja, el ejercicio salió mal.", r: "a", e: "No es que salga mal: es que algo se está aflojando. Si te pasa con intensidad, conviene trabajarlo acompañado." }
  ]);
  LAB.quiz("trauma-mitos", [
    { t: "Todo lo doloroso es trauma, y todas las personas que atraviesan algo terrible desarrollan síntomas.", r: "a", e: "No todo lo doloroso es trauma, y no todas las personas que atraviesan algo terrible desarrollan síntomas." },
    { t: "Para Judith Herman, las reacciones al trauma son respuestas comprensibles a situaciones anormales.", r: "b", e: "No son signos de debilidad. Entenderlas suele ser un primer alivio." },
    { t: "Si después de algo muy difícil seguís con reacciones intensas, es debilidad o exageración.", r: "a", e: "No es debilidad ni exageración: es una reacción que tiene tratamiento. Podés pedir ayuda cuando lo necesites." },
    { t: "Sin seguridad, no conviene avanzar sobre los recuerdos.", r: "b", e: "Para Herman, la seguridad es la etapa más importante de la recuperación y muchas veces es la más larga." },
    { t: "Las etapas de la recuperación se recorren en línea recta, sin volver atrás.", r: "a", e: "No son lineales: se vuelve a las anteriores muchas veces, cada vez con más recursos." },
    { t: "Estar siempre en guardia o sobresaltarse con facilidad puede ser una reacción al trauma.", r: "b", e: "El cuerpo sigue preparado para un peligro que ya no está. Es una de las familias de reacciones, y tiene tratamiento." }
  ]);
  LAB.quiz("regulacion-mitos", [
    { t: "Regularse es calmarse a fuerza de voluntad o respirar hondo hasta que se pase.", r: "a", e: "Es, en buena parte, aprender a reconocer las señales del cuerpo y acompañarlas de a poco, para que recupere la sensación de estar a salvo en el presente." },
    { t: "Daniel Siegel llamó ventana de tolerancia a la franja en la que podemos sentir sin desbordarnos.", r: "b", e: "Dentro de la ventana hay emoción, pero también podemos pensar y elegir." },
    { t: "Sentirse apagado, entumecido o desconectado es una forma de salirse de la ventana.", r: "b", e: "Es la hipoactivación, por debajo de la ventana. La hiperactivación, por encima, es sentirse acelerado." },
    { t: "En la pendulación conviene ir directo a la incomodidad más intensa.", r: "a", e: "Se elige una incomodidad leve, no la más intensa. Levine habla de titulación: acercarse de a gotas, y terminar siempre en el recurso." },
    { t: "Practicar cuando estás tranquilo hace más fácil usar los recursos cuando los necesitás.", r: "b", e: "Así, cuando salgas de la ventana, vas a tener a mano por dónde volver." },
    { t: "Los recursos son solo ejercicios del cuerpo.", r: "a", e: "Pat Ogden habla de recursos del cuerpo, de los vínculos, del entorno o internos: todo lo que te ayuda a volver a tu ventana." }
  ]);
  LAB.quiz("emociones-mitos", [
    { t: "Hay emociones buenas y emociones malas.", r: "a", e: "Las emociones no son buenas ni malas: son información. Hay formas de expresarlas que lastiman, pero ninguna emoción está prohibida." },
    { t: "Ponerle nombre a una emoción ya la vuelve un poco más manejable.", r: "b", e: "Por eso este laboratorio empieza por encontrar la palabra justa." },
    { t: "Según Ekman, hay un grupo de emociones básicas que se reconocen en culturas muy distintas.", r: "b", e: "De cada una se desprenden muchas emociones más finas, con sus matices." },
    { t: "El enojo solo sirve para lastimar.", r: "a", e: "Avisa que algo es injusto o que se cruzó un límite, y da energía para defenderse. Suele pedir poner un límite o ser escuchado." },
    { t: "Si la tristeza dura semanas y nada interesa, alcanza con esperar.", r: "a", e: "Puede ser depresión: vale la pena consultar." },
    { t: "Para Jung, las emociones son energía y una puerta para darse cuenta.", r: "b", e: "Mirarlas con curiosidad es una forma de acercarse a eso." }
  ]);
  LAB.quiz("meditacion-mitos", [
    { t: "Para meditar hace falta un almohadón especial, incienso y una hora libre.", r: "a", e: "Hace falta un lugar donde sentarte un rato y la disposición a darte cuenta de que te fuiste a otro lado, y volver." },
    { t: "Si te distraés, meditaste mal.", r: "a", e: "Darte cuenta de que te fuiste y volver es lo que entrena. No hay meditaciones «buenas» o «malas»: hay ratos de práctica." },
    { t: "Cinco minutos todos los días valen más que una hora una vez.", r: "b", e: "Corto y seguido: la regularidad pesa más que la duración." },
    { t: "Meditar es seguro para todas las personas en cualquier momento.", r: "a", e: "Es seguro para la mayoría, pero no para todas ni en cualquier momento. Si aparecen recuerdos traumáticos o mucha angustia, frená, abrí los ojos y volvé a algo concreto." },
    { t: "«Una palabra que calma» es lo mismo que la meditación trascendental.", r: "a", e: "Herbert Benson describió la respuesta de relajación. No es la meditación trascendental, que se enseña con un mantra asignado, sino una versión libre." },
    { t: "Ponerle una etiqueta breve a lo que aparece es una técnica de la vipassana.", r: "b", e: "Poner en palabras lo que sentimos, según la investigación, baja su intensidad." }
  ]);
  LAB.quiz("mindfulness-mitos", [
    { t: "Mindfulness es dejar la mente en blanco y estar siempre en paz.", r: "a", e: "Es algo más simple: darte cuenta de lo que estás haciendo mientras lo hacés." },
    { t: "Kabat-Zinn lo definió como prestar atención a propósito, en el momento presente y sin juzgar.", r: "b", e: "Por eso distraerte es parte de la práctica: volver es el ejercicio." },
    { t: "Distraerte arruina la práctica.", r: "a", e: "Distraerte es parte de la práctica. Volver es el ejercicio." },
    { t: "Un impulso crece como una ola, llega a un pico y, si no se actúa en seguida, vuelve a bajar.", r: "b", e: "Surfearlo es acompañarlo con la atención y la respiración, sin pelear ni obedecer." },
    { t: "Ante un impulso, solo se puede obedecerlo o pelearlo.", r: "a", e: "La práctica propone una tercera opción: acompañarlo como quien surfea una ola." },
    { t: "La atención plena es adecuada en cualquier momento, aun con trauma o depresión intensa.", r: "a", e: "No es para todos los momentos. Con trauma o una depresión intensa, conviene hacerlo acompañado." }
  ]);
  LAB.quiz("sentido-mitos", [
    { t: "Según Frankl, el sentido se inventa o se recibe hecho.", r: "a", e: "Para él, el sentido no se inventa ni se recibe hecho: se descubre en cada situación concreta." },
    { t: "Frankl describió tres vías del sentido: lo que damos, lo que recibimos y la actitud frente a lo que no podemos cambiar.", r: "b", e: "Son los valores de creación, de experiencia y de actitud." },
    { t: "Tomar una actitud frente a lo que no podés cambiar significa que «esté bien».", r: "a", e: "No se trata de que esté bien, sino de qué hacés vos con eso." },
    { t: "La pregunta invertida de Frankl es qué espera la vida de mí, y no qué espero yo de la vida.", r: "b", e: "Cambia el lugar desde donde mirás: de esperar que algo llegue a preguntarte a qué estás siendo llamado." },
    { t: "Si el dolor es muy reciente, conviene buscarle un sentido cuanto antes.", r: "a", e: "Quizás no sea el momento: primero está el tiempo de sentirlo." },
    { t: "La sensación de que nada tiene sentido puede ser parte de una depresión.", r: "b", e: "Si se sostiene en el tiempo o dejaste de disfrutar de casi todo, no es un problema de reflexión: es algo para consultar." }
  ]);
  LAB.quiz("valores-mitos", [
    { t: "Los valores son metas que se cumplen de una vez.", r: "a", e: "Son como una brújula: no un lugar al que se llega, sino una dirección que se elige cada día." },
    { t: "Hay valores mejores que otros.", r: "a", e: "No hay valores mejores que otros. Elegí lo que te importa, no lo que «debería» importarte." },
    { t: "A veces el malestar no viene de lo que nos pasa, sino de lo lejos que estamos de lo que valoramos.", r: "b", e: "Por eso este laboratorio parte de elegir y ordenar tus valores." },
    { t: "Para Frankl, lo que más nos sostiene es el sentido.", r: "b", e: "Sobrevivió a los campos de concentración y sostuvo que el sentido es lo que más nos sostiene." },
    { t: "Ver una distancia grande entre lo que valorás y la vida que llevás es un fracaso.", r: "a", e: "No es un fracaso: es información. Si duele, es un buen momento para conversarlo." },
    { t: "Las terapias de aceptación y compromiso trabajan los valores como una brújula.", r: "b", e: "Una dirección que se elige cada día, no un lugar al que se llega." }
  ]);
  LAB.quiz("alcohol-mitos", [
    { t: "Según la OMS, hay un nivel de consumo de alcohol totalmente seguro para la salud.", r: "a", e: "La OMS advirtió en 2023 que no hay un nivel totalmente seguro: el riesgo crece con la cantidad. Contar lo que tomás es un primer paso, sin juicio." },
    { t: "Lo único que importa para saber si el consumo es un problema es la cantidad.", r: "a", e: "Más que la cantidad, importa lo que el consumo hace en tu vida." },
    { t: "El AUDIT-C es un diagnóstico.", r: "a", e: "Son las tres primeras preguntas del AUDIT, de la OMS, y se usan para detectar un consumo de riesgo. No es un diagnóstico." },
    { t: "Si hoy no querés dejar de tomar, igual podés reducir los riesgos.", r: "b", e: "La reducción de daños es un enfoque de salud pública que acompaña a las personas donde están." },
    { t: "Las ganas de tomar suelen bajar en minutos si no se las alimenta.", r: "b", e: "Marlatt propuso tratarlas como una ola: sube, llega a un pico y baja. Si podés, esperá veinte minutos antes de decidir." },
    { t: "Si tomás mucho todos los días desde hace tiempo, dejar de golpe es siempre seguro.", r: "a", e: "Puede ser peligroso. Antes de dejar, consultá con un médico: hay tratamientos que ayudan. Si aparecen temblores fuertes, confusión, alucinaciones o convulsiones, andá a una guardia o llamá al 107." }
  ]);
  LAB.quiz("psicodrama-mitos", [
  { t: "Según Moreno, los conflictos se resuelven sobre todo hablando sobre ellos.", r: "a", e: "Mito. Para Moreno muchas cosas no se resuelven hablando, sino actuándolas: poner en escena el conflicto permite verlo desde afuera y probar respuestas distintas." },
  { t: "Para Moreno, la espontaneidad es responder de forma nueva a una situación conocida, o de forma adecuada a una situación nueva.", r: "b", e: "Verdad. Esa es su definición de espontaneidad, que consideraba la clave de la salud." },
  { t: "El psicodrama se hace siempre a solas, sin director ni grupo.", r: "a", e: "Mito. El psicodrama se practica en grupo, con un director formado. Este laboratorio solo adapta algunas técnicas para hacerlas a solas." },
  { t: "En psicodrama, el doble se pone detrás del protagonista y dice lo que este siente pero calla.", r: "b", e: "Verdad. Esa es la técnica del doble. A solas, podés escribir lo que tu doble diría en una conversación difícil." },
  { t: "Invertir los roles significa ponerse en el lugar del otro, literalmente, y hablar desde su rol.", r: "b", e: "Verdad. Es la técnica central de Moreno: cambiás de silla y respondés como la otra persona para ver lo que antes no veías." },
  { t: "Está bien usar estos ejercicios a solas para revivir situaciones traumáticas.", r: "a", e: "Mito. Actuar una escena puede despertar emociones más intensas que hablar de ella. En psicodrama siempre hay un director formado que cuida el proceso, y estos ejercicios no son para revivir traumas a solas." }
  ]);

  LAB.quiz("relaciones-poder-mitos", [
  { t: "Para Adler, el sentimiento comunitario es algo fijo que se tiene o no se tiene.", r: "a", e: "Mito. Adler lo describió como algo que se puede cultivar con actos concretos, como un gesto chico hacia otra persona." },
  { t: "Horney describió que un ideal de perfección puede volverse exigente y aumentar la distancia con el yo real.", r: "b", e: "Verdad. Cuando el ideal se vuelve una exigencia, la persona vive en tensión. Un puente posible es aceptar lo real y elegir un paso." },
  { t: "El yo ideal siempre es dañino y conviene eliminarlo.", r: "a", e: "Mito. El yo ideal sirve cuando orienta. Se vuelve una tiranía cuando no deja lugar al yo real." },
  { t: "Según Sullivan, el yo bueno surge de la aprobación y el yo malo surge del castigo.", r: "b", e: "Verdad. Y el no-yo es lo que se niega o se disocia. Son «mí» que se forman con la mirada de los otros." },
  { t: "Los «mí» que describió Sullivan son verdades fijas sobre quiénes somos.", r: "a", e: "Mito. Reconocerlos permite verlos como aprendidos, no como verdades fijas." },
  { t: "Hacer explícito lo que esperamos del otro y pedirlo con claridad reduce la ansiedad interpersonal.", r: "b", e: "Verdad. Esperar sin decir nada deja la angustia en nosotros. Pedir abre una respuesta posible, aunque no siempre sea la que queremos." }
  ]);

  LAB.quiz("respiraciones-mitos", [
  { t: "Cambiar la respiración puede cambiar algo de lo que sentimos.", r: "b", e: "Verdad. El camino también funciona al revés: así como cada emoción tiene su forma de respirar, cambiar la respiración puede modificar algo de lo que sentimos." },
  { t: "Las respiraciones rápidas tienden a calmar y las exhalaciones largas tienden a activar.", r: "a", e: "Mito. Es al revés: las exhalaciones largas tienden a calmar y las respiraciones rápidas tienden a activar." },
  { t: "La respiración de fuego (kapalabhati) sirve para calmar la ansiedad.", r: "a", e: "Mito. Es una técnica activadora: sube la energía y el estado de alerta, y en una persona ansiosa puede aumentar las sensaciones de alarma." },
  { t: "El suspiro fisiológico es lo que el cuerpo hace solo cuando suspira o después de llorar.", r: "b", e: "Verdad. Son dos inhalaciones seguidas por la nariz y una exhalación larga por la boca. Se usa cuando necesitás bajar rápido la tensión." },
  { t: "Si te mareás o te falta el aire mientras practicás, lo mejor es forzar la técnica un poco más.", r: "a", e: "Mito. Mareo, hormigueo o ahogo son señales de que estás respirando de más: frená y volvé a tu ritmo natural." },
  { t: "En un ataque de pánico, lo que más ayuda son las exhalaciones largas, no las retenciones.", r: "b", e: "Verdad. Con asma, enfermedades respiratorias o cardíacas, o embarazo, conviene consultar al médico antes de practicar retenciones o respiraciones rápidas." }
  ]);

  LAB.quiz("seneca-mitos", [
  { t: "Para Séneca, la ira empieza con una impresión y se alimenta del juicio.", r: "b", e: "Verdad. En De ira la describe como una pasión que se alimenta del juicio, y por eso aconseja esperar, pensar y preguntarse qué bien busca." },
  { t: "Séneca aconsejaba responder a la ofensa lo más rápido posible, para no acumular enojo.", r: "a", e: "Mito. Su consejo era esperar antes de responder y usar ese espacio para preguntarse qué busca la ira y si ese bien vale la pena." },
  { t: "Séneca advirtió que la multitud contagia vicios y opiniones con facilidad.", r: "b", e: "Verdad. Recomendaba elegir pocas compañías buenas. La multitud no decide por nosotros, pero contagia." },
  { t: "Consolar a alguien es minimizar su dolor.", r: "a", e: "Mito. Consolar no es minimizar: es ayudar a ver lo que depende de la persona y lo que no, sin negar el dolor." },
  { t: "Séneca escribió cartas a Lucilio para ordenar sus ideas y acompañarlo.", r: "b", e: "Verdad. Escribirle a alguien querido es también una forma de pensar en voz alta." },
  { t: "Estos ejercicios alcanzan para trabajar una ira que pone en riesgo a otras personas.", r: "a", e: "Mito. Si la ira es intensa o pone en riesgo a otros, no se trabaja sola: hay que pedir acompañamiento. Si hay violencia, podés llamar al 144 o al 911." }
  ]);

  LAB.quiz("sombra-mitos", [
  { t: "La sombra es todo lo malo que hay en vos.", r: "a", e: "Mito. Jung llamó sombra a lo que no aceptamos de nosotros mismos, y no es mala: es lo que todavía no integraste." },
  { t: "Lo que más nos irrita en otros puede ser una pista de una proyección.", r: "b", e: "Verdad. Un exceso de irritación sugiere que algo tuyo también está en juego, aunque eso no significa que el otro no tenga nada que ver." },
  { t: "La sombra guarda solo lo que rechazamos, nunca capacidades propias.", r: "a", e: "Mito. También guarda capacidades que no nos animamos a vivir. Los autores junguianos la llaman a veces «sombra dorada» y aparece en la admiración desmedida." },
  { t: "Las ocho figuras de este laboratorio son una tipología científica.", r: "a", e: "Mito. No son una tipología científica ni un test: son espejos para pensar qué historias se repiten en tu vida." },
  { t: "Cada arquetipo tiene un don y una sombra.", r: "b", e: "Verdad. Por ejemplo, el cuidador tiene el don de la generosidad y la sombra de darse hasta vaciarse." },
  { t: "Cuanto más rígida es la máscara que mostramos, más grande es la sombra.", r: "b", e: "Verdad. La persona es la máscara que mostramos al mundo y la sombra es lo que queda del otro lado. Estos ejercicios son una puerta de entrada, no un diagnóstico." }
  ]);

  LAB.quiz("transacciones-mitos", [
  { t: "Según Berne, hablamos desde tres estados del yo: padre, adulto y niño.", r: "b", e: "Verdad. Son formas de estar en una conversación, no personas distintas." },
  { t: "El estado adulto es el que no siente nada y evalúa con frialdad.", r: "a", e: "Mito. El adulto evalúa lo que pasa aquí y ahora: qué información tenés y qué pedís. Las emociones corresponden más al niño, y todos los estados forman parte de nosotros." },
  { t: "Una transacción cruzada es la que responde desde otro estado del yo, y suele cortar la comunicación.", r: "b", e: "Verdad. En la paralela, la respuesta continúa en el mismo estado y la comunicación fluye." },
  { t: "Para Berne, un juego es una conversación divertida entre dos personas.", r: "a", e: "Mito. Berne llamó juegos a secuencias de transacciones que se repiten, tienen un mensaje oculto y terminan en un resultado conocido, como sentirse herido." },
  { t: "Cambiar una sola respuesta, desde el adulto, puede cortar un juego que se repite.", r: "b", e: "Verdad. Reconocer el juego es el primer paso para salir de él." },
  { t: "Laura Perls trabajó la idea de vivir en la frontera del contacto con el otro, sin perderse en ninguno de los dos lados.", r: "b", e: "Verdad. Su obra póstuma se titula Viviendo en los límites. Estas prácticas son para tus conversaciones, sin analizar al otro." }
  ]);

  LAB.quiz("virtudes-mitos", [
  { t: "Para Aristóteles, la virtud es una regla que se obedece.", r: "a", e: "Mito. Aristóteles la pensaba como una manera de ser que se forma con la práctica." },
  { t: "Cada virtud está en un término medio entre dos extremos, como la valentía entre la cobardía y la temeridad.", r: "b", e: "Verdad. El medio se busca con la razón y según el contexto." },
  { t: "El término medio es siempre la mitad exacta entre los dos extremos.", r: "a", e: "Mito. La virtud no es el extremo ni la mitad mecánica: es el punto que la razón ubica según la situación." },
  { t: "Nos hacemos justos practicando la justicia y valientes practicando la valentía.", r: "b", e: "Verdad. La virtud es un hábito que se forma con actos repetidos: se practica, no solo se piensa." },
  { t: "Para corregir un exceso conviene irse al extremo opuesto.", r: "a", e: "Mito. Reconocer hacia qué lado tendemos ayuda a corregir la dirección sin irnos al otro extremo." },
  { t: "La eudaimonía, o buen vivir, se alcanza en una actividad acorde con la virtud que vale por sí misma.", r: "b", e: "Verdad. Buscar esas actividades, y no solo los resultados, es parte de la vida buena. Y si hay conductas que te dañan, un ejercicio no alcanza: pedí ayuda profesional." }
  ]);

  LAB.quiz("amor-arte-mitos", [
  { t: "Para Fromm, el amor es algo que nos pasa y no requiere práctica.", r: "a", e: "Mito. Fromm propuso que el amor exige conocimiento, esfuerzo y práctica, como cualquier arte." },
  { t: "Según Fromm, el cuidado es un interés activo por el crecimiento de la otra persona.", r: "b", e: "Verdad. No es solo sentir ternura: es hacer algo concreto para que la otra persona florezca." },
  { t: "La responsabilidad, para Fromm, es una obligación impuesta desde afuera.", r: "a", e: "Mito. Es responder voluntariamente a las necesidades del otro. Nace de elegir estar presente, y es distinta del deber." },
  { t: "Sin respeto, la responsabilidad puede degenerar en control o explotación.", r: "b", e: "Verdad. Fromm llamó respeto a ver al otro tal como es, sin usarlo para nuestros fines." },
  { t: "Para conocer de verdad a alguien alcanza con suponer lo que piensa.", r: "a", e: "Mito. Suponer es fácil y empobrece el vínculo. El conocimiento se practica con preguntas abiertas y escucha." },
  { t: "Si en el vínculo hay control, celos extremos o miedo, no es un tema de ejercicios de amor sino de seguridad.", r: "b", e: "Verdad. Si hay control del celular, del dinero o de las salidas, gritos, amenazas o violencia, podés llamar al 144 (violencia de género, las 24 horas) o al 911." }
  ]);

  LAB.quiz("cuerpo-vivido-mitos", [
  { t: "Merleau-Ponty usó la experiencia de una mano que toca a la otra para mostrar que el cuerpo es a la vez sujeto y objeto.", r: "b", e: "Verdad. La mano que toca puede ser tocada, y esa reversibilidad es lo que llamó cuerpo vivido." },
  { t: "Saber dónde está tu mano sin mirarla requiere pensarlo con cuidado.", r: "a", e: "Mito. El esquema corporal es un saber práctico que no pasa por el pensamiento: sabemos dónde están nuestras manos sin verlas." },
  { t: "Para Spinoza, la alegría aumenta nuestra potencia de actuar y la tristeza la disminuye.", r: "b", e: "Verdad. Junto con el deseo, son los tres afectos básicos que describió." },
  { t: "Entender las causas de un afecto no cambia nada en cómo nos domina.", r: "a", e: "Mito. Para Spinoza, un afecto que se entiende deja de dominarnos del mismo modo: entender las causas devuelve parte del poder de actuar." },
  { t: "Los reflejos son rápidos y no se pueden evitar del todo, pero queda un espacio chico para elegir qué hacer con ellos.", r: "b", e: "Verdad. Practicar ese espacio, con una respiración lenta, cambia la respuesta." },
  { t: "Si una práctica te incomoda, tenés que seguir hasta el final.", r: "a", e: "Mito. Las prácticas son cortas y, si algo te incomoda, podés cambiar de práctica sin problema." }
  ]);

  LAB.quiz("encuentro-mitos", [
  { t: "Buber distinguió la relación Yo-Tú, donde el otro aparece entero, de la relación Yo-Ello, donde el otro se usa o se conoce.", r: "b", e: "Verdad. La vida necesita las dos, pero solo la primera es encuentro." },
  { t: "Según Buber, la relación Yo-Ello es mala y hay que evitarla siempre.", r: "a", e: "Mito. La vida necesita las dos relaciones. Lo que ocurre es que solo la Yo-Tú es encuentro." },
  { t: "Para Hegel, necesitamos ser reconocidos por otra conciencia: necesitamos sentirnos vistos.", r: "b", e: "Verdad. Cuando esa necesidad no se cubre, aparecen la lucha, el enojo o el retraimiento." },
  { t: "Para Hegel, ante dos posiciones opuestas hay que elegir una y descartar la otra.", r: "a", e: "Mito. De la tensión surge algo que conserva y transforma a las dos. Aceptar y cambiar no son posiciones enemigas." },
  { t: "Pedir con claridad lo que necesitás para sentirte reconocido también es un paso.", r: "b", e: "Verdad. A veces esa necesidad se puede pedir, o se puede buscar a alguien que te reconozca." },
  { t: "Escuchar de verdad es ir preparando la respuesta mientras el otro habla.", r: "a", e: "Mito. Escuchar exige soltar la respuesta preparada. Cuando aparece la distracción, volver a escuchar es la práctica." }
  ]);

  LAB.quiz("estoico-mitos", [
  { t: "El estoicismo pide dejar de sentir.", r: "a", e: "Mito. No pide dejar de sentir: pide revisar los juicios que nos hacen sufrir." },
  { t: "Epicteto distinguió lo que está en nuestro poder, como los juicios, deseos y acciones, de lo que no, como el cuerpo, la reputación o lo que hacen los demás.", r: "b", e: "Verdad. Gran parte del malestar viene de querer controlar lo segundo." },
  { t: "Epicteto fue un emperador romano.", r: "a", e: "Mito. Epicteto fue esclavo y después maestro de filosofía. Sus enseñanzas las reunió Arriano en el Enquiridión." },
  { t: "Imaginar de antemano las dificultades posibles ayuda a no sorprendernos tanto cuando llegan.", r: "b", e: "Verdad. Es la premeditación de los males: pensar qué haríamos reduce la sorpresa y la angustia." },
  { t: "El examen nocturno consiste en castigarse por lo que se hizo mal.", r: "a", e: "Mito. Se revisa lo que hicimos bien, lo que hicimos mal y lo que dejamos de hacer, con honestidad y sin castigo, para aprender." },
  { t: "Para Epicteto, lo que nos perturba no son los hechos sino las opiniones que tenemos sobre ellos.", r: "b", e: "Verdad. Por eso lo que otros piensan de nosotros es un hecho ajeno, mientras que nuestro juicio sobre nosotros sí podemos revisarlo." }
  ]);

  LAB.quiz("logoterapia-trago-mitos", [
  { t: "El optimismo trágico consiste en exigirse ser feliz pase lo que pase.", r: "a", e: "Mito. Frankl distingue el optimismo trágico del mandato cultural de «ser feliz»: no niega el dolor ni exige felicidad." },
  { t: "La tríada trágica que describe Frankl es el dolor, la culpa y la muerte.", r: "b", e: "Verdad. Su respuesta es que cada uno puede transformarse en algo con sentido." },
  { t: "Frankl proponía buscar el sufrimiento porque es bueno en sí mismo.", r: "a", e: "Mito. No significa que el sufrimiento sea bueno ni que haya que buscarlo: si se puede evitar, lo sensato es evitarlo. Se trata de lo que no se puede evitar." },
  { t: "Para Frankl, la culpa puede ser el punto de partida para cambiar.", r: "b", e: "Verdad. Es la prueba de que somos libres y responsables. La pregunta pasa a ser «¿en quién me quiero convertir a partir de esto?»." },
  { t: "Para Frankl, lo vivido se pierde con el tiempo.", r: "a", e: "Mito. Frankl usaba la imagen del granero: lo que hicimos, amamos y sufrimos con valentía queda guardado en el pasado y nadie puede sacarlo." },
  { t: "Frankl pensaba que la transitoriedad de la vida es un incentivo para actuar con responsabilidad.", r: "b", e: "Verdad. Justamente porque el tiempo es limitado, cada momento pide una respuesta. Y si el sufrimiento es muy intenso, primero hace falta alivio y compañía." }
  ]);
  LAB.quiz("meditaciones-del-corazon-mitos", [
  { t: "Para practicar el amor bondadoso tenés que sentir algo especial mientras repetís las frases.", r: "a", e: "El laboratorio lo dice así: no hace falta sentir nada especial, porque lo que se cultiva es la intención." },
  { t: "En los textos budistas, las cuatro moradas sublimes son disposiciones que se entrenan con la práctica.", r: "b", e: "No son sentimientos que aparecen solos: el amor bondadoso, la compasión, la alegría por el bien ajeno y la ecuanimidad se cultivan." },
  { t: "La ecuanimidad es lo mismo que la indiferencia: «me da igual».", r: "a", e: "La indiferencia es justamente su enemigo cercano, algo que se le parece pero no lo es. La ecuanimidad sostiene el afecto sin dejarse arrastrar por los cambios." },
  { t: "Según Buddhaghosa, los enemigos cercanos son los más traicioneros porque se viven como virtudes.", r: "b", e: "Por ejemplo, la lástima puede confundirse con la compasión, y el apego con el amor bondadoso." },
  { t: "Cuando sentís envidia, la alegría empática sirve para taparla y no pensar más en eso.", r: "a", e: "El laboratorio propone lo contrario: no taparla, sino escuchar qué te muestra y no quedarte atrapado en ella." },
  { t: "Tania Singer y Olga Klimecki distinguieron el malestar empático, que desgasta, de la compasión, que se vive con calidez y protege a quien cuida.", r: "b", e: "Es una de las razones por las que la compasión con ecuanimidad se propone para quienes cuidan." }
  ]);

  LAB.quiz("mi-mapa-de-vinculos-mitos", [
  { t: "Este mapa te dice si un vínculo es «sano» o «tóxico».", r: "a", e: "El laboratorio aclara que no es una evaluación ni un test de relaciones sanas o tóxicas: dibuja lo que vos marcás." },
  { t: "El mapa admite vínculos pasados y personas que ya no están.", r: "b", e: "Se apoya en la idea del convoy de Kahn y Antonucci: los vínculos cercanos acompañan a lo largo de la vida y cambian de composición con el tiempo." },
  { t: "Si alguien vive lejos y casi no hablan, entonces no puede ser un vínculo central.", r: "a", e: "Cercanía emocional, frecuencia de contacto, confianza, intimidad y distancia física son dimensiones diferentes. Alguien puede vivir lejos y ser central." },
  { t: "El genograma y el mapa de la red social son herramientas distintas, y por eso el laboratorio las mantiene en dos capas.", r: "b", e: "Una persona puede ser central en tu historia familiar y no en tu vida actual, o al revés." },
  { t: "Según la perspectiva gestáltica del laboratorio, retirarse de un vínculo es siempre una forma de rechazo.", r: "a", e: "Contacto y retirada forman parte de un mismo ritmo. Retirarse no es rechazar: también es una manera de regular el encuentro." },
  { t: "En una relación valiosa no siempre se intercambia lo mismo ni al mismo tiempo.", r: "b", e: "Por eso la estación de reciprocidad no es una cuenta: un vínculo puede ser valioso aunque algo no circule de manera pareja." }
  ]);

  LAB.quiz("mito-personal-mitos", [
  { t: "Mirar tu vida como un viaje del héroe es convertirte en el protagonista de una película.", r: "a", e: "El laboratorio lo aclara: mirarla así no la vuelve ficción, ayuda a encontrarle un sentido." },
  { t: "Joseph Campbell describió la estructura del monomito en tres movimientos: la partida, la iniciación y el regreso.", r: "b", e: "Es la base del ejercicio del viaje del héroe de este laboratorio." },
  { t: "Para completar el viaje del héroe tenés que haberlo terminado y saber cómo sale.", r: "a", e: "Si estás en medio del viaje, está bien dejar en blanco lo que no llegó. A veces lo más honesto es reconocer que estamos en el bosque." },
  { t: "Jung se preguntó una vez, en una época de crisis, cuál era el mito que vivía, y descubrió que no lo sabía.", r: "b", e: "La pregunta «¿cuál es el mito que vivo?» es el punto de partida de este laboratorio." },
  { t: "Perséfone es la figura de los descensos involuntarios, como un duelo o una crisis, de los que también se vuelve.", r: "b", e: "Vive parte del año abajo y parte arriba. La pregunta que propone el laboratorio es qué estás aprendiendo «abajo» que no hubieras aprendido arriba." },
  { t: "Hay que recorrer sí o sí los capítulos más dolorosos de tu historia para que el ejercicio sirva.", r: "a", e: "No hace falta ir a los capítulos más difíciles si hoy no es el momento. Si algo te pesa, es un buen tema para trabajar en terapia." }
  ]);

  LAB.quiz("narrativa-testigos-mitos", [
  { t: "En una ceremonia de definición, los testigos aplauden y aconsejan a la persona.", r: "a", e: "Los testigos no aplauden, no aconsejan ni interpretan: responden cuatro preguntas, en orden." },
  { t: "Las cuatro preguntas del testigo son la expresión, la imagen, la resonancia y el transporte.", r: "b", e: "Primero se nombra algo concreto que se escuchó, y al final se dice a dónde lleva al testigo haberlo escuchado." },
  { t: "Al hablar de la resonancia, el testigo cuenta qué le pasó a él con lo que escuchó, no cómo es la vida del otro.", r: "b", e: "El testigo habla de su propia experiencia, no de la de la persona que contó su historia." },
  { t: "Cualquier persona sirve como testigo de tu historia, aunque juzgue o minimice.", r: "a", e: "El laboratorio advierte que un testigo que juzga, aconseja o minimiza puede lastimar. Conviene elegir con cuidado a quién mostrarle tu historia." },
  { t: "Epston observó que una carta después de una sesión podía valer, para muchas personas, tanto como varias sesiones.", r: "b", e: "Lo escrito se puede releer, compartir y no se lo lleva el olvido." },
  { t: "Los certificados son solo un juego para chicos y no cambian nada.", r: "a", e: "Puede parecer un juego, pero hace visible y compartible un cambio, como el «certificado de domador de miedos»." }
  ]);

  LAB.quiz("narrativo-mitos", [
  { t: "Según la terapia narrativa, la persona es el problema.", r: "a", e: "Una de las ideas centrales de White y Epston es que la persona no es el problema: el problema es el problema." },
  { t: "Externalizar el problema, ponerle un nombre y mirar cómo opera, abre espacio para elegir otra relación con él.", r: "b", e: "Por ejemplo, en lugar de «soy ansioso», «la Ansiedad aparece y me dice cosas»." },
  { t: "Externalizar significa minimizar lo que te pasa, incluso si hay violencia.", r: "a", e: "Externalizar no es minimizar: si el problema es una violencia que alguien ejerce sobre vos, la prioridad es tu seguridad." },
  { t: "Los acontecimientos extraordinarios son momentos, aunque sean chiquitos, en que el problema no se salió con la suya.", r: "b", e: "La historia dominante suele olvidarlos, y por eso son la semilla de otra historia." },
  { t: "La historia alternativa se inventa de cero, sin relación con lo que ya pasó.", r: "a", e: "Se arma con las excepciones, los valores y lo que la historia dominante deja afuera." },
  { t: "El árbol de la vida habla de la propia vida desde los recursos, no desde el problema.", r: "b", e: "Fue creado por Ncazelo Ncube y David Denborough. Las «tormentas» se trabajan después de reconocer las fortalezas, y conviene hacerlo acompañado." }
  ]);

  LAB.quiz("psicologia-positiva-emociones-mitos", [
  { t: "Las emociones positivas no sirven para nada, solo las negativas tienen una función.", r: "a", e: "Según la teoría de ampliar y construir de Barbara Fredrickson, amplían lo que podemos pensar y hacer y construyen recursos duraderos." },
  { t: "En «Tres cosas buenas», preguntarse por qué pasó cada cosa es una parte clave del ejercicio.", r: "b", e: "La pregunta por el porqué lleva a notar qué parte tuviste vos, o quién te ayudó." },
  { t: "Las tres cosas buenas tienen que ser extraordinarias para que el ejercicio funcione.", r: "a", e: "Pueden ser cosas chicas: un mensaje, una comida rica, un rato de sol." },
  { t: "Según Bryant y Veroff, se puede saborear el presente, el pasado y el futuro.", r: "b", e: "Saborear es la capacidad de notar, apreciar y prolongar las experiencias positivas." },
  { t: "Para que el ejercicio de saborear funcione, tenés que forzarte a sentir alegría aunque no la sientas.", r: "a", e: "El laboratorio dice lo contrario: no se trata de sentir algo que no sentís, sino de notar lo que ya está." },
  { t: "Si hace semanas que no encontrás nada bueno en tus días, puede ser una señal de depresión y conviene hablarlo con un profesional.", r: "b", e: "Y no es tu culpa. El laboratorio sugiere consultar, no insistir solo con los ejercicios." }
  ]);

  LAB.quiz("psicologia-positiva-fortalezas-mitos", [
  { t: "Peterson y Seligman describieron 24 fortalezas del carácter agrupadas en seis virtudes.", r: "b", e: "Investigaciones posteriores sugieren que la agrupación en seis no es tan nítida, pero las 24 fortalezas siguen siendo una herramienta útil." },
  { t: "Reconocer una fortaleza es lo mismo que creérsela, y por eso conviene la falsa modestia.", r: "a", e: "El laboratorio propone lo contrario: reconocer una fortaleza no es creérsela." },
  { t: "Las fortalezas distintivas son las que sentís como propias: te salen con naturalidad y te dan energía en lugar de cansarte.", r: "b", e: "Si dudás, podés pensar qué diría alguien que te conoce bien." },
  { t: "Según Csikszentmihalyi, el fluir aparece cuando la tarea es lo más fácil posible.", r: "a", e: "Aparece cuando el desafío y tu habilidad están parejos y altos. Si es muy fácil, aparece el aburrimiento; si te supera, la ansiedad." },
  { t: "El ejercicio de «mi mejor yo posible» de Laura King es una fantasía sin límites.", r: "a", e: "La palabra clave es «realista»: es una imagen de hacia dónde querés ir, que ayuda a ordenar las metas." },
  { t: "Las fortalezas también tienen excesos: la perseverancia puede volverse terquedad.", r: "b", e: "Y la amabilidad puede volverse incapacidad de decir que no." }
  ]);

  LAB.quiz("recorrido-mindfulness-mitos", [
  { t: "Kabat-Zinn definía mindfulness como prestar atención a propósito, en el momento presente y sin juzgar.", r: "b", e: "Es la definición con la que arranca el recorrido." },
  { t: "Con la técnica correcta alcanza: la actitud con que practicás no importa.", r: "a", e: "Kabat-Zinn insistía en que la técnica no alcanza: lo que transforma es la actitud con que se practica." },
  { t: "Aceptación significa resignarse a que las cosas no cambien.", r: "a", e: "No es resignación: es ver las cosas como son en este momento, y es el punto de partida de cualquier cambio." },
  { t: "Cuanto más te esforzás por relajarte, menos lo lográs.", r: "b", e: "Es la paradoja de la actitud de no esforzarse: en lugar de «tengo que calmarme», probá «estoy notando cómo estoy»." },
  { t: "El mindfulness ayuda a todas las personas de la misma forma.", r: "a", e: "Ayuda a muchas, pero no a todas igual. Con historias de trauma, disociación o una crisis intensa, quedarse quieto observando puede aumentar el malestar." },
  { t: "Si quedarte quieto te hace mal, podés elegir prácticas con los ojos abiertos, en movimiento o más breves.", r: "b", e: "Y conviene consultarlo con un profesional." }
  ]);

  LAB.quiz("respirar-volver-al-presente-mitos", [
  { t: "Una respiración «mejor» sirve para todas las personas, y hay que sostener el aire aunque incomode.", r: "a", e: "Ninguna técnica es obligatoria ni mejor. Si una pausa incomoda, se pone en cero." },
  { t: "La respiración es una de las pocas funciones del cuerpo que ocurre sola y que, a la vez, podemos modular.", r: "b", e: "Por eso puede ser un puente para volver al presente." },
  { t: "La respiración 4-7-8 tiene mucha investigación propia que la respalda.", r: "a", e: "Fue difundida por el médico Andrew Weil y tiene poca investigación propia. La retención larga se puede reducir o quitar." },
  { t: "Una exhalación algo más larga que la inspiración, sin forzar el aire, es para muchas personas una forma cómoda de bajar el ritmo.", r: "b", e: "Es la idea de la exhalación prolongada: inspirar cuatro y exhalar seis, sin pausas." },
  { t: "Respirar de determinada manera cura la ansiedad, el pánico y el insomnio.", r: "a", e: "Puede ser una herramienta de autorregulación útil, pero no es una cura ni reemplaza un tratamiento psicológico o médico." },
  { t: "En algunas personas, por ejemplo con ataques de pánico, prestar atención a la respiración puede aumentar el malestar.", r: "b", e: "En ese caso conviene elegir otra vía para volver al presente, como llevar la atención a los pies o a los sonidos, y consultarlo." }
  ]);

  LAB.quiz("rueda-de-las-emociones-mitos", [
  { t: "La rueda te dice qué sentís «en realidad».", r: "a", e: "Es una herramienta para explorar y poner palabras, no un test: no diagnostica ni dice qué sentís en realidad." },
  { t: "El modelo de Plutchik organiza ocho emociones primarias en pares opuestos, con tres intensidades cada una.", r: "b", e: "Además, entre dos colores vecinos aparece la combinación que propone el modelo." },
  { t: "Las palabras y los colores de la rueda son una clasificación universal de las emociones.", r: "a", e: "Provienen de un modelo teórico, el de Robert Plutchik, y no de una clasificación universal." },
  { t: "James Russell propone ubicar lo que sentís según cuán agradable o desagradable es y cuánta activación trae.", r: "b", e: "Es el plano del modelo circumplejo: no pregunta qué emoción es, sino cómo se siente." },
  { t: "Hace falta poder nombrar la emoción para empezar a explorarla.", r: "a", e: "A veces el cuerpo está muy activado y todavía no sabemos cómo nombrar lo que pasa. Por eso existe el plano de la estación 2, y en el recorrido podés elegir «No sé cómo nombrarlo»." },
  { t: "Podés sentir una emoción y, al mismo tiempo, elegir qué hacer con ella.", r: "b", e: "Es una de las ideas del paso 7 del recorrido guiado." }
  ]);

  LAB.quiz("sistemico-mitos", [
  { t: "Mirar el sistema familiar sirve para encontrar al culpable de lo que te pasa.", r: "a", e: "El laboratorio busca patrones, no responsables: mirar el sistema ayuda a entender lo que nos pasa." },
  { t: "La terapia sistémica mira los problemas en su contexto, en los patrones de relación, y no solo «adentro» de una persona.", r: "b", e: "Nació a mediados del siglo XX con autores como Bateson, Satir, Minuchin y la escuela de Milán." },
  { t: "En una discusión que se repite, hay un principio claro y un único culpable.", r: "a", e: "En los sistemas, las conductas se alimentan entre sí en círculos: no hay un principio claro ni un único culpable." },
  { t: "Según Minuchin, los límites de una familia pueden ser difusos, claros o rígidos, y ninguna familia es pura.", r: "b", e: "Suelen combinarse. Los claros tienen intercambio y también privacidad." },
  { t: "Una familia con límites rígidos es la que más se cuida, porque cada uno resuelve solo.", r: "a", e: "Los límites rígidos significan mucha distancia: se habla poco de lo que pasa y cuesta pedir apoyo. Los claros combinan cercanía y autonomía." },
  { t: "Las familias transmiten mandatos, a veces explícitos y a veces silenciosos, como «de eso no se habla».", r: "b", e: "Boszormenyi-Nagy habló además de lealtades invisibles: compromisos inconscientes con la familia que pueden pesar en la vida de cada uno." }
  ]);
  LAB.quiz("act-comprometido-mitos", [
  { t: "Abrirse a lo que duele y observar los pensamientos son un fin en sí mismos.", r: "a", e: "Están al servicio del tercer pilar: liberan energía para hacer lo que importa, que es el pilar comprometido." },
  { t: "Comprometerse con los valores significa exigirse más.", r: "a", e: "Si ya vivís agotado de tanto «tener que», quizás el valor que hoy pide lugar es el cuidado de vos mismo." },
  { t: "En la metáfora del colectivo, la alternativa a discutir con los pasajeros es dejarlos viajar, aunque griten, y seguir manejando hacia donde elegiste.", r: "b", e: "Si les hacés caso manejás adonde ellos quieren, y si parás a discutir no avanzás." },
  { t: "Para dar un paso hacia lo que te importa, primero tenés que sentirte listo y sin miedo.", r: "a", e: "La acción comprometida se hace con el malestar a bordo: no hace falta esperar a sentirse listo." },
  { t: "Un valor se vive en acciones concretas, y conviene empezar con un paso chico.", r: "b", e: "Un valor se vive en pasos concretos, no en grandes planes; la versión más chica también cuenta." },
  { t: "Si sentís que nada te importa, eso demuestra que no tenés valores.", r: "a", e: "Puede ser una señal de depresión más que de falta de valores, y conviene consultarlo." }
  ]);

  LAB.quiz("compasion-flujos-mitos", [
  { t: "Quien es muy compasivo con los demás lo es, seguramente, también consigo.", r: "a", e: "Muchas personas tienen un flujo muy desarrollado y otro bloqueado: son muy compasivas con otros y durísimas consigo." },
  { t: "Para algunas personas, la compasión no calma, sino que asusta.", r: "b", e: "Gilbert observó que la calidez puede activar el sistema de amenaza, sobre todo si el afecto vino mezclado con dolor." },
  { t: "Si la calidez de alguien te da tristeza, es que la práctica fracasó.", r: "a", e: "Esa tristeza es frecuente y puede ser el recuerdo de lo que faltó: señal de que algo se está abriendo." },
  { t: "Gilbert describe tres flujos de la compasión: hacia otros, desde otros y hacia uno mismo.", r: "b", e: "Son tres direcciones que no siempre fluyen igual." },
  { t: "Ser compasivo con uno mismo es ser débil o blando.", r: "a", e: "Es uno de los miedos a la compasión que Gilbert y sus colegas estudiaron. Nombrarlo ya lo afloja un poco." },
  { t: "El segundo flujo, recibir, suele ser el más difícil.", r: "b", e: "A muchas personas les cuesta dejarse ayudar, aunque puedan dar." }
  ]);

  LAB.quiz("compasion-sistemas-mitos", [
  { t: "Para Gilbert, la compasión es debilidad o lástima.", r: "a", e: "Es la sensibilidad al sufrimiento, propio y ajeno, junto con el compromiso de aliviarlo." },
  { t: "Gilbert propone tres sistemas de regulación emocional: amenaza, logro y calma.", r: "b", e: "Evolucionaron para funciones distintas, y muchos problemas aparecen cuando el de calma quedó poco desarrollado." },
  { t: "El sistema de amenaza es un defecto del cerebro que no sirve para nada.", r: "a", e: "Sirve para detectar peligros y protegernos. El problema aparece cuando domina." },
  { t: "Cuando el sistema de calma está débil, la única forma de sentirnos bien es lograr cosas o eliminar amenazas.", r: "b", e: "Por eso entrenar la calma ayuda a equilibrar los otros dos sistemas." },
  { t: "En la respiración de ritmo calmante hay que respirar «bien», de una forma perfecta.", r: "a", e: "No se trata de respirar bien, sino de encontrar un ritmo un poco más lento y suave que el habitual." },
  { t: "La imaginación activa sistemas del cuerpo como si lo imaginado estuviera pasando.", r: "b", e: "Por eso el lugar seguro sirve para entrenar el sistema de calma, aunque la imagen no sea nítida." }
  ]);

  LAB.quiz("adolescentes-mitos", [
  { t: "Sentir pérdida y confusión en la adolescencia es señal de que algo anda mal.", r: "a", e: "Aberastury y Knobel describieron tres duelos de la adolescencia, y es normal sentir pérdida y confusión." },
  { t: "Según Aberastury y Knobel, los tres duelos son por el cuerpo, la identidad y los padres de la infancia.", r: "b", e: "Nombrar cada despedida ayuda a entender el enojo, la tristeza o la confusión." },
  { t: "La identidad tiene que estar definida a esta edad.", r: "a", e: "Se construye probando cosas, equivocándose y volviendo a empezar." },
  { t: "Pedir ayuda es una forma de fallar.", r: "a", e: "Es una forma de cuidarte, y podés empezar con una persona de confianza y una frase simple." },
  { t: "Escuchar primero, sin interrumpir, muchas veces abre la conversación con un adolescente.", r: "b", e: "Escuchar sin corregir le da la sensación de ser entendido, y es más probable que vuelva a contar." },
  { t: "Como los adolescentes discuten los límites, no los necesitan.", r: "a", e: "Los necesitan aunque los discutan: pocos y claros funcionan mejor que muchos y cambiantes." }
  ]);

  LAB.quiz("aprendizaje-habito-mitos", [
  { t: "Un estímulo neutro puede volverse señal de una emoción si se asocia a algo que la produce.", r: "b", e: "Pávlov lo mostró con un sonido, y lo mismo pasa con olores, lugares u horas del día." },
  { t: "Un hábito nuevo se sostiene mejor empezando con un cambio grande y ambicioso.", r: "a", e: "Conviene empezar por un paso casi imposible de fallar, que dure menos de dos minutos." },
  { t: "Si la consecuencia de una conducta la refuerza, tiende a repetirse.", r: "b", e: "Por eso el análisis de la conducta mira lo que precede y lo que sigue." },
  { t: "La autoeficacia es una creencia fija con la que se nace.", r: "a", e: "Para Bandura se forma con experiencias propias, con ver a otros lograrlo, con palabras de aliento y con el estado del cuerpo." },
  { t: "Según William James, repetir una conducta no cambia lo fácil que resulta hacerla.", r: "a", e: "James describió que una conducta repetida se vuelve más fácil y automática." },
  { t: "Dividir una tarea en pasos chicos aporta evidencia para creer en uno mismo.", r: "b", e: "Cada paso logrado es una evidencia para la creencia en la propia capacidad." }
  ]);

  LAB.quiz("complejos-tipos-mitos", [
  { t: "Un complejo es un defecto que tienen solo algunas personas.", r: "a", e: "Un complejo no es un defecto: todos los tenemos." },
  { t: "Jung descubrió los complejos con un experimento de asociación de palabras en el hospital Burghölzli.", r: "b", e: "Notó que algunas palabras producían demoras, tropiezos u olvidos, detrás de los cuales había recuerdos con fuerte carga afectiva." },
  { t: "Una demora larga ante una palabra prueba que tenés un complejo.", r: "a", e: "Es solo una pista para explorar, no una conclusión." },
  { t: "Jung decía que a veces los complejos nos tienen a nosotros, y no al revés.", r: "b", e: "Se reconocen por la reacción desproporcionada y la sensación de que «algo se apoderó de mí»." },
  { t: "Los tipos psicológicos de Jung son casilleros en los que cada persona encaja.", r: "a", e: "Jung mismo advertía que los tipos no son casilleros sino orientaciones." },
  { t: "Bajo estrés, la función inferior suele aparecer de forma torpe o explosiva.", r: "b", e: "Pero también es una puerta hacia lo que falta desarrollar." }
  ]);

  LAB.quiz("creatividad-mitos", [
  { t: "Para ser creativo hace falta ser artista.", r: "a", e: "Hace falta acordarse de jugar, como cuando de chicos una caja podía ser un barco." },
  { t: "Winnicott decía que es jugando, y solo jugando, que podemos ser creativos y sentirnos vivos.", r: "b", e: "El garabato de Winnicott es un juego muy simple: uno hace un trazo y el otro lo convierte en dibujo." },
  { t: "En los usos imposibles de un objeto, lo importante es acertar la respuesta correcta.", r: "a", e: "No se trata de acertar, sino de abrir: Guilford miraba fluidez, flexibilidad y originalidad." },
  { t: "Las restricciones, aunque parezca raro, despiertan la creatividad.", r: "b", e: "Ponerse una regla extraña obliga a la cabeza a salir del camino de siempre." },
  { t: "Para escribir con creatividad hay que corregir cada frase mientras la escribís.", r: "a", e: "Escribir sin corregir es una forma de escucharse: conviene que la mano vaya más rápido que el juez interno." },
  { t: "Según el enfoque junguiano de esta estación, cada imagen tiene un significado fijo.", r: "a", e: "No hay significados fijos: vale lo que la imagen te despierta a vos." }
  ]);

  LAB.quiz("crisis-vitales-mitos", [
  { t: "Una crisis vital se resuelve «dando vuelta la página» o reinventándose en un fin de semana.", r: "a", e: "Es un momento en que lo anterior ya no sirve y lo nuevo todavía no tiene forma, y cada transición tiene su tiempo." },
  { t: "Bridges distinguía entre el cambio, que es externo, y la transición, que es interna y lleva tiempo.", r: "b", e: "El cambio puede ser rápido; la transición, no." },
  { t: "Para Bridges, toda transición empieza por un nuevo comienzo.", r: "a", e: "Empieza, paradójicamente, por un final, pasa por una zona neutral y recién después llega un nuevo comienzo." },
  { t: "Las tres fases de una transición se superponen en el tiempo.", r: "b", e: "No son etapas separadas: algo termina, aparece la zona neutral y algo empieza, a la vez." },
  { t: "Si el cambio fue elegido, no hay duelo.", r: "a", e: "Un final es un duelo aunque el cambio haya sido elegido." },
  { t: "El duelo migratorio es múltiple y suele volver en fechas o momentos inesperados.", r: "b", e: "Se cambia de lugar, de vínculos, de rutinas y a veces de idioma." }
  ]);

  LAB.quiz("duda-percepcion-mitos", [
  { t: "El ejercicio de Descartes consiste en dudar de todo.", r: "a", e: "Se trata de notar cuántas cosas damos por ciertas sin haberlas revisado." },
  { t: "Locke imaginó la mente como una tabla rasa: las ideas llegan por la sensación y por la reflexión.", r: "b", e: "Revisar el origen de una creencia ayuda a verla como algo aprendido." },
  { t: "La epojé de Husserl consiste en negar lo que sabemos.", r: "a", e: "Deja lo sabido en suspenso para mirar lo que aparece, y así describir con más precisión." },
  { t: "Si algo que das por cierto no tiene pruebas, conviene anotarlo como hipótesis y no como hecho.", r: "b", e: "Y averiguar en vez de suponer." },
  { t: "Una creencia sobre uno mismo es una verdad que siempre fue así.", r: "a", e: "Puede reescribirse como algo que aprendiste, no como lo que sos." },
  { t: "Según Locke, algunas ideas quedan unidas por costumbre o por azar y después aparecen juntas sin relación lógica.", r: "b", e: "La cadena de palabras hace visibles esos vínculos." }
  ]);

  LAB.quiz("escritura-expresiva-mitos", [
  { t: "La escritura expresiva es un diario donde hay que escribir bonito.", r: "a", e: "Es poner en palabras, sin censura, algo que te dolió o te sigue pesando." },
  { t: "Pennebaker encontró que estudiantes que escribieron así durante cuatro días consultaron menos al médico en los meses siguientes.", r: "b", e: "Los resultados posteriores fueron positivos, aunque modestos." },
  { t: "Mientras escribís, conviene corregir y releer cada párrafo.", r: "a", e: "La consigna es escribir sin parar, sin corregir y sin releer; si no sabés qué poner, repetí la última frase." },
  { t: "Es esperable sentirse un poco peor justo después de escribir.", r: "b", e: "Si te desborda, pará." },
  { t: "Se recomienda hacerlo sobre un trauma muy reciente o en medio de una crisis.", r: "a", e: "No se recomienda en esos casos, y conviene buscar acompañamiento." },
  { t: "A quienes más les servía la escritura eran quienes pasaban de contar a entender.", r: "b", e: "Usaban más palabras como «porque», «me doy cuenta» o «entiendo»." }
  ]);

  LAB.quiz("grupos-mitos", [
  { t: "Para Pichon-Rivière, la tarea explícita y la implícita de un grupo pueden no coincidir, y esa distancia suele explicar conflictos.", r: "b", e: "Nombrar la diferencia ayuda a trabajarla." },
  { t: "Lo que un grupo dice que hace es todo lo que hace.", r: "a", e: "Además de la tarea explícita hay una implícita: lo que el grupo hace en realidad." },
  { t: "Un grupo pasa por información, emoción y producción una sola vez y termina.", r: "a", e: "Estos momentos pueden repetirse dentro de una misma reunión." },
  { t: "Yalom llamó universalidad al alivio de descubrir que otros comparten lo que sentimos.", r: "b", e: "Escuchar que otros sintieron lo mismo reduce la sensación de anormalidad y de soledad." },
  { t: "Si alguien siente un malestar que no ve en otros, es que realmente es el único.", r: "a", e: "Muchas personas llegan al grupo creyendo que son las únicas, y descubren que no." },
  { t: "Si la emoción no se nombra, la producción del grupo suele trabarse.", r: "b", e: "Por eso observar el ciclo ayuda a entender por qué se traba un grupo." }
  ]);

  LAB.quiz("imaginacion-activa-mitos", [
  { t: "La imaginación activa es lo mismo que fantasear.", r: "a", e: "Dejás que aparezca una imagen propia y te relacionás con ella como si tuviera vida: la mirás, le hablás, la escuchás." },
  { t: "Jung consideraba la imaginación activa uno de los caminos más directos hacia el inconsciente.", r: "b", e: "La desarrolló a partir de su propia experiencia." },
  { t: "En la imaginación activa se trata de obedecer a lo que dice la imagen.", r: "a", e: "Es un encuentro entre dos: respondés desde vos, con tus valores y tus emociones." },
  { t: "Para empezar hay que poner la mente en blanco.", r: "a", e: "Alcanza con aquietarte y dejar pasar los pensamientos del día sin seguirlos." },
  { t: "Jung dibujó mandalas casi a diario durante una época difícil de su vida.", r: "b", e: "Vio en ellos una expresión espontánea del sí-mismo, y no hace falta saber dibujar." },
  { t: "Si la imagen te desborda, conviene seguir hasta terminar.", r: "a", e: "Conviene parar, volver al presente y, si hace falta, pedir acompañamiento." }
  ]);
  LAB.quiz("angustia-mitos", [
  { t: "La angustia y el miedo son lo mismo con otro nombre.", r: "a", e: "Kierkegaard distinguió el miedo, que tiene un objeto concreto, de la angustia, que no lo tiene. Reconocer la diferencia cambia la forma de atenderla." },
  { t: "Kierkegaard llamó a la angustia el vértigo de la libertad.", r: "b", e: "Aparece cuando se puede elegir de muchas maneras. Por eso mirar la decisión pendiente ayuda a usarla como señal." },
  { t: "Según Heidegger, la angustia vuelve más familiar el mundo que nos rodea.", r: "a", e: "Al revés: Heidegger describió que la angustia hace extraño el mundo y las cosas dejan de ser familiares." },
  { t: "Mirar con atención un objeto cotidiano puede ayudar a que vuelva a sentirse familiar.", r: "b", e: "Es el ejercicio de volver a lo cotidiano: un objeto mirado con atención devuelve el suelo que la angustia había movido." },
  { t: "Si la angustia es intensa, alcanza con hacer estos ejercicios por tu cuenta.", r: "a", e: "Ninguna de estas formas reemplaza una consulta cuando la angustia es intensa, no deja dormir o aparecen pensamientos de no querer vivir. Ahí conviene pedir ayuda." },
  { t: "Yalom subrayó que no conviene atravesar solo las preguntas sobre la muerte y la fragilidad de la vida.", r: "b", e: "En «Mirar al sol» escribió sobre eso, y sostenerse con otras personas es parte del trabajo de atravesar la angustia." },
  ]);

  LAB.quiz("libertad-mitos", [
  { t: "Para Sartre, la mala fe es culparse a uno mismo por todo lo que pasa.", r: "a", e: "La mala fe es el modo en que nos escondemos de nuestra propia libertad usando una identidad o una excusa. Y el ejercicio aclara que no se trata de culparse." },
  { t: "Para Sartre, la existencia precede a la esencia: primero estamos y después nos definimos con lo que hacemos.", r: "b", e: "No hay una naturaleza previa que decida quiénes somos. Por eso «soy así» puede reescribirse como «estoy siendo»." },
  { t: "Heidegger pensó al ser humano como una mente aislada que mira el mundo desde afuera.", r: "a", e: "Su idea del Dasein es la contraria: siempre estamos en el mundo, con otros y con las cosas." },
  { t: "La imagen de cómo nos mira el otro es nuestra, y se puede comprobar con preguntas.", r: "b", e: "Imaginar cómo nos ven es humano, pero muchas veces la imaginamos con más dureza de la que existe. Preguntar o notar ayuda a ponerla a prueba." },
  { t: "Para Kierkegaard, el paso de un estadio de la vida al siguiente es automático.", r: "a", e: "Cada estadio, el estético, el ético y el religioso, tiene su propio sentido, y el paso no siempre es automático. Por eso el ejercicio propone un paso sin apuro." },
  { t: "Una frase como «no tenía otra opción» puede ser cierta en parte y, aun así, servir para esconderse de elegir.", r: "b", e: "Son frases cómodas, y muchas veces ciertas en parte. La práctica sirve para descubrir qué parte de lo que hacemos sí podemos elegir." },
  ]);

  LAB.quiz("psique-imagen-mitos", [
  { t: "Según Hillman, una imagen que vuelve debe traducirse enseguida a una explicación.", r: "a", e: "Hillman sostuvo que las imágenes del alma no necesitan ser traducidas: piden ser vistas con atención. Conviene describirlas antes de interpretarlas." },
  { t: "Para Neumann, las posiciones de la conciencia no son una escala de valor.", r: "b", e: "Cada posición tiene su fuerza y sus riesgos. La pregunta es qué necesitamos hoy y qué nos falta mirar." },
  { t: "Según Neumann, la apertura es la mejor posición y las otras hay que dejarlas atrás.", r: "a", e: "Ninguna posición es mejor en sí misma: el orden, la inmersión y la apertura tienen fuerza y riesgos." },
  { t: "Para Hollis, la mitad de la vida empieza cuando algo que nos sostenía deja de hacerlo.", r: "b", e: "La segunda mitad de la vida pide preguntas distintas: qué dejar, qué sentido construir y qué parte de uno quedó postergada." },
  { t: "Según Woodman, la perfección es el camino más seguro hacia lo vivo.", r: "a", e: "En «Adicción a la perfección» describió cómo buscarla puede llevar a dejar de vivir en el cuerpo y en lo que sentimos. Lo imperfecto puede ser el camino hacia lo vivo." },
  { t: "Estos ejercicios sirven para acercarse a la propia psique, no para diagnosticarla.", r: "b", e: "Y si una imagen te angustia, el laboratorio sugiere dejarla y volver a la respiración. Este trabajo, en la terapia junguiana, se acompaña con tiempo." },
  ]);

  LAB.quiz("mentiras-cotidianas-mitos", [
  {"t": "Solo las personas deshonestas mienten todos los días.", "r": "a", "e": "DePaulo encontró que casi todos decimos pequeñas mentiras a diario."},
  {"t": "La mayoría de las mentiras cotidianas son pequeñas.", "r": "b", "e": "Sobre opiniones, sentimientos y planes."},
  {"t": "Para Bok, las mentiras piadosas son siempre inocentes.", "r": "a", "e": "Se acumulan y pueden erosionar la confianza."},
  {"t": "Los chicos empiezan a mentir alrededor de los 2 o 3 años.", "r": "b", "e": "Es parte del desarrollo de la teoría de la mente."},
  {"t": "Castigar con dureza las mentiras vuelve más honestos a los chicos.", "r": "a", "e": "Talwar encontró que los volvía mejores mentirosos."}
  ]);
  LAB.quiz("engano-manipulacion-mitos", [
  {"t": "La mayoría de las personas detecta mentiras con mucha precisión.", "r": "a", "e": "En promedio, alrededor del 54 %, apenas más que el azar."},
  {"t": "Desviar la mirada es una señal segura de mentira.", "r": "a", "e": "Es un mito: no hay un gesto que delate siempre."},
  {"t": "Creer por defecto lo que nos dicen es útil la mayoría de las veces.", "r": "b", "e": "Porque casi siempre la gente dice la verdad."},
  {"t": "Cualquier desacuerdo sobre lo que pasó es gaslighting.", "r": "a", "e": "El gaslighting es un patrón repetido para hacer dudar al otro."},
  {"t": "El maquiavelismo, el narcisismo y la psicopatía forman la tríada oscura.", "r": "b", "e": "La propusieron Paulhus y Williams en 2002."}
  ]);
  LAB.quiz("secretos-autoengano-mitos", [
  {"t": "Una persona promedio guarda unos 13 secretos.", "r": "b", "e": "Según el estudio de Slepian y colegas."},
  {"t": "Lo que más pesa de un secreto es ocultarlo en una conversación.", "r": "a", "e": "Pesa más volver a pensar en él a solas."},
  {"t": "Un poco de optimismo ilusorio puede proteger el ánimo.", "r": "b", "e": "Taylor y Brown lo llamaron ilusiones positivas."},
  {"t": "La mentira patológica es un diagnóstico oficial del DSM.", "r": "a", "e": "No figura como diagnóstico propio."},
  {"t": "Algunos primates engañan a otros para obtener comida.", "r": "b", "e": "Byrne y Whiten reunieron cientos de casos."}
  ]);
  LAB.quiz("tiempo-estira-mitos", [
  {"t": "El presente psicológico dura un instante sin duración.", "r": "a", "e": "Según Fraisse, dura unos pocos segundos."},
  {"t": "Cuando estamos absorbidos en algo, el tiempo parece pasar rápido.", "r": "b", "e": "La atención se va a la tarea y no al tiempo."},
  {"t": "Unas vacaciones con muchas novedades parecen cortas al recordarlas.", "r": "a", "e": "Parecen largas, porque dejaron muchos recuerdos."},
  {"t": "En el peligro, el cerebro percibe en cámara lenta.", "r": "a", "e": "Eagleman encontró que lo que cambia es el recuerdo."},
  {"t": "En la depresión, muchas personas sienten que el tiempo se arrastra.", "r": "b", "e": "Wittmann y Minkowski lo describieron."}
  ]);
  LAB.quiz("perspectiva-temporal-mitos", [
  {"t": "Lo más saludable es vivir solo en el presente.", "r": "a", "e": "Zimbardo propuso una perspectiva equilibrada."},
  {"t": "El presente fatalista se asocia con más malestar.", "r": "b", "e": "Sentir que nada depende de uno se asocia con depresión y ansiedad."},
  {"t": "Cambiar de idea cuando la tentación está cerca es solo falta de voluntad.", "r": "a", "e": "Ainslie lo explicó con el descuento hiperbólico."},
  {"t": "Comprometerse de antemano ayuda a resistir tentaciones.", "r": "b", "e": "Como Ulises atado al mástil."},
  {"t": "Minkowski describió la melancolía como un futuro que se cierra.", "r": "b", "e": "La persona no puede proyectarse hacia adelante."}
  ]);
  LAB.quiz("viaje-mental-mitos", [
  {"t": "Recordar el pasado e imaginar el futuro usan redes cerebrales muy distintas.", "r": "a", "e": "Usan una red muy parecida."},
  {"t": "La memoria guarda copias exactas de lo que vivimos.", "r": "a", "e": "Recombina piezas, por eso es imperfecta."},
  {"t": "La nostalgia es siempre una forma de tristeza dañina.", "r": "a", "e": "En general aumenta la conexión y el sentido."},
  {"t": "Pensamos en nuestro yo futuro de forma parecida a un desconocido.", "r": "b", "e": "Lo encontró Hershfield con neuroimágenes."},
  {"t": "El paciente K. C. perdió la memoria episódica y también le costaba imaginar el futuro.", "r": "b", "e": "Lo estudió Tulving."}
  ]);
  LAB.quiz("relacion-dinero-mitos", [
  {"t": "Más allá de cierto ingreso, el dinero deja de influir en el bienestar de todos.", "r": "a", "e": "La colaboración de 2023 encontró que para la mayoría sigue subiendo."},
  {"t": "Nos acostumbramos rápido a muchas mejoras materiales.", "r": "b", "e": "Es la cinta hedónica."},
  {"t": "Poner el dinero y la imagen en el centro se asocia con menos bienestar.", "r": "b", "e": "Lo encontró Tim Kasser."},
  {"t": "Las creencias sobre el dinero se aprenden solo de adultos.", "r": "a", "e": "Los guiones del dinero suelen venir de la infancia."},
  {"t": "Los ganadores de la lotería son mucho más felices años después.", "r": "a", "e": "El estudio de 1978 encontró menos diferencias de las esperadas."}
  ]);
  LAB.quiz("gastar-mejor-mitos", [
  {"t": "Las experiencias suelen dejar más felicidad que las cosas.", "r": "b", "e": "Van Boven y Gilovich, 2003."},
  {"t": "Gastar en otros hace más feliz que gastar en uno mismo.", "r": "b", "e": "Dunn, Aknin y Norton, 2008, aunque el efecto es modesto."},
  {"t": "Para que gastar en otros funcione hace falta mucho dinero.", "r": "a", "e": "Con 5 dólares el efecto fue parecido que con 20."},
  {"t": "Pagar por evitar tareas que no nos gustan se asocia con más bienestar.", "r": "b", "e": "Lo encontró Ashley Whillans."},
  {"t": "El consumo conspicuo es un invento de las redes sociales.", "r": "a", "e": "Veblen lo describió en 1899."}
  ]);
  LAB.quiz("compras-deudas-mitos", [
  {"t": "La compra compulsiva es un diagnóstico propio del DSM-5.", "r": "a", "e": "No figura como diagnóstico propio."},
  {"t": "Cerca del 5 % de los adultos tiene compra compulsiva.", "r": "b", "e": "Según un metaanálisis de 2016."},
  {"t": "Las deudas se asocian con más depresión y ansiedad.", "r": "b", "e": "Richardson y colegas, 2013."},
  {"t": "Evitar mirar las deudas ayuda a sentirse mejor a largo plazo.", "r": "a", "e": "Alivia un momento, pero aumenta el problema."},
  {"t": "La escasez ocupa la mente y deja menos espacio para planificar.", "r": "b", "e": "Lo propusieron Mullainathan y Shafir."}
  ]);
  LAB.quiz("imagen-corporal-mitos", [
  {"t": "La imagen corporal depende solo de cómo es el cuerpo.", "r": "a", "e": "Incluye lo que pensamos, sentimos y hacemos."},
  {"t": "Una imagen corporal positiva significa creer que el cuerpo es perfecto.", "r": "a", "e": "Significa apreciarlo y respetarlo como es."},
  {"t": "Escribir sobre lo que el cuerpo hace puede mejorar la imagen corporal.", "r": "b", "e": "Lo mostró el programa de Jessica Alleva."},
  {"t": "Una cirugía estética suele resolver el trastorno dismórfico corporal.", "r": "a", "e": "En general la preocupación sigue o se traslada."},
  {"t": "La dismorfia muscular afecta sobre todo a varones.", "r": "b", "e": "Pope y colegas la describieron en 1997."}
  ]);
  LAB.quiz("mirada-otros-mitos", [
  {"t": "Señalar el peso de alguien lo motiva a cuidarse.", "r": "a", "e": "El estigma se asocia con más estrés y atracones."},
  {"t": "Tendemos a atribuir cualidades positivas a las personas atractivas.", "r": "b", "e": "Es el efecto halo de la belleza."},
  {"t": "Tras la llegada de la televisión a Fiyi aumentaron las conductas alimentarias de riesgo.", "r": "b", "e": "Lo estudió Anne Becker."},
  {"t": "La autoobjetivación es mirarse desde afuera, como un objeto evaluado.", "r": "b", "e": "Fredrickson y Roberts, 1997."},
  {"t": "Los medios causan por sí solos los trastornos alimentarios.", "r": "a", "e": "Son un factor de riesgo entre muchos."}
  ]);
  LAB.quiz("cuerpo-pantallas-mitos", [
  {"t": "Compararse en redes puede empeorar el ánimo por la apariencia.", "r": "b", "e": "Lo mostraron Fardouly y colegas."},
  {"t": "Editar las propias fotos no tiene relación con la imagen corporal.", "r": "a", "e": "Se asocia con más insatisfacción."},
  {"t": "La «dismorfia de Snapchat» es un diagnóstico oficial.", "r": "a", "e": "Es un término descriptivo, no un diagnóstico."},
  {"t": "Elegir qué cuentas seguir puede influir en cómo te sentís.", "r": "b", "e": "Ver cuerpos diversos puede ayudar."},
  {"t": "Todas las imágenes que vemos en redes muestran cuerpos reales sin editar.", "r": "a", "e": "Muchas se eligen, iluminan y editan."}
  ]);
  LAB.quiz("curiosidad-mitos", [
  {"t": "Los bebés prefieren mirar lo que es totalmente nuevo e impredecible.", "r": "a", "e": "Kidd encontró que prefieren lo intermedio."},
  {"t": "Saber un poco de algo puede despertar más curiosidad que no saber nada.", "r": "b", "e": "Es la brecha de información de Loewenstein."},
  {"t": "La curiosidad mejora la memoria de lo que aprendemos en ese estado.", "r": "b", "e": "Lo mostró Matthias Gruber."},
  {"t": "Hay una sola forma de ser curioso.", "r": "a", "e": "Kashdan describió cinco dimensiones."},
  {"t": "La dopamina es la molécula del placer.", "r": "a", "e": "Es un neuromito: participa en la motivación y el aprendizaje."}
  ]);
  LAB.quiz("aburrimiento-mitos", [
  {"t": "El aburrimiento funciona como una señal de que algo tiene que cambiar.", "r": "b", "e": "Lo propusieron Danckert y Eastwood."},
  {"t": "A todos nos resulta fácil estar a solas con nuestros pensamientos.", "r": "a", "e": "Wilson mostró que a muchos les cuesta mucho."},
  {"t": "La mente divaga casi la mitad del tiempo.", "r": "b", "e": "47 %, según Killingsworth y Gilbert."},
  {"t": "Aburrirse siempre hace más creativo.", "r": "a", "e": "La evidencia es mixta."},
  {"t": "Aburrimiento y apatía son lo mismo.", "r": "a", "e": "En el aburrimiento queremos hacer algo; en la apatía falta el deseo."}
  ]);
  LAB.quiz("asombro-mitos", [
  {"t": "El asombro aparece ante algo inmenso que no entra en lo que sabemos.", "r": "b", "e": "Keltner y Haidt, 2003."},
  {"t": "El asombro hace sentir el yo más grande e importante.", "r": "a", "e": "Lo hace sentir más pequeño."},
  {"t": "Mirar árboles gigantes un minuto aumentó la ayuda a otros en un estudio.", "r": "b", "e": "Piff y colegas, 2015."},
  {"t": "Para compartir la naturaleza con un chico hay que saber los nombres de todo.", "r": "a", "e": "Carson decía que sentir es más importante que saber."},
  {"t": "Muchos astronautas describen un cambio de perspectiva al ver la Tierra.", "r": "b", "e": "Frank White lo llamó efecto perspectiva."}
  ]);
  LAB.quiz("tus-amistades-mitos", [
  {"t": "Según Dunbar, la mayoría tiene unas 5 personas en su círculo íntimo.", "r": "b", "e": "Seguido por unos 15 cercanos y 150 significativos."},
  {"t": "Para Aristóteles, todas las amistades son igual de duraderas.", "r": "a", "e": "Las de utilidad y placer suelen terminar antes."},
  {"t": "Las redes sociales amplían mucho los círculos cercanos.", "r": "a", "e": "Según Dunbar, los círculos cercanos casi no cambian."},
  {"t": "Empezar una relación de pareja suele costar algunos vínculos cercanos.", "r": "b", "e": "En promedio, unos dos."},
  {"t": "Un amigo ambivalente puede estresar más que uno claramente negativo.", "r": "b", "e": "Lo encontraron Uchino y Holt-Lunstad."}
  ]);
  LAB.quiz("cultivar-amistad-mitos", [
  {"t": "Hacer un amigo cercano lleva unas pocas horas.", "r": "a", "e": "Hall estimó más de 200 horas."},
  {"t": "Todo el tiempo compartido acerca por igual.", "r": "a", "e": "El tiempo libre y las charlas cuentan más que el de trabajo."},
  {"t": "Solemos subestimar cuánto les gustamos a los demás.", "r": "b", "e": "Es el liking gap."},
  {"t": "Un mensaje inesperado se valora más de lo que pensamos.", "r": "b", "e": "Liu y colegas lo mostraron."},
  {"t": "Si un amigo no escribe, es porque no le importamos.", "r": "a", "e": "Puede estar dudando, como nosotros."}
  ]);
  LAB.quiz("amistad-salud-mitos", [
  {"t": "Los vínculos fuertes se asocian con más probabilidad de supervivencia.", "r": "b", "e": "Un 50 % más, según Holt-Lunstad."},
  {"t": "El colesterol a los 50 años predice la salud a los 80 mejor que los vínculos.", "r": "a", "e": "El estudio de Harvard encontró lo contrario."},
  {"t": "Vivir en conflicto constante puede ser peor que estar solo.", "r": "b", "e": "Según el estudio de Harvard."},
  {"t": "El estudio de Harvard empezó en 1938.", "r": "b", "e": "Con estudiantes de Harvard y jóvenes de Boston."},
  {"t": "Sullivan propuso que el primer amigo íntimo aparece en la adultez.", "r": "a", "e": "Aparece en la preadolescencia."}
  ]);
  LAB.quiz("tus-habitos-mitos", [
  {"t": "Casi todo lo que hacemos cada día lo decidimos de forma consciente.", "r": "a", "e": "Wood encontró que cerca del 43 % es habitual."},
  {"t": "Los hábitos se disparan por señales del contexto.", "r": "b", "e": "Un lugar, una hora, una emoción."},
  {"t": "Al repetir una conducta, el cerebro la agrupa en un bloque.", "r": "b", "e": "Lo mostró Ann Graybiel."},
  {"t": "La dopamina responde al placer en sí.", "r": "a", "e": "Responde a la diferencia entre lo esperado y lo recibido."},
  {"t": "William James llamó al hábito el gran volante de la sociedad.", "r": "b", "e": "En sus Principios de psicología, de 1890."}
  ]);
  LAB.quiz("crear-habito-mitos", [
  {"t": "Un hábito se forma en 21 días.", "r": "a", "e": "Lally encontró un promedio de 66, con mucha variación."},
  {"t": "Saltear un día arruina el hábito.", "r": "a", "e": "Lally encontró que no afecta de forma importante."},
  {"t": "Los planes «si…, entonces…» ayudan a cumplir metas.", "r": "b", "e": "Gollwitzer y Sheeran, 2006."},
  {"t": "Empezar con un hábito mínimo puede facilitar crearlo.", "r": "b", "e": "Es la propuesta de BJ Fogg."},
  {"t": "Para crear un hábito alcanza con mucha motivación.", "r": "a", "e": "La motivación sube y baja; la facilidad y las señales ayudan más."}
  ]);
  LAB.quiz("dejar-habito-mitos", [
  {"t": "La inversión de hábitos tiene evidencia para tics y conductas repetitivas.", "r": "b", "e": "La propusieron Azrin y Nunn en 1973."},
  {"t": "Agregar pequeños obstáculos ayuda a dejar un hábito.", "r": "b", "e": "Wood lo llama fricción."},
  {"t": "La idea de que la voluntad se agota está firmemente comprobada.", "r": "a", "e": "Réplicas grandes no encontraron el efecto."},
  {"t": "Una recaída significa que fracasaste.", "r": "a", "e": "Marlatt propuso verla como información."},
  {"t": "Las ganas de hacer algo suben y bajan como una ola.", "r": "b", "e": "Es la base de surfear el impulso."}
  ]);
  LAB.quiz("forma-de-amar-mitos", [
  {"t": "Sternberg propuso que el amor tiene intimidad, pasión y compromiso.", "r": "b", "e": "Es la teoría triangular, de 1986."},
  {"t": "Hay una sola forma correcta de amar.", "r": "a", "e": "Lee describió seis estilos, que se combinan."},
  {"t": "El estilo de apego en pareja no puede cambiar.", "r": "a", "e": "Puede cambiar con vínculos seguros y terapia."},
  {"t": "Para Fromm, amarse a uno mismo es egoísmo.", "r": "a", "e": "Para Fromm, el egoísmo es falta de amor a uno mismo."},
  {"t": "Hazan y Shaver publicaron su cuestionario del amor en un diario.", "r": "b", "e": "En un diario de Denver, en 1987."}
  ]);
  LAB.quiz("enamoramiento-mitos", [
  {"t": "La incertidumbre intensifica la limerencia.", "r": "b", "e": "Lo observó Tennov."},
  {"t": "El enamoramiento activa regiones del circuito de la motivación.", "r": "b", "e": "Lo mostraron Fisher, Aron y Brown."},
  {"t": "La pasión intensa del comienzo nunca baja.", "r": "a", "e": "Suele bajar con los años, aunque en algunas parejas se mantiene."},
  {"t": "Preguntas personales pueden generar cercanía entre desconocidos.", "r": "b", "e": "Las 36 preguntas de Aron."},
  {"t": "Hacer actividades nuevas en pareja no influye en la satisfacción.", "r": "a", "e": "Aron encontró que la aumenta."}
  ]);
  LAB.quiz("desamor-mitos", [
  {"t": "El rechazo amoroso activa regiones que participan en el dolor físico.", "r": "b", "e": "Kross y colegas, 2011."},
  {"t": "Revisar las redes del ex ayuda a cerrar la historia.", "r": "a", "e": "Suele prolongar el dolor."},
  {"t": "Después de una ruptura es común sentir menos claridad sobre quién es uno.", "r": "b", "e": "Lo encontraron Slotter y colegas."},
  {"t": "La mayoría de las personas nunca se recupera de una ruptura importante.", "r": "a", "e": "La mayoría mejora con el tiempo."},
  {"t": "Escribir sobre la ruptura ayuda a todos por igual.", "r": "a", "e": "Sbarra encontró que puede empeorar a quienes rumian."}
  ]);
  LAB.quiz("lenguaje-pensamiento-mitos", [
  {"t": "La lengua que hablamos determina por completo lo que podemos pensar.", "r": "a", "e": "La versión fuerte de Sapir-Whorf fue descartada."},
  {"t": "Los kuuk thaayorre usan puntos cardinales en lugar de izquierda y derecha.", "r": "b", "e": "Lo estudió Lera Boroditsky."},
  {"t": "Todas las personas piensan con una voz interior.", "r": "a", "e": "Algunas dicen pensar sin palabras."},
  {"t": "El bilingüismo confunde a los chicos.", "r": "a", "e": "No los confunde ni retrasa su lenguaje de forma importante."},
  {"t": "Vygotsky propuso que el habla interna nace del diálogo con otros.", "r": "b", "e": "A través del habla privada de los chicos."}
  ]);
  LAB.quiz("aprender-hablar-mitos", [
  {"t": "Los bebés distinguen al nacer los sonidos de todas las lenguas.", "r": "b", "e": "Lo mostró Patricia Kuhl."},
  {"t": "Los bebés aprenden igual los sonidos de una lengua por video que con una persona.", "r": "a", "e": "Kuhl encontró que aprendían con personas, no por video."},
  {"t": "Chomsky criticó la explicación del lenguaje de Skinner.", "r": "b", "e": "En su reseña de 1959."},
  {"t": "Es imposible aprender una lengua de adulto.", "r": "a", "e": "Se puede aprender mucho, aunque cueste más."},
  {"t": "Los turnos de conversación importan más que la cantidad de palabras.", "r": "b", "e": "Romeo y colegas, 2018."}
  ]);
  LAB.quiz("dificultades-lenguaje-mitos", [
  {"t": "La dislexia consiste en ver las letras al revés.", "r": "a", "e": "Es sobre todo una dificultad para procesar los sonidos."},
  {"t": "La dislexia no tiene que ver con la inteligencia.", "r": "b", "e": "Afecta a personas de todos los niveles."},
  {"t": "La tartamudez la causan los nervios.", "r": "a", "e": "Tiene bases genéticas y neurológicas."},
  {"t": "Completarle las palabras a quien tartamudea lo ayuda.", "r": "a", "e": "Es mejor esperar con calma."},
  {"t": "Muchos chicos que tartamudean de chicos dejan de hacerlo.", "r": "b", "e": "La mayoría, en los primeros años."}
  ]);
  LAB.quiz("mitos-psicologia-mitos", [
  {"t": "Las parejas tienden a parecerse en valores e intereses.", "r": "b", "e": "La semejanza predice la atracción."},
  {"t": "Golpear un almohadón calma la ira.", "r": "a", "e": "Suele aumentarla, según Bushman."},
  {"t": "Las personas detectan mentiras apenas un poco mejor que el azar.", "r": "b", "e": "Alrededor de un 54 %."},
  {"t": "Todos atravesamos el duelo en cinco etapas fijas.", "r": "a", "e": "El duelo no sigue un orden fijo."},
  {"t": "La memoria graba todo como una cámara.", "r": "a", "e": "La memoria reconstruye."}
  ]);
  LAB.quiz("mente-conciencia-mitos", [
  {"t": "Nagel preguntó qué se siente ser un murciélago.", "r": "b", "e": "En un artículo de 1974."},
  {"t": "Dennett defendía que hay un lugar del cerebro donde se ve la película de la conciencia.", "r": "a", "e": "Criticó esa idea: el teatro cartesiano."},
  {"t": "Chalmers llamó «problema difícil» a explicar por qué hay experiencia subjetiva.", "r": "b", "e": "Lo formuló en 1995."},
  {"t": "Para Clark y Chalmers, una libreta puede funcionar como parte de la memoria.", "r": "b", "e": "El caso de Otto."},
  {"t": "Todos los filósofos coinciden en qué es la conciencia.", "r": "a", "e": "Es uno de los debates más abiertos."}
  ]);
  LAB.quiz("reconocimiento-identidad-mitos", [
  {"t": "Ricoeur propuso que nos entendemos contando nuestra vida como una historia.", "r": "b", "e": "La identidad narrativa."},
  {"t": "Honneth distinguió tres formas de reconocimiento: amor, derecho y solidaridad.", "r": "b", "e": "En La lucha por el reconocimiento."},
  {"t": "Taylor sostuvo que la identidad se forma sin ninguna relación con los otros.", "r": "a", "e": "Se forma en diálogo con otros significativos."},
  {"t": "Para Gadamer, comprender exige eliminar todos nuestros prejuicios.", "r": "a", "e": "Comprendemos siempre desde ellos."},
  {"t": "Bachelard escribió La poética del espacio.", "r": "b", "e": "En 1957."}
  ]);
  LAB.quiz("vida-contemporanea-mitos", [
  {"t": "Foucault sostuvo que la forma de tratar la locura cambió con la historia.", "r": "b", "e": "En Historia de la locura."},
  {"t": "Bauman llamó modernidad líquida a una época de vínculos sólidos y estables.", "r": "a", "e": "Lo contrario: frágiles y cambiantes."},
  {"t": "Habermas distinguió la comunicación para entenderse de la acción estratégica.", "r": "b", "e": "En la Teoría de la acción comunicativa."},
  {"t": "Para Nussbaum, las emociones son impulsos ciegos sin pensamiento.", "r": "a", "e": "Las consideraba juicios de valor."},
  {"t": "Foucault trabajó en un hospital psiquiátrico.", "r": "b", "e": "Antes de escribir sobre la locura."}
  ]);
  LAB.quiz("mente-numeros-mitos", [
  {"t": "Weber encontró que notamos los cambios en proporción a lo que ya había.", "r": "b", "e": "Es la ley de Weber."},
  {"t": "Fechner era físico.", "r": "b", "e": "Y fundó la psicofísica en 1860."},
  {"t": "La detección de señales separa la sensibilidad del criterio para decir que sí.", "r": "b", "e": "Se desarrolló con los radares."},
  {"t": "La ciencia cognitiva nació en el siglo XXI con la inteligencia artificial.", "r": "a", "e": "Nació en los años cincuenta."},
  {"t": "Las redes neuronales artificiales se inspiraron en un modelo de la neurona de 1943.", "r": "b", "e": "El de McCulloch y Pitts."}
  ]);
  LAB.quiz("diseno-error-mitos", [
  {"t": "Si no sabés usar una puerta, siempre es tu culpa.", "r": "a", "e": "Norman mostró que suele ser un problema de diseño."},
  {"t": "El modelo del queso suizo explica los accidentes por varias fallas alineadas.", "r": "b", "e": "Lo propuso James Reason."},
  {"t": "Castigar a quien se equivoca es la mejor forma de prevenir errores.", "r": "a", "e": "Lleva a ocultarlos; la cultura justa busca aprender."},
  {"t": "Las listas de verificación ayudan a prevenir errores en cirugía y aviación.", "r": "b", "e": "Se usan en ambos campos."},
  {"t": "Un lapsus es olvidar un paso de algo que queríamos hacer.", "r": "b", "e": "Según la clasificación de Reason."}
  ]);
  LAB.quiz("historia-lugar-mitos", [
  {"t": "En el siglo XVII, la nostalgia se consideraba una enfermedad.", "r": "b", "e": "La describió Johannes Hofer en 1688."},
  {"t": "Las emociones se viven igual en todas las épocas y culturas.", "r": "a", "e": "Su forma de vivirse cambia con la historia."},
  {"t": "Las diferencias regionales de personalidad permiten juzgar a cada persona por su origen.", "r": "a", "e": "Son promedios, con mucha variedad."},
  {"t": "El estudio ACE encuestó a más de 17.000 adultos.", "r": "b", "e": "Entre 1995 y 1997."},
  {"t": "Un puntaje ACE alto determina el destino de una persona.", "r": "a", "e": "Indica riesgo, no destino."}
  ]);
  LAB.quiz("estilo-liderazgo-mitos", [
  {"t": "En el estudio de Lewin, con el líder autoritario el trabajo seguía igual cuando el líder salía.", "r": "a", "e": "Se detenía; con el democrático seguía."},
  {"t": "Fiedler propuso que el mejor estilo depende de la situación.", "r": "b", "e": "Es la teoría de la contingencia."},
  {"t": "El liderazgo situacional propone tratar igual a todas las personas.", "r": "a", "e": "Propone adaptarse a cada una en cada tarea."},
  {"t": "Burns distinguió el liderazgo transaccional del transformacional.", "r": "b", "e": "En 1978."},
  {"t": "Para liderar bien hay que ser carismático.", "r": "a", "e": "La consideración individual no requiere carisma."}
  ]);
  LAB.quiz("poder-trampas-mitos", [
  {"t": "Keltner encontró que el poder puede reducir la empatía.", "r": "b", "e": "Es la paradoja del poder."},
  {"t": "A todas las personas el poder las cambia de la misma manera.", "r": "a", "e": "Quienes tienen valores prosociales lo usan más para ayudar."},
  {"t": "Lipman-Blumen estudió por qué seguimos a líderes tóxicos.", "r": "b", "e": "En 2005."},
  {"t": "Un jefe exigente siempre es tóxico.", "r": "a", "e": "Exigir con respeto no es humillar."},
  {"t": "La supervisión abusiva se asocia con más estrés y agotamiento.", "r": "b", "e": "Según los estudios de Tepper."}
  ]);
  LAB.quiz("liderar-sin-cargo-mitos", [
  {"t": "Greenleaf propuso que el líder es primero un servidor.", "r": "b", "e": "En 1970."},
  {"t": "Para Kellerman, los seguidores no tienen influencia sobre los líderes.", "r": "a", "e": "Pueden sostenerlos o frenarlos."},
  {"t": "El acantilado de cristal describe mujeres que llegan a cargos altos en momentos de crisis.", "r": "b", "e": "Lo describieron Ryan y Haslam."},
  {"t": "Los metaanálisis muestran que los varones son líderes mucho más eficaces.", "r": "a", "e": "No encuentran grandes diferencias."},
  {"t": "Hace falta un cargo para liderar.", "r": "a", "e": "Se puede influir desde cualquier lugar."}
  ]);
  LAB.quiz("razones-para-vivir-mitos", [
  {"t": "Preguntar a alguien si piensa en el suicidio le instala la idea.", "r": "a", "e": "Preguntar con respeto ayuda y no instala la idea."},
  {"t": "Shneidman propuso que el suicidio busca terminar con un dolor que se vive como insoportable.", "r": "b", "e": "Lo llamó psychache."},
  {"t": "Sentirse una carga suele ser una percepción del sufrimiento.", "r": "b", "e": "Quienes rodean a la persona casi siempre la necesitan."},
  {"t": "Las historias de superación de crisis pueden proteger.", "r": "b", "e": "Es el efecto Papageno."},
  {"t": "Quien habla de suicidio nunca lo hace.", "r": "a", "e": "Hay que tomarlo siempre en serio."}
  ]);
  LAB.quiz("mentes-diversas-mitos", [
  {"t": "El autismo lo causan madres frías.", "r": "a", "e": "Esa teoría fue refutada."},
  {"t": "Lorna Wing propuso que el autismo es un espectro.", "r": "b", "e": "Con Judith Gould, en 1979."},
  {"t": "Las personas autistas no sienten empatía.", "r": "a", "e": "Sienten empatía; a veces les cuesta leer señales."},
  {"t": "El enmascaramiento puede causar agotamiento.", "r": "b", "e": "Se asocia con ansiedad y depresión."},
  {"t": "Para Barkley, el TDAH es falta de voluntad.", "r": "a", "e": "Es una diferencia en la autorregulación."}
  ]);
  LAB.quiz("discapacidad-entorno-mitos", [
  {"t": "El modelo social distingue la deficiencia de las barreras del entorno.", "r": "b", "e": "Lo propuso UPIAS y lo nombró Mike Oliver."},
  {"t": "La Convención de la ONU no tiene validez en Argentina.", "r": "a", "e": "Tiene jerarquía constitucional desde 2014."},
  {"t": "Goffman describió los hospitales psiquiátricos como instituciones totales.", "r": "b", "e": "En Internados, de 1961."},
  {"t": "Para Vygotsky, las consecuencias sociales pesan más que la deficiencia.", "r": "b", "e": "El defecto secundario."},
  {"t": "El diseño universal beneficia solo a las personas con discapacidad.", "r": "a", "e": "Facilita la vida de todas las personas."}
  ]);
  LAB.quiz("enfermedad-cronica-mitos", [
  {"t": "Una actitud positiva cura el cáncer.", "r": "a", "e": "No hay evidencia; esa idea puede culpar a quien empeora."},
  {"t": "Holland propuso medir el malestar emocional en todos los pacientes.", "r": "b", "e": "Como un sexto signo vital."},
  {"t": "El malestar por diabetes es lo mismo que la depresión.", "r": "a", "e": "Es distinto, aunque pueden combinarse."},
  {"t": "Con carga viral indetectable, el VIH no se transmite por vía sexual.", "r": "b", "e": "Indetectable es igual a intransmisible."},
  {"t": "Los talleres de Lorig los guían personas que también tienen enfermedades crónicas.", "r": "b", "e": "Son talleres entre pares."}
  ]);
  LAB.quiz("cuidar-mitos", [
  {"t": "La persona con demencia deja de ser una persona.", "r": "a", "e": "Kitwood mostró que sigue teniendo emociones y necesidades."},
  {"t": "Aunque olvide los hechos, suele conservar la emoción de una interacción.", "r": "b", "e": "Por eso el trato importa."},
  {"t": "La sobrecarga depende solo de la gravedad de la enfermedad.", "r": "a", "e": "Depende mucho del apoyo y los recursos del cuidador."},
  {"t": "Los servicios de respiro pueden reducir el estrés del cuidador.", "r": "b", "e": "Según los estudios de Zarit."},
  {"t": "Pedir ayuda es un signo de que se cuida mal.", "r": "a", "e": "Pedir ayuda también es cuidar."}
  ]);
  LAB.quiz("historia-origen-mitos", [
  {"t": "Es mejor esperar a la adolescencia para contarle a un chico que es adoptado.", "r": "a", "e": "Conviene hablarlo desde temprano, con palabras simples."},
  {"t": "Hacia los 6 a 8 años, muchos chicos comprenden que la adopción implica una pérdida.", "r": "b", "e": "Según Brodzinsky."},
  {"t": "La adopción abierta confunde a los chicos sobre quiénes son sus padres.", "r": "a", "e": "Los estudios no encuentran que confunda."},
  {"t": "En Argentina, la persona adoptada tiene derecho a conocer sus orígenes.", "r": "b", "e": "Lo establece el Código Civil y Comercial."},
  {"t": "En el proyecto de Bucarest, cuanto antes los chicos pasaron a una familia, mayores fueron las mejoras.", "r": "b", "e": "Especialmente antes de los dos años."}
  ]);
  LAB.quiz("familias-hoy-mitos", [
  {"t": "Los hijos de parejas del mismo sexo tienen peor desarrollo.", "r": "a", "e": "Los estudios no encuentran diferencias en su bienestar."},
  {"t": "Lo que más importa es la calidad de los vínculos.", "r": "b", "e": "Según Golombok."},
  {"t": "Una familia ensamblada se consolida en pocos meses.", "r": "a", "e": "Puede llevar de cuatro a siete años o más."},
  {"t": "Conviene que el nuevo adulto se encargue de la disciplina desde el principio.", "r": "a", "e": "Ayuda que primero construya un vínculo."},
  {"t": "La mayoría de los chicos se adapta bien con el tiempo después del divorcio.", "r": "b", "e": "Según los estudios de Hetherington."}
  ]);
  LAB.quiz("discriminacion-mitos", [
  {"t": "El trabajo de los Clark fue citado en el fallo que terminó con la segregación escolar en Estados Unidos.", "r": "b", "e": "Brown contra la Junta de Educación, 1954."},
  {"t": "El mayor malestar de las personas LGBTIQ+ se debe a su orientación.", "r": "a", "e": "Meyer lo explica por el estigma y la discriminación."},
  {"t": "La aceptación familiar protege la salud mental de los jóvenes LGBTIQ+.", "r": "b", "e": "Según los estudios de Caitlin Ryan."},
  {"t": "Las terapias de conversión funcionan si la persona quiere cambiar.", "r": "a", "e": "No hay evidencia de que funcionen y causan daño."},
  {"t": "Wilkinson y Pickett relacionaron la desigualdad con más problemas de salud mental.", "r": "b", "e": "En Desigualdad, de 2009."}
  ]);
  LAB.quiz("percepcion-mitos", [
  {"t": "Vemos el mundo exactamente como es.", "r": "a", "e": "El cerebro construye una interpretación."},
  {"t": "Helmholtz midió la velocidad del impulso nervioso.", "r": "b", "e": "En 1850."},
  {"t": "Gibson acuñó el concepto de affordance.", "r": "b", "e": "Lo que el ambiente permite hacer."},
  {"t": "El color está en los objetos.", "r": "a", "e": "Es una construcción del cerebro a partir de la luz."},
  {"t": "La sinestesia es inventada por quienes dicen tenerla.", "r": "a", "e": "Sus asociaciones son estables y medibles."}
  ]);
  LAB.quiz("razonamiento-mitos", [
  {"t": "La mayoría de las personas resuelve bien la tarea abstracta de las cuatro cartas.", "r": "a", "e": "Menos del 10 % acierta."},
  {"t": "Tendemos a buscar pruebas que confirman lo que creemos.", "r": "b", "e": "Es el sesgo de confirmación."},
  {"t": "Las personas inteligentes no tienen sesgos.", "r": "a", "e": "Stanovich mostró que inteligencia y racionalidad son distintas."},
  {"t": "Discutir en grupos diversos puede corregir errores de razonamiento.", "r": "b", "e": "Según Mercier y Sperber."},
  {"t": "La fijeza funcional ayuda a ver usos nuevos de los objetos.", "r": "a", "e": "Los dificulta."}
  ]);
  LAB.quiz("crianza-mitos", [
  {"t": "El estilo democrático es lo mismo que el permisivo.", "r": "a", "e": "El democrático pone límites firmes y los explica."},
  {"t": "Un chirlo a tiempo mejora la conducta a largo plazo.", "r": "a", "e": "Los metaanálisis no lo encuentran y muestran riesgos."},
  {"t": "Ginott proponía aceptar los sentimientos y limitar las conductas.", "r": "b", "e": "Todos los sentimientos están permitidos; no todas las conductas."},
  {"t": "Para Ross Greene, los chicos hacen bien si pueden.", "r": "b", "e": "Les faltan habilidades, no voluntad."},
  {"t": "En Argentina, la ley prohíbe el castigo corporal a los hijos.", "r": "b", "e": "Desde el Código Civil y Comercial de 2015."}
  ]);
  LAB.quiz("masculinidades-mitos", [
  {"t": "Connell propuso que hay una sola forma de ser varón.", "r": "a", "e": "Propuso masculinidades en plural."},
  {"t": "La alexitimia masculina normativa es un trastorno.", "r": "a", "e": "Es un aprendizaje social."},
  {"t": "Los bebés forman vínculos de apego con sus padres.", "r": "b", "e": "Lo mostró Michael Lamb."},
  {"t": "Los varones consultan más que las mujeres por salud mental.", "r": "a", "e": "Consultan menos, aunque mueren más por suicidio."},
  {"t": "Algunas diferencias de género se reducen en sociedades más igualitarias.", "r": "b", "e": "Según Eagly y Wood."}
  ]);
  LAB.quiz("terapia-juego-mitos", [
  {"t": "En la terapia no directiva, el terapeuta no hace nada.", "r": "a", "e": "Está muy atento, refleja y sostiene."},
  {"t": "Axline se inspiró en Carl Rogers.", "r": "b", "e": "Llevó la terapia centrada en el cliente al juego."},
  {"t": "La caja de arena solo sirve para chicos.", "r": "a", "e": "También se usa con adultos."},
  {"t": "En la terapia filial, los padres hacen sesiones de juego con sus hijos.", "r": "b", "e": "Guiados por un terapeuta."},
  {"t": "La PCIT tiene mucha evidencia para problemas de conducta en chicos pequeños.", "r": "b", "e": "Es uno de los tratamientos más estudiados."}
  ]);
  LAB.quiz("hipnosis-mitos", [
  {"t": "Bajo hipnosis, una persona puede ser obligada a hacer cualquier cosa.", "r": "a", "e": "La persona mantiene el control."},
  {"t": "La hipnosis es una forma de dormir.", "r": "a", "e": "La persona está despierta, con la atención concentrada."},
  {"t": "La comisión de 1784 concluyó que el magnetismo animal no existía.", "r": "b", "e": "Atribuyó los efectos a la imaginación."},
  {"t": "Todas las personas responden igual a la hipnosis.", "r": "a", "e": "La sugestionabilidad varía mucho."},
  {"t": "La hipnosis puede reducir el dolor en procedimientos médicos.", "r": "b", "e": "Como complemento de otros tratamientos."}
  ]);
  LAB.quiz("creatividad-mitos", [
  {"t": "La creatividad es un don de pocas personas.", "r": "a", "e": "Todos somos creativos en algún nivel."},
  {"t": "Quienes producen más obras maestras también producen más fracasos.", "r": "b", "e": "Según Simonton."},
  {"t": "La creatividad es solo artística.", "r": "a", "e": "Aparece en muchos ámbitos."},
  {"t": "Hacer una pausa con una tarea liviana puede ayudar a resolver un problema.", "r": "b", "e": "Es la incubación."},
  {"t": "Las lluvias de ideas sin reglas siempre generan más ideas que las personas solas.", "r": "a", "e": "Muchos estudios muestran lo contrario."}
  ]);
  LAB.quiz("motivacion-mitos", [
  {"t": "«Hacé lo mejor que puedas» motiva más que una meta específica.", "r": "a", "e": "Las metas específicas y desafiantes rinden más."},
  {"t": "Fantasear con el éxito siempre aumenta el esfuerzo.", "r": "a", "e": "Solo fantasear puede reducirlo, según Oettingen."},
  {"t": "Un plan «si pasa X, entonces haré Y» ayuda a cumplir metas.", "r": "b", "e": "Son las intenciones de implementación."},
  {"t": "Premiar algo que ya nos gusta puede reducir el interés.", "r": "b", "e": "Es el efecto de sobrejustificación."},
  {"t": "Atribuir un fracaso a la falta de capacidad ayuda a volver a intentarlo.", "r": "a", "e": "Ayuda más atribuirlo a algo cambiante y controlable."}
  ]);
  LAB.quiz("adolescencia-mitos", [
  {"t": "Todos los adolescentes atraviesan una crisis intensa.", "r": "a", "e": "Muchos atraviesan la etapa sin grandes conflictos."},
  {"t": "El cerebro sigue madurando hasta pasados los veinte años.", "r": "b", "e": "Sobre todo la corteza prefrontal."},
  {"t": "Los adolescentes toman más riesgos cuando los miran sus pares.", "r": "b", "e": "Lo mostró Steinberg."},
  {"t": "Preguntar a un adolescente por el suicidio puede inducirlo.", "r": "a", "e": "Preguntar de forma directa y cuidadosa ayuda."},
  {"t": "Muchos trastornos mentales empiezan antes de los 25 años.", "r": "b", "e": "Alrededor de tres cuartas partes."}
  ]);
  LAB.quiz("pareja-mitos", [
  {"t": "Las personas se quedan en una relación solo si están satisfechas.", "r": "a", "e": "También influyen las alternativas y la inversión."},
  {"t": "El estrés externo puede volver más críticos a los miembros de una pareja.", "r": "b", "e": "Lo mostraron Karney y Bradbury."},
  {"t": "Cómo respondemos a las buenas noticias del otro importa para la relación.", "r": "b", "e": "Según Shelly Gable."},
  {"t": "Está comprobado que cada persona tiene un único lenguaje del amor.", "r": "a", "e": "La evidencia no lo confirma."},
  {"t": "Diferenciarse en la pareja es volverse distante.", "r": "a", "e": "Es poder estar cerca sin perderse."}
  ]);
  LAB.quiz("memoria-mitos", [
  {"t": "Releer es la mejor forma de estudiar.", "r": "a", "e": "Recordar activamente funciona mejor."},
  {"t": "Olvidamos más rápido al principio y más despacio después.", "r": "b", "e": "Es la curva del olvido de Ebbinghaus."},
  {"t": "Si estoy muy seguro de un recuerdo, es exacto.", "r": "a", "e": "La confianza no garantiza exactitud."},
  {"t": "Al recordar algo, el recuerdo puede modificarse.", "r": "b", "e": "Es la reconsolidación."},
  {"t": "Hay un solo sistema de memoria en el cerebro.", "r": "a", "e": "Hay varios, según Squire."}
  ]);
  LAB.quiz("atencion-mitos", [
  {"t": "Podemos hacer dos tareas exigentes a la vez sin perder rendimiento.", "r": "a", "e": "En general alternamos, con costo."},
  {"t": "Podemos mover la atención sin mover los ojos.", "r": "b", "e": "Lo mostró Posner."},
  {"t": "Siempre notaríamos si cambia la persona con la que hablamos.", "r": "a", "e": "Cerca de la mitad no lo notó en el experimento de la puerta."},
  {"t": "En tareas monótonas, la vigilancia cae con el tiempo.", "r": "b", "e": "Lo mostró Mackworth."},
  {"t": "Hablar por celular con manos libres al manejar no afecta la atención.", "r": "a", "e": "La conversación consume atención."}
  ]);
  LAB.quiz("moral-mitos", [
  {"t": "La mayoría acepta tanto desviar el tranvía como empujar a alguien desde un puente.", "r": "a", "e": "Pocos aceptan empujar."},
  {"t": "Los chicos de cuatro años distinguen reglas morales de convenciones.", "r": "b", "e": "Lo mostró Turiel."},
  {"t": "Solo las personas malas justifican el daño.", "r": "a", "e": "Cualquiera puede usar mecanismos de desconexión moral."},
  {"t": "Está comprobado de forma sólida que los bebés prefieren a quien ayuda.", "r": "a", "e": "Una réplica grande de 2024 no lo confirmó."},
  {"t": "Explicar a un chico el daño que causó favorece la empatía.", "r": "b", "e": "Según Martin Hoffman."}
  ]);
  LAB.quiz("animales-mitos", [
  {"t": "Solo los humanos fabrican herramientas.", "r": "a", "e": "Goodall observó chimpancés que las fabrican."},
  {"t": "Clever Hans resolvía cuentas matemáticas.", "r": "a", "e": "Leía señales involuntarias de las personas."},
  {"t": "Los chimpancés se reconocen en el espejo.", "r": "b", "e": "Lo mostró Gallup."},
  {"t": "Si un perro no se reconoce en el espejo, no tiene ninguna conciencia de sí.", "r": "a", "e": "Los perros se guían más por el olfato."},
  {"t": "Las crías de ganso pueden seguir a una persona como si fuera su madre.", "r": "b", "e": "Es la impronta que describió Lorenz."}
  ]);
  LAB.quiz("alimentacion-mitos", [
  {"t": "Obligar a un chico a comer verduras hace que le gusten más.", "r": "a", "e": "Birch mostró que la presión reduce el gusto."},
  {"t": "La restricción alimentaria intensa puede generar obsesión por la comida.", "r": "b", "e": "Lo mostró el experimento de Minnesota."},
  {"t": "Usar el postre como premio enseña a valorar la verdura.", "r": "a", "e": "Enseña que la verdura es un castigo."},
  {"t": "Comer por emociones siempre es un trastorno.", "r": "a", "e": "Es común; preocupa si es la única herramienta."},
  {"t": "La terapia cognitivo-conductual mejorada tiene evidencia para la bulimia.", "r": "b", "e": "Es uno de los tratamientos con más respaldo."}
  ]);
  LAB.quiz("autoestima-mitos", [
  {"t": "Una autoestima alta causa por sí sola el éxito.", "r": "a", "e": "Los estudios no lo confirman."},
  {"t": "La autoestima suele bajar cuando percibimos rechazo.", "r": "b", "e": "Según la teoría del sociómetro."},
  {"t": "Las personas siempre prefieren que las vean mejor de lo que se ven.", "r": "a", "e": "Swann mostró que buscamos confirmar cómo nos vemos."},
  {"t": "Sobreestimamos cuánto notan los demás nuestros errores.", "r": "b", "e": "Es el efecto foco."},
  {"t": "Hacer depender la autoestima de las notas protege del estrés.", "r": "a", "e": "Crocker mostró que aumenta el malestar ante el fracaso."}
  ]);
  LAB.quiz("aprendizaje-mitos", [
  {"t": "Solo aprendemos cuando recibimos un premio.", "r": "a", "e": "Tolman mostró el aprendizaje latente."},
  {"t": "Una sola experiencia puede generar rechazo duradero a un sabor.", "r": "b", "e": "Es el efecto Garcia."},
  {"t": "Cuando un miedo se extingue, se borra para siempre.", "r": "a", "e": "Puede volver con el contexto o el tiempo."},
  {"t": "Aprendemos más cuando algo nos sorprende.", "r": "b", "e": "Según Rescorla y Wagner."},
  {"t": "Cualquier estímulo se asocia con cualquier consecuencia con la misma facilidad.", "r": "a", "e": "Hay preparación biológica."}
  ]);
  LAB.quiz("migracion-mitos", [
  {"t": "Todas las personas que migran pasan por las mismas etapas de adaptación.", "r": "a", "e": "Los estudios muestran trayectorias muy distintas."},
  {"t": "Volver al país de origen puede ser difícil.", "r": "b", "e": "Es el choque cultural inverso."},
  {"t": "Conviene que los hijos de inmigrantes dejen el idioma de sus padres.", "r": "a", "e": "Mantenerlo es un recurso."},
  {"t": "Lo que pasa después de llegar influye mucho en la salud mental de las personas refugiadas.", "r": "b", "e": "Son los estresores posmigratorios."},
  {"t": "Muchos inmigrantes recién llegados tienen mejor salud que la población local.", "r": "b", "e": "Es la paradoja del inmigrante."}
  ]);
  LAB.quiz("prosocial-mitos", [
  {"t": "En el caso Kitty Genovese, 38 vecinos vieron todo y nadie hizo nada.", "r": "a", "e": "La historia se exageró: algunos llamaron y una vecina la ayudó."},
  {"t": "Chicos de 18 meses ayudan espontáneamente a adultos desconocidos.", "r": "b", "e": "Lo mostraron Warneken y Tomasello."},
  {"t": "En conflictos reales grabados, casi siempre alguien interviene.", "r": "b", "e": "Según Philpot y colegas."},
  {"t": "La empatía es un rasgo fijo que no se puede cultivar.", "r": "a", "e": "Zaki muestra que se puede elegir y entrenar."},
  {"t": "Premiar a los chicos por ayudar aumenta su ayuda espontánea después.", "r": "a", "e": "Warneken encontró lo contrario."}
  ]);
  LAB.quiz("bebe-mitos", [
  {"t": "Los recién nacidos no ven casi nada y no distinguen formas.", "r": "a", "e": "Fantz mostró que prefieren caras y patrones."},
  {"t": "Los bebés miran más tiempo lo que les resulta inesperado.", "r": "b", "e": "Es la base del método de violación de expectativas."},
  {"t": "Los bebés nacen con miedo a las alturas.", "r": "a", "e": "El miedo se desarrolla con el gateo."},
  {"t": "Los bebés usan la cara de los adultos para decidir si algo es seguro.", "r": "b", "e": "Es la referencia social."},
  {"t": "Los juguetes electrónicos son necesarios para el desarrollo del bebé.", "r": "a", "e": "Lo más valioso es la interacción y la exploración."}
  ]);
  LAB.quiz("soledad-mitos", [
  {"t": "Estar solo y sentirse solo son lo mismo.", "r": "a", "e": "Se puede estar solo y en paz, o acompañado y sentirse solo."},
  {"t": "La soledad es solo un problema de las personas mayores.", "r": "a", "e": "Muchas encuestas muestran que los jóvenes la reportan mucho."},
  {"t": "La soledad crónica se asocia con problemas de salud.", "r": "b", "e": "Lo mostraron Cacioppo y Holt-Lunstad."},
  {"t": "Tener amigos alcanza para no extrañar a una pareja.", "r": "a", "e": "Weiss mostró que las dos soledades no se reemplazan."},
  {"t": "Pasar un rato a solas por elección puede dar calma.", "r": "b", "e": "Según los estudios de Nguyen."}
  ]);
  LAB.quiz("emergencias-mitos", [
  {"t": "Después de un desastre, la mayoría de las personas queda traumatizada.", "r": "a", "e": "La resiliencia es la respuesta más común."},
  {"t": "Conviene hacer contar el trauma a todos enseguida.", "r": "a", "e": "El debriefing no previene y puede perjudicar."},
  {"t": "En los desastres, las personas suelen ayudarse entre sí.", "r": "b", "e": "Lo mostraron Quarantelli y Drury."},
  {"t": "Para los chicos, lo más protector son adultos que los contengan.", "r": "b", "e": "Según Masten y otros."},
  {"t": "Ofrecer seguridad, calma y conexión es parte de los primeros auxilios psicológicos.", "r": "b", "e": "Son los principios de Hobfoll."}
  ]);
  LAB.quiz("persuasion-mitos", [
  {"t": "Las personas inteligentes no son vulnerables a la persuasión.", "r": "a", "e": "Todos lo somos, sobre todo con prisa o cansancio."},
  {"t": "Escuchar algo muchas veces hace que parezca más verdadero.", "r": "b", "e": "Es el efecto de la verdad ilusoria."},
  {"t": "Aceptar un pedido pequeño facilita aceptar uno grande después.", "r": "b", "e": "Es el pie en la puerta."},
  {"t": "Cuando un tema nos importa, nos guiamos más por los argumentos.", "r": "b", "e": "Es la ruta central de Petty y Cacioppo."},
  {"t": "Aprender técnicas de manipulación nos hace más fáciles de manipular.", "r": "a", "e": "La inoculación muestra lo contrario."}
  ]);
  LAB.quiz("no-verbal-mitos", [
  {"t": "El 93 % de la comunicación es no verbal.", "r": "a", "e": "Mehrabian aclaró que su estudio no dice eso."},
  {"t": "Quien miente evita mirar a los ojos.", "r": "a", "e": "No hay evidencia confiable de eso."},
  {"t": "Las distancias de conversación cambian según la cultura.", "r": "b", "e": "Lo mostró Edward Hall."},
  {"t": "Con pocos segundos de video podemos formar impresiones que coinciden con otros juicios.", "r": "b", "e": "Son las rebanadas finas de Ambady."},
  {"t": "Dos minutos de pose de poder cambian las hormonas.", "r": "a", "e": "Las réplicas no lo confirmaron."}
  ]);
  LAB.quiz("consumo-mitos", [
  {"t": "Siempre conviene tener la mayor cantidad posible de opciones.", "r": "a", "e": "Schwartz mostró que el exceso puede generar insatisfacción, aunque el efecto varía."},
  {"t": "Valoramos más lo que armamos nosotros mismos.", "r": "b", "e": "Es el efecto IKEA."},
  {"t": "Una opción que nadie elige puede cambiar lo que elegimos.", "r": "b", "e": "Es el efecto señuelo."},
  {"t": "Los chicos de cuatro años entienden que la publicidad busca convencerlos.", "r": "a", "e": "Eso suele aparecer hacia los siete u ocho años."},
  {"t": "Los mensajes subliminales en el cine hicieron vender más gaseosas.", "r": "a", "e": "Esa historia fue inventada."}
  ]);
  LAB.quiz("videojuegos-mitos", [
  {"t": "Los videojuegos violentos son una causa probada de la violencia criminal.", "r": "a", "e": "La evidencia no lo respalda."},
  {"t": "Los juegos de acción pueden mejorar algunas capacidades de atención visual.", "r": "b", "e": "Lo mostraron Green y Bavelier."},
  {"t": "Jugar muchas horas ya es un trastorno.", "r": "a", "e": "La OMS mira la pérdida de control y el daño."},
  {"t": "Agregar puntos y medallas siempre aumenta la motivación.", "r": "a", "e": "Puede reducir el interés propio."},
  {"t": "Hay videojuegos que se prueban en ensayos clínicos como tratamientos.", "r": "b", "e": "Como SPARX o EndeavorRx."}
  ]);
  LAB.quiz("ciudad-mitos", [
  {"t": "El Universo 25 demuestra que la humanidad colapsará por superpoblación.", "r": "a", "e": "Los humanos tienen culturas y recursos que cambian la ecuación."},
  {"t": "Aunque nos acostumbremos al ruido, el cuerpo sigue reaccionando.", "r": "b", "e": "Lo muestran los estudios sobre el sueño."},
  {"t": "La política de tolerancia cero explica por completo la baja del delito en Nueva York.", "r": "a", "e": "El delito también bajó en ciudades sin esa política."},
  {"t": "Crecer en la ciudad se asocia con más riesgo de psicosis.", "r": "b", "e": "Lo muestran varios metaanálisis."},
  {"t": "Los espacios que nadie siente propios tienden a deteriorarse más.", "r": "b", "e": "Es la idea del espacio defendible."}
  ]);
  LAB.quiz("guerra-mitos", [
  {"t": "El trauma de guerra es una muestra de cobardía.", "r": "a", "e": "Rivers y la psiquiatría posterior mostraron que es una reacción a experiencias extremas."},
  {"t": "El estrés postraumático se incluyó en el DSM en 1980, en parte por la lucha de veteranos de Vietnam.", "r": "b", "e": "Así fue."},
  {"t": "El daño moral se centra en la culpa y la traición más que en el miedo.", "r": "b", "e": "Según Shay y Litz."},
  {"t": "Está comprobado que solo el 15 % de los soldados disparaba en la Segunda Guerra.", "r": "a", "e": "Los datos de Marshall fueron cuestionados."},
  {"t": "El apoyo social después del trauma protege del estrés postraumático.", "r": "b", "e": "Es uno de los factores más fuertes."}
  ]);
  LAB.quiz("pobreza-mitos", [
  {"t": "Las personas pobres gastan las transferencias de dinero en vicios.", "r": "a", "e": "Los estudios no encuentran aumentos importantes en ese gasto."},
  {"t": "La pobreza infantil implica varios riesgos al mismo tiempo.", "r": "b", "e": "Lo mostró Gary Evans."},
  {"t": "Las diferencias asociadas a la pobreza en el desarrollo son fijas e irreversibles.", "r": "a", "e": "Reflejan el ambiente y pueden cambiar."},
  {"t": "La aporofobia es el rechazo a las personas pobres.", "r": "b", "e": "La palabra la acuñó Adela Cortina."},
  {"t": "La relación entre pobreza y depresión va en ambos sentidos.", "r": "b", "e": "Según la revisión de Ridley y colegas."}
  ]);
  LAB.quiz("juego-mitos", [
  {"t": "Jugar es una pérdida de tiempo para los adultos.", "r": "a", "e": "El juego se asocia con bienestar y creatividad."},
  {"t": "El juego brusco casi siempre termina en peleas reales.", "r": "a", "e": "Pellegrini encontró que en la mayoría de los casos no."},
  {"t": "En el juego simbólico, los chicos aprenden a separar el significado del objeto.", "r": "b", "e": "Según Vygotsky."},
  {"t": "Los animales también juegan.", "r": "b", "e": "Por eso Huizinga dice que el juego es anterior a la cultura."},
  {"t": "Está probado que la falta de juego libre causa la ansiedad infantil.", "r": "a", "e": "Gray lo propone como hipótesis; los datos son correlacionales."}
  ]);
  LAB.quiz("ia-mitos", [
  {"t": "Después de ver equivocarse a un algoritmo, solemos desconfiar de él aunque sea más preciso que una persona.", "r": "b", "e": "Es la aversión a los algoritmos."},
  {"t": "Un chatbot puede reemplazar por completo a un psicólogo.", "r": "a", "e": "Puede complementar, no reemplazar."},
  {"t": "Las personas solas tienden más a atribuir mente a las máquinas.", "r": "b", "e": "Según Epley y colegas."},
  {"t": "Si un sistema automático funcionó bien mucho tiempo, conviene dejar de vigilarlo.", "r": "a", "e": "Es la complacencia que describió Parasuraman."},
  {"t": "Turing propuso evaluar si una máquina puede pasar por humana en una conversación.", "r": "b", "e": "Es el juego de la imitación."}
  ]);
  LAB.quiz("extremos-mitos", [
  {"t": "Los ambientes extremos solo tienen efectos negativos.", "r": "a", "e": "También pueden fortalecer y unir."},
  {"t": "Sin estímulos, la mente puede generar alucinaciones.", "r": "b", "e": "Lo mostraron los estudios de McGill."},
  {"t": "En Mars-500 todos los tripulantes reaccionaron igual.", "r": "a", "e": "Las respuestas fueron muy distintas."},
  {"t": "La información clara reduce el malestar en las cuarentenas.", "r": "b", "e": "Según la revisión de Brooks."},
  {"t": "En la expedición de Shackleton murieron la mayoría de los hombres.", "r": "a", "e": "Todos sobrevivieron."}
  ]);
  LAB.quiz("multitudes-mitos", [
  {"t": "En la multitud, las personas pierden la razón y actúan sin lógica.", "r": "a", "e": "Reicher mostró que actúan según una identidad compartida."},
  {"t": "El anonimato refuerza las normas del grupo, sean agresivas o solidarias.", "r": "b", "e": "Según el metaanálisis de Postmes y Spears."},
  {"t": "En Hillsborough, la tragedia fue causada por hinchas violentos.", "r": "a", "e": "Las investigaciones mostraron fallas policiales y del estadio."},
  {"t": "Compartir emociones en un festejo puede aumentar el bienestar.", "r": "b", "e": "Lo muestran los estudios sobre efervescencia colectiva."},
  {"t": "Tratar a toda una multitud como peligrosa puede hacer escalar el conflicto.", "r": "b", "e": "Según Stott y Reicher."}
  ]);
  LAB.quiz("rumor-mitos", [
  {"t": "Al pasar de boca en boca, un rumor tiende a adaptarse a los prejuicios del grupo.", "r": "b", "e": "Lo mostraron Allport y Postman."},
  {"t": "Todo chisme es dañino.", "r": "a", "e": "También puede proteger la cooperación."},
  {"t": "Las noticias falsas se difundieron en Twitter más rápido que las verdaderas.", "r": "b", "e": "Según Vosoughi y colegas."},
  {"t": "Lo que nos entristece se comparte más que lo que nos indigna.", "r": "a", "e": "Se comparte más lo que genera alta activación."},
  {"t": "Los rumores crecen cuando falta información clara.", "r": "b", "e": "Según DiFonzo y Bordia."}
  ]);
  LAB.quiz("inteligencia-mitos", [
  {"t": "Los chicos del estudio de Terman se volvieron casi todos genios eminentes.", "r": "a", "e": "A la mayoría le fue bien, pero pocos fueron eminentes."},
  {"t": "El CI de desviación compara a una persona con otras de su edad.", "r": "b", "e": "Fue la propuesta de Wechsler."},
  {"t": "La inteligencia de los 11 años se relaciona con la de los 77.", "r": "b", "e": "Lo mostró Deary con el censo escocés."},
  {"t": "Los chicos con altas capacidades siempre tienen buenas notas.", "r": "a", "e": "Pueden aburrirse y tener bajo rendimiento."},
  {"t": "Los test de CI miden la creatividad y la sabiduría.", "r": "a", "e": "No miden esas capacidades."}
  ]);
  LAB.quiz("atraccion-mitos", [
  {"t": "Los opuestos se atraen más que los parecidos.", "r": "a", "e": "La evidencia apoya más la similitud."},
  {"t": "En un primer encuentro, el atractivo físico pesa mucho.", "r": "b", "e": "Lo mostró el baile de Walster."},
  {"t": "Las caras promediadas por computadora suelen parecer atractivas.", "r": "b", "e": "Lo mostró Langlois."},
  {"t": "Vivir cerca de alguien no influye en hacerse amigos.", "r": "a", "e": "La proximidad influye mucho."},
  {"t": "Suponemos que las personas atractivas son más sociables.", "r": "b", "e": "Es el estereotipo «lo bello es bueno»."}
  ]);
  LAB.quiz("sentidos-mitos", [
  {"t": "Tenemos solo cinco sentidos.", "r": "a", "e": "También están la propiocepción, el equilibrio y la interocepción."},
  {"t": "Los recuerdos evocados por olores suelen ser muy emotivos.", "r": "b", "e": "Lo mostró Rachel Herz."},
  {"t": "Todos percibimos el amargo con la misma intensidad.", "r": "a", "e": "Bartoshuk describió a los supercatadores."},
  {"t": "La piel tiene fibras que responden especialmente a las caricias lentas.", "r": "b", "e": "Son las fibras C táctiles."},
  {"t": "Perder el olfato no afecta el ánimo.", "r": "a", "e": "Se asocia con síntomas depresivos."}
  ]);
  LAB.quiz("arrepentimiento-mitos", [
  {"t": "A largo plazo, solemos arrepentirnos más de lo que no hicimos.", "r": "b", "e": "Lo encontraron Gilovich y Medvec."},
  {"t": "Los medallistas de plata parecen siempre más felices que los de bronce.", "r": "a", "e": "El estudio de 1992 encontró lo contrario."},
  {"t": "El pensamiento contrafáctico puede ayudar a prepararnos para el futuro.", "r": "b", "e": "Es la propuesta de Neal Roese."},
  {"t": "Perder algo «por poco» suele doler más.", "r": "b", "e": "Es la heurística de simulación."},
  {"t": "Los cinco arrepentimientos de Bronnie Ware vienen de un estudio científico grande.", "r": "a", "e": "Son un testimonio personal."}
  ]);
  LAB.quiz("genes-mitos", [
  {"t": "Si un rasgo es muy heredable, no se puede cambiar.", "r": "a", "e": "La altura es heredable y aumentó con la nutrición."},
  {"t": "La heredabilidad describe diferencias en una población, no en una persona.", "r": "b", "e": "Es una medida de poblaciones."},
  {"t": "Hay un único gen que causa la depresión.", "r": "a", "e": "Intervienen miles de variantes con efectos pequeños, y el ambiente."},
  {"t": "La desnutrición antes de nacer puede dejar efectos durante décadas.", "r": "b", "e": "Lo mostró el invierno del hambre holandés."},
  {"t": "El autocontrol en la infancia se asoció con la salud adulta en el estudio Dunedin.", "r": "b", "e": "Según Moffitt y colegas."}
  ]);
  LAB.quiz("magia-mitos", [
  {"t": "La magia funciona sobre todo porque las manos son más rápidas que el ojo.", "r": "a", "e": "Binet mostró que importa más la atención."},
  {"t": "Podemos mirar directamente un truco y no verlo.", "r": "b", "e": "Lo mostró Gustav Kuhn."},
  {"t": "Si siento que elegí libremente, nadie influyó en mi elección.", "r": "a", "e": "El forzaje muestra lo contrario."},
  {"t": "Houdini usó la magia para desenmascarar a médiums.", "r": "b", "e": "Lo hizo en los años veinte."},
  {"t": "Alguien ganó el premio de un millón de James Randi.", "r": "a", "e": "Nadie lo ganó."}
  ]);
  LAB.quiz("supersticion-mitos", [
  {"t": "Solo las personas sin educación son supersticiosas.", "r": "a", "e": "Rozin mostró pensamiento mágico en universitarios."},
  {"t": "Las supersticiones aumentan en situaciones de incertidumbre.", "r": "b", "e": "Lo observó Malinowski."},
  {"t": "Está comprobado que los amuletos mejoran el rendimiento.", "r": "a", "e": "Las réplicas no lo confirmaron."},
  {"t": "Elegir uno mismo el número de lotería aumenta la sensación de que se puede ganar.", "r": "b", "e": "Es la ilusión de control."},
  {"t": "Los chicos no distinguen fantasía y realidad hasta la adolescencia.", "r": "a", "e": "Lo distinguen mucho antes."}
  ]);
  LAB.quiz("azar-mitos", [
  {"t": "Si la ruleta salió negro muchas veces, el rojo se vuelve más probable.", "r": "a", "e": "Es la falacia del jugador: cada tirada es independiente."},
  {"t": "Los premios impredecibles enganchan más que los premios seguros.", "r": "b", "e": "Es el refuerzo intermitente de razón variable."},
  {"t": "Un casi acierto indica que voy a ganar pronto.", "r": "a", "e": "Es un resultado perdedor, sin relación con el siguiente."},
  {"t": "La ludopatía está reconocida como una adicción.", "r": "b", "e": "El DSM-5 la incluyó en 2013."},
  {"t": "Saber mucho de fútbol asegura ganar en las apuestas deportivas.", "r": "a", "e": "El azar y las cuotas hacen que la casa gane a largo plazo."}
  ]);
  LAB.quiz("hermanos-mitos", [
  {"t": "Los hijos únicos son, en general, más egoístas que los demás.", "r": "a", "e": "Falbo y Polit no encontraron eso."},
  {"t": "La percepción de trato desigual de los padres alimenta la rivalidad.", "r": "b", "e": "Lo muestran varios estudios."},
  {"t": "Los hermanos se parecen sobre todo porque comparten la misma casa.", "r": "a", "e": "El ambiente no compartido pesa más."},
  {"t": "Los chicos aprenden a entender a otros en la relación con sus hermanos.", "r": "b", "e": "Lo mostró Judy Dunn."},
  {"t": "En la vejez, muchos hermanos se acercan y se apoyan.", "r": "b", "e": "Lo encontró Victor Cicirelli."}
  ]);
  LAB.quiz("divorcio-mitos", [
  {"t": "El divorcio siempre deja a los chicos con problemas graves.", "r": "a", "e": "Hetherington encontró que la mayoría se adapta bien."},
  {"t": "El conflicto intenso entre los padres daña más que la separación en sí.", "r": "b", "e": "Lo mostraron Emery y Amato."},
  {"t": "Para un buen divorcio hay que ser amigos de la ex pareja.", "r": "a", "e": "Alcanza con colaborar en la crianza."},
  {"t": "Las separaciones después de los 50 aumentaron en las últimas décadas.", "r": "b", "e": "Es el divorcio gris."},
  {"t": "El derecho argentino reconoce la figura del progenitor afín.", "r": "b", "e": "Desde el Código Civil y Comercial de 2015."}
  ]);
  LAB.quiz("lectura-mitos", [
  {"t": "El cerebro tiene un circuito innato para leer.", "r": "a", "e": "Cada cerebro debe construirlo."},
  {"t": "Leer un fragmento de literatura aumenta la empatía al instante.", "r": "a", "e": "Las réplicas no lo confirmaron."},
  {"t": "Para textos informativos, el papel tiene una pequeña ventaja en comprensión.", "r": "b", "e": "Según el metaanálisis de Delgado y colegas."},
  {"t": "Releer es la mejor forma de estudiar.", "r": "a", "e": "Intentar recordar sin mirar funciona mejor."},
  {"t": "Leerles a los bebés tiene sentido aunque no entiendan las palabras.", "r": "b", "e": "Aporta vínculo, voz y lenguaje."}
  ]);
  LAB.quiz("objetos-mitos", [
  {"t": "Guardar muchas cosas siempre es un trastorno.", "r": "a", "e": "Solo cuando genera malestar intenso y espacios inutilizables."},
  {"t": "Valoramos más un objeto cuando ya es nuestro.", "r": "b", "e": "Es el efecto dotación."},
  {"t": "Coleccionar suele ser una actividad saludable.", "r": "b", "e": "Da placer, conocimiento y vínculos."},
  {"t": "Hay que ordenar las cosas de un ser querido que murió lo antes posible.", "r": "a", "e": "No hay un tiempo correcto."},
  {"t": "El trastorno por acumulación se trata con limpiezas forzadas.", "r": "a", "e": "Suelen fracasar; se trata con terapia específica."}
  ]);
  LAB.quiz("abuelos-mitos", [
  {"t": "Cuidar nietos todos los días siempre mejora la salud de los abuelos.", "r": "a", "e": "En exceso se asoció con peor rendimiento cognitivo."},
  {"t": "Las abuelas pudieron haber ayudado a la supervivencia de los nietos en la evolución.", "r": "b", "e": "Es la hipótesis de la abuela."},
  {"t": "Hay una sola manera correcta de ser abuelo.", "r": "a", "e": "Neugarten describió varios estilos."},
  {"t": "Conocer la historia familiar se asocia con más resiliencia en los chicos.", "r": "b", "e": "Según Duke y Fivush."},
  {"t": "Los abuelos involucrados pueden proteger a los nietos en familias con dificultades.", "r": "b", "e": "Lo encontraron los estudios de Oxford."}
  ]);
  LAB.quiz("llanto-mitos", [
  {"t": "Muchos animales derraman lágrimas de emoción como los humanos.", "r": "a", "e": "Las lágrimas emocionales parecen exclusivas de los humanos."},
  {"t": "Llorar alivia más cuando alguien nos acompaña.", "r": "b", "e": "Lo encontraron Bylsma y colegas."},
  {"t": "Alzar a un bebé que llora lo malcría.", "r": "a", "e": "Responder al llanto da seguridad."},
  {"t": "Las caras con lágrimas despiertan más ganas de ayudar.", "r": "b", "e": "Funcionan como señal social."},
  {"t": "No poder llorar en un duelo significa no querer a la persona.", "r": "a", "e": "Cada uno expresa el dolor de forma distinta."}
  ]);
  LAB.quiz("carcel-mitos", [
  {"t": "El confinamiento solitario prolongado no tiene efectos psicológicos serios.", "r": "a", "e": "Causa daños graves; la ONU lo limita."},
  {"t": "Los trastornos mentales son mucho más frecuentes en las cárceles.", "r": "b", "e": "Lo mostraron las revisiones de Fazel."},
  {"t": "En el estudio de la BBC, los guardias se volvieron tiránicos de forma automática.", "r": "a", "e": "Dudaban del rol; los prisioneros se organizaron."},
  {"t": "Mantener el contacto con un padre preso puede proteger a los chicos.", "r": "b", "e": "Cuando es seguro, suele ayudar."},
  {"t": "Quienes dejan de delinquir suelen construir un relato de redención.", "r": "b", "e": "Lo encontró Shadd Maruna."}
  ]);
  LAB.quiz("cine-mitos", [
  {"t": "Los spoilers siempre arruinan el disfrute de una historia.", "r": "a", "e": "En un estudio, los cuentos con spoiler se disfrutaron más."},
  {"t": "Al ver la misma película, los cerebros del público pueden sincronizarse.", "r": "b", "e": "Lo encontró Uri Hasson."},
  {"t": "El contexto puede cambiar cómo interpretamos una misma cara.", "r": "b", "e": "Es el efecto Kuleshov."},
  {"t": "A quienes les gusta el terror suelen disfrutar más con un miedo extremo.", "r": "a", "e": "El disfrute era mayor con miedo intermedio."},
  {"t": "Perderse en una historia puede cambiar nuestras creencias.", "r": "b", "e": "Es el transporte narrativo."}
  ]);
  LAB.quiz("perdon-mitos", [
  {"t": "Perdonar significa olvidar lo que pasó.", "r": "a", "e": "Se puede perdonar y recordar."},
  {"t": "Pensar en una ofensa con rencor puede aumentar la frecuencia cardíaca.", "r": "b", "e": "Lo encontró Witvliet."},
  {"t": "Vengarse suele hacernos sentir mucho mejor.", "r": "a", "e": "En el estudio de Carlsmith, quienes castigaron se sintieron peor."},
  {"t": "En una disculpa, reconocer la responsabilidad es clave.", "r": "b", "e": "Fue el componente más valorado."},
  {"t": "Si perdonás a alguien, tenés que volver a la relación.", "r": "a", "e": "Perdonar no es reconciliarse."}
  ]);
  LAB.quiz("nombres-mitos", [
  {"t": "Las personas tienden a preferir las letras de su propio nombre.", "r": "b", "e": "Es el efecto de la letra del nombre."},
  {"t": "Está demostrado que el nombre determina la profesión.", "r": "a", "e": "Simonsohn mostró que esos efectos eran dudosos."},
  {"t": "Currículums iguales con distinto nombre pueden recibir distinta respuesta.", "r": "b", "e": "Lo mostraron Bertrand y Mullainathan."},
  {"t": "Podemos detectar nuestro nombre en un mensaje que no estamos atendiendo.", "r": "b", "e": "Lo encontró Moray en 1959."},
  {"t": "Un apodo es inofensivo si quien lo dice no tiene mala intención.", "r": "a", "e": "Importa cómo lo vive quien lo recibe."}
  ]);
  LAB.quiz("lugar-mitos", [
  {"t": "La palabra nostalgia nació para describir a soldados lejos de casa.", "r": "b", "e": "La acuñó Johannes Hofer en 1688."},
  {"t": "Las mudanzas en la infancia afectan igual a todos los chicos.", "r": "a", "e": "Oishi encontró efectos sobre todo en introvertidos."},
  {"t": "La confianza entre vecinos puede asociarse con menos violencia.", "r": "b", "e": "Es la eficacia colectiva de Sampson."},
  {"t": "Densidad y hacinamiento son lo mismo.", "r": "a", "e": "El hacinamiento es la experiencia subjetiva de falta de espacio."},
  {"t": "Perder un lugar querido puede vivirse como un duelo.", "r": "b", "e": "El apego al lugar lo explica."}
  ]);
  LAB.quiz("espera-mitos", [
  {"t": "El tiempo vacío parece más largo que el ocupado.", "r": "b", "e": "Es el primer principio de Maister."},
  {"t": "Prepararse para lo peor alivia el golpe si la noticia es mala.", "r": "a", "e": "Sweeny encontró que no amortigua y aumenta el malestar."},
  {"t": "La intolerancia a la incertidumbre se relaciona con la ansiedad generalizada.", "r": "b", "e": "Lo propusieron Dugas y Ladouceur."},
  {"t": "La paciencia es un rasgo fijo que no se puede cambiar.", "r": "a", "e": "Schnitker mostró que se puede entrenar."},
  {"t": "Buscar síntomas en internet suele calmar la ansiedad durante la espera.", "r": "a", "e": "Suele aumentarla."}
  ]);
  LAB.quiz("voz-mitos", [
  {"t": "El cerebro tiene áreas que responden especialmente a la voz humana.", "r": "b", "e": "Las describió Pascal Belin."},
  {"t": "Un mensaje de texto calma tanto como escuchar la voz de un ser querido.", "r": "a", "e": "En el estudio de Seltzer, los mensajes no bajaron el cortisol."},
  {"t": "Llamar a un amigo suele ser mucho más incómodo de lo que esperamos.", "r": "a", "e": "Kumar y Epley encontraron que no es más incómodo."},
  {"t": "Hablarle a un bebé con tono agudo y cantado lo ayuda a aprender.", "r": "b", "e": "Es el habla dirigida al bebé."},
  {"t": "Escuchar voces siempre indica un trastorno grave.", "r": "a", "e": "Muchas personas las escuchan sin un trastorno."}
  ]);
  LAB.quiz("rituales-mitos", [
  {"t": "Quien recibe un regalo suele valorar mucho el precio.", "r": "a", "e": "Flynn y Adams encontraron que lo valora menos de lo que cree quien regala."},
  {"t": "Los regalos de experiencias pueden acercar más que los objetos.", "r": "b", "e": "Lo encontraron Chan y Mogilner."},
  {"t": "Los rituales solo funcionan si se cree en algo sobrenatural.", "r": "a", "e": "Funcionan aun sin creencias religiosas."},
  {"t": "Un ritual breve antes de un desafío puede reducir la ansiedad.", "r": "b", "e": "Lo mostró Alison Wood Brooks."},
  {"t": "Según Mauss, el don implica dar, recibir y devolver.", "r": "b", "e": "Es la triple obligación del don."}
  ]);
  LAB.quiz("orgullo-mitos", [
  {"t": "Todo orgullo es negativo.", "r": "a", "e": "Tracy distinguió el orgullo auténtico, que es sano, del arrogante."},
  {"t": "Atletas ciegos de nacimiento hacen el gesto de victoria al ganar.", "r": "b", "e": "Lo encontraron Tracy y Matsumoto."},
  {"t": "Ser humilde es tener baja autoestima.", "r": "a", "e": "La humildad es una visión realista, no menospreciarse."},
  {"t": "La envidia puede motivarnos a mejorar.", "r": "b", "e": "Es la envidia benigna."},
  {"t": "La humildad intelectual se asocia con evaluar mejor la evidencia.", "r": "b", "e": "Lo encontró Mark Leary."}
  ]);
  LAB.quiz("ocio-mitos", [
  {"t": "Tener un hobby se asocia con más bienestar en personas mayores.", "r": "b", "e": "Lo encontraron Mak y colegas en 16 países."},
  {"t": "Creer que el ocio es pérdida de tiempo no afecta el disfrute.", "r": "a", "e": "Tonietto encontró que lo reduce."},
  {"t": "Dejar de pensar en el trabajo fuera de horario ayuda a recuperarse.", "r": "b", "e": "Es la desconexión psicológica."},
  {"t": "Mirar televisión suele generar muchas experiencias de flujo.", "r": "a", "e": "Csikszentmihalyi encontró pocas."},
  {"t": "El ocio serio implica perseverancia, habilidades e identidad.", "r": "b", "e": "Así lo describió Stebbins."}
  ]);
  LAB.quiz("secretos-mitos", [
  {"t": "Lo que más pesa de un secreto es pensar en él a solas.", "r": "b", "e": "Lo encontró Michael Slepian."},
  {"t": "Privacidad y secreto son lo mismo.", "r": "a", "e": "La privacidad no implica engañar."},
  {"t": "Enseñar a los chicos a distinguir sorpresas de secretos malos los protege.", "r": "b", "e": "Es parte de la prevención del abuso."},
  {"t": "Los secretos familiares no afectan a quienes no los conocen.", "r": "a", "e": "Suelen percibir que algo no se dice."},
  {"t": "El secreto profesional en terapia tiene excepciones cuando hay riesgo.", "r": "b", "e": "Por ejemplo, riesgo inminente para la vida."}
  ]);
  LAB.quiz("gestos-mitos", [
  {"t": "La sonrisa auténtica suele involucrar los músculos alrededor de los ojos.", "r": "b", "e": "Lo observó Duchenne."},
  {"t": "No contagiarse el bostezo indica falta de empatía.", "r": "a", "e": "La relación con la empatía es débil."},
  {"t": "No podemos hacernos cosquillas porque el cerebro predice la sensación.", "r": "b", "e": "Lo mostró Blakemore."},
  {"t": "El beso romántico en la boca aparece en todas las culturas.", "r": "a", "e": "Jankowiak no lo encontró en la mayoría."},
  {"t": "El efecto de sonreír sobre el ánimo es enorme.", "r": "a", "e": "Existe, pero es pequeño."}
  ]);
  LAB.quiz("lenguas-mitos", [
  {"t": "Al decidir en una lengua extranjera, mostramos menos algunos sesgos.", "r": "b", "e": "Es el efecto de la lengua extranjera."},
  {"t": "Las malas palabras en la lengua materna suelen generar más activación emocional.", "r": "b", "e": "Lo midió Catherine Harris."},
  {"t": "Decir malas palabras nunca ayuda con el dolor.", "r": "a", "e": "Stephens encontró que aumentaban la tolerancia."},
  {"t": "Hablar la lengua familiar en casa retrasa a los chicos en la escuela.", "r": "a", "e": "Pueden aprender ambas."},
  {"t": "Los bilingües pueden expresar rasgos distintos según la lengua.", "r": "b", "e": "Es el cambio de marco cultural."}
  ]);
  LAB.quiz("lateralidad-mitos", [
  {"t": "Alrededor del 10 % de las personas es zurda.", "r": "b", "e": "Según el metaanálisis de Papadatou-Pastou."},
  {"t": "Los zurdos son más creativos e inteligentes.", "r": "a", "e": "No hay evidencia sólida."},
  {"t": "Existe un único gen que determina ser zurdo.", "r": "a", "e": "Influyen muchos genes, el ambiente y el azar."},
  {"t": "Hay más zurdos en deportes de enfrentamiento directo.", "r": "b", "e": "Por la ventaja de ser pocos."},
  {"t": "La mayoría de las madres sostiene al bebé del lado izquierdo.", "r": "b", "e": "Lo observó Lee Salk."}
  ]);
  LAB.quiz("ritmos-mitos", [
  {"t": "El clima afecta el ánimo de todas las personas por igual.", "r": "a", "e": "Varía mucho entre personas."},
  {"t": "La terapia de luz mostró eficacia en la depresión estacional.", "r": "b", "e": "En estudios controlados."},
  {"t": "Ser búho es una forma de pereza.", "r": "a", "e": "Es un cronotipo con base biológica."},
  {"t": "Los días más calurosos se asocian con más violencia.", "r": "b", "e": "Lo estudió Craig Anderson."},
  {"t": "El reloj biológico funciona aunque no veamos la luz del sol.", "r": "b", "e": "Lo mostró Siffre en la cueva."}
  ]);
  LAB.quiz("transito-mitos", [
  {"t": "La mayoría de los conductores se cree mejor que el promedio.", "r": "b", "e": "Lo encontró Svenson."},
  {"t": "Con manos libres, hablar por teléfono no distrae.", "r": "a", "e": "Strayer encontró que la conversación distrae."},
  {"t": "Muchas horas sin dormir pueden afectar tanto como el alcohol.", "r": "b", "e": "Lo mostraron Williamson y Feyer."},
  {"t": "Tocar bocina descarga el enojo y calma.", "r": "a", "e": "Expresarlo agresivamente suele aumentarlo."},
  {"t": "Los peatones cruzan menos en rojo si otros están esperando.", "r": "b", "e": "Lo observó Rosenbloom."}
  ]);
  LAB.quiz("confianza-mitos", [
  {"t": "Las personas que confían más son más fáciles de engañar.", "r": "a", "e": "Rotter encontró que no."},
  {"t": "En el juego de la confianza, la mayoría envía algo a un desconocido.", "r": "b", "e": "Lo encontraron Berg y colegas."},
  {"t": "Está demostrado que la oxitocina inhalada aumenta la confianza.", "r": "a", "e": "Las réplicas fallaron."},
  {"t": "Las billeteras con dinero se devolvieron más que las vacías.", "r": "b", "e": "Lo encontró Cohn en 40 países."},
  {"t": "Una disculpa repara igual cualquier tipo de falla.", "r": "a", "e": "Funciona peor en fallas de integridad."}
  ]);
  LAB.quiz("gratitud-mitos", [
  {"t": "Anotar cosas por las que estás agradecido se asoció con más bienestar.", "r": "b", "e": "Lo encontraron Emmons y McCullough."},
  {"t": "La visita de gratitud tiene un efecto inmediato fuerte que dura años sin hacer nada.", "r": "a", "e": "El efecto se disipó en alrededor de un mes."},
  {"t": "Solemos subestimar cuánto alegra a otro una carta de gratitud.", "r": "b", "e": "Lo encontraron Kumar y Epley."},
  {"t": "Los efectos de los ejercicios de gratitud son enormes.", "r": "a", "e": "Los metaanálisis muestran efectos modestos."},
  {"t": "Decir «deberías estar agradecido» siempre ayuda a quien sufre.", "r": "a", "e": "Puede invalidar su malestar."}
  ]);
  LAB.quiz("canto-mitos", [
  {"t": "Cantar en grupo generó cercanía más rápido que otras actividades.", "r": "b", "e": "Lo encontraron Pearce y Dunbar."},
  {"t": "Las canciones de cuna solo se reconocen dentro de la propia cultura.", "r": "a", "e": "Mehr encontró que se reconocen entre culturas."},
  {"t": "Los bebés se mantienen calmos más tiempo con canto que con habla.", "r": "b", "e": "Lo encontraron Corbeil, Trehub y Peretz."},
  {"t": "La mayoría de las personas sin formación desafina.", "r": "a", "e": "Dalla Bella encontró que la mayoría canta afinado."},
  {"t": "Algunas personas con afasia pueden cantar palabras que no pueden decir.", "r": "b", "e": "Es la base de la entonación melódica."}
  ]);
  LAB.quiz("apuro-mitos", [
  {"t": "Solemos subestimar cuánto tiempo nos llevará una tarea.", "r": "b", "e": "Es la falacia de la planificación."},
  {"t": "Llegar tarde significa lo mismo en todas las culturas.", "r": "a", "e": "Levine encontró diferencias importantes."},
  {"t": "La impuntualidad crónica siempre es falta de interés.", "r": "a", "e": "Muchas veces es un error de cálculo."},
  {"t": "Dedicar tiempo a otros puede hacernos sentir que tenemos más tiempo.", "r": "b", "e": "Lo encontró Mogilner."},
  {"t": "En las ciudades más grandes se camina más rápido.", "r": "b", "e": "Lo encontraron los Bornstein."}
  ]);
  LAB.quiz("mesa-mitos", [
  {"t": "Las comidas familiares frecuentes se asociaron con mejor alimentación en chicos.", "r": "b", "e": "Lo encontraron Hammons y Fiese."},
  {"t": "Comer frente a una pantalla no cambia nada en lo que comemos.", "r": "a", "e": "Robinson encontró que aumenta lo que comemos después."},
  {"t": "La comida reconfortante puede reducir la sensación de soledad.", "r": "b", "e": "Lo encontraron Troisi y Gabriel."},
  {"t": "Los estudios de Wansink sobre platos chicos siguen siendo evidencia sólida.", "r": "a", "e": "Muchos fueron retractados."},
  {"t": "Comer solo siempre es un problema.", "r": "a", "e": "Depende de si refleja aislamiento no deseado."}
  ]);
  LAB.quiz("tatuajes-mitos", [
  {"t": "Los tatuajes existen desde hace miles de años.", "r": "b", "e": "Ötzi los tenía hace más de 5.000 años."},
  {"t": "Tatuarse indica baja autoestima.", "r": "a", "e": "Los estudios no lo muestran."},
  {"t": "Después de tatuarse, algunas personas reportan menos ansiedad por su apariencia.", "r": "b", "e": "Lo encontró Swami."},
  {"t": "Un estudio de 2019 en Estados Unidos encontró grandes diferencias salariales por tener tatuajes.", "r": "a", "e": "French y colegas no las encontraron."},
  {"t": "Solemos subestimar cuánto vamos a cambiar en el futuro.", "r": "b", "e": "Es la ilusión del fin de la historia."}
  ]);
  LAB.quiz("silencio-mitos", [
  {"t": "Unos pocos segundos de silencio en una conversación pueden generar sensación de rechazo.", "r": "b", "e": "Lo encontró Koudenburg."},
  {"t": "La ley del hielo es una forma sana de evitar conflictos.", "r": "a", "e": "El patrón de demanda y retirada se asocia con menos satisfacción."},
  {"t": "Ser ignorado en un juego por computadora no afecta a nadie.", "r": "a", "e": "Cyberball mostró que duele."},
  {"t": "El mutismo selectivo es un capricho del chico.", "r": "a", "e": "Es un trastorno de ansiedad."},
  {"t": "Los retiros de meditación intensivos pueden traer experiencias difíciles.", "r": "b", "e": "Lo documentaron Lindahl y Britton."}
  ]);
  LAB.quiz("fechas-mitos", [
  {"t": "Después de fechas como año nuevo o un cumpleaños, más personas intentan cambiar.", "r": "b", "e": "Es el efecto nuevo comienzo."},
  {"t": "Los propósitos de año nuevo nunca funcionan.", "r": "a", "e": "Norcross encontró que muchos los mantenían."},
  {"t": "A los 29 o 39 años las personas se preguntan más por el sentido de su vida.", "r": "b", "e": "Lo encontraron Alter y Hershfield."},
  {"t": "El «Blue Monday» tiene base científica.", "r": "a", "e": "Surgió de una campaña publicitaria."},
  {"t": "Sentirse mal cerca del aniversario de una pérdida es frecuente.", "r": "b", "e": "Son las reacciones de aniversario."}
  ]);
  LAB.quiz("hinchas-mitos", [
  {"t": "Tras una victoria, más estudiantes usaban ropa de su universidad.", "r": "b", "e": "Lo encontró Cialdini."},
  {"t": "Hinchas de distintos equipos ven las mismas infracciones en un partido.", "r": "a", "e": "Hastorf y Cantril encontraron lo contrario."},
  {"t": "La testosterona de los hinchas puede cambiar según gane o pierda su equipo.", "r": "b", "e": "Lo midió Bernhardt."},
  {"t": "Los partidos del Mundial no afectan la salud cardíaca.", "r": "a", "e": "Wilbert-Lampen encontró más emergencias."},
  {"t": "Identificarse con un equipo local se asocia con más conexión social.", "r": "b", "e": "Lo propuso Wann."}
  ]);
  LAB.quiz("estatura-mitos", [
  {"t": "Las personas más altas tienden a ganar algo más, en promedio.", "r": "b", "e": "Lo encontraron Judge y Cable."},
  {"t": "Napoleón era muy bajo para su época.", "r": "a", "e": "Medía alrededor de 1,69 m, una estatura promedio."},
  {"t": "El estatus atribuido a alguien puede hacerlo parecer más alto.", "r": "b", "e": "Lo mostró Paul Wilson."},
  {"t": "Los chicos bajos tienen muchos más problemas psicológicos.", "r": "a", "e": "Los estudios en la comunidad no lo encontraron."},
  {"t": "Está demostrado que los varones bajos son más agresivos.", "r": "a", "e": "El complejo de Napoleón tiene poco apoyo."}
  ]);
  LAB.quiz("suegros-mitos", [
  {"t": "La relación entre suegra y nuera suele ser la más tensa de la familia política.", "r": "b", "e": "Lo encontraron Duvall y Apter."},
  {"t": "Sentir cariño y molestia a la vez hacia los suegros es raro.", "r": "a", "e": "La ambivalencia es frecuente."},
  {"t": "Suele funcionar mejor que cada uno ponga límites con su propia familia.", "r": "b", "e": "Lo recomiendan muchos terapeutas."},
  {"t": "Los cuatro abuelos suelen involucrarse por igual.", "r": "a", "e": "Euler encontró que la abuela materna suele estar más presente."},
  {"t": "Poner límites significa cortar el vínculo.", "r": "a", "e": "Bowen distinguió diferenciación de corte."}
  ]);
  LAB.quiz("queja-mitos", [
  {"t": "Hay quejas que buscan cambiar algo y otras que buscan desahogarse.", "r": "b", "e": "Lo distinguió Kowalski."},
  {"t": "Hablar una y otra vez de los problemas con amigos siempre alivia.", "r": "a", "e": "Rose encontró que la corumiación puede aumentar el malestar."},
  {"t": "Darle vueltas a la tristeza puede prolongarla.", "r": "b", "e": "Lo encontró Nolen-Hoeksema."},
  {"t": "Para Gottman, la queja y la crítica son lo mismo.", "r": "a", "e": "La queja habla de una conducta; la crítica ataca a la persona."},
  {"t": "La mayoría de los clientes insatisfechos se queja.", "r": "a", "e": "Muchos simplemente no vuelven."}
  ]);
  LAB.quiz("propinas-mitos", [
  {"t": "La calidad del servicio explica la mayor parte de la propina.", "r": "a", "e": "Lynn encontró que explica una parte muy pequeña."},
  {"t": "Un caramelo con la cuenta puede aumentar la propina.", "r": "b", "e": "Lo encontraron Strohmetz y colegas."},
  {"t": "Un roce breve en la mano puede aumentar la propina.", "r": "b", "e": "Lo encontraron Crusco y Wetzel."},
  {"t": "Repetir el pedido textualmente no cambia nada.", "r": "a", "e": "Van Baaren encontró más propinas."},
  {"t": "En Japón dejar propina es tan habitual como en Estados Unidos.", "r": "a", "e": "En Japón no es habitual."}
  ]);
  LAB.quiz("examenes-mitos", [
  {"t": "Escribir las preocupaciones antes de un examen puede mejorar el rendimiento de los estudiantes ansiosos.", "r": "b", "e": "Lo encontraron Ramirez y Beilock."},
  {"t": "Nunca conviene cambiar la primera respuesta.", "r": "a", "e": "Cambiar suele llevar de incorrecta a correcta."},
  {"t": "Pensar los nervios como energía puede ayudar.", "r": "b", "e": "Lo encontró Jamieson."},
  {"t": "Estudiar toda la noche es la mejor estrategia.", "r": "a", "e": "El sueño ayuda a consolidar lo aprendido."},
  {"t": "Bajo presión, los que más saben nunca se bloquean.", "r": "a", "e": "Beilock y Carr encontraron que pueden empeorar más."}
  ]);
  LAB.quiz("entrevistas-mitos", [
  {"t": "Las entrevistas estructuradas predicen mejor el desempeño que las libres.", "r": "b", "e": "Lo encontraron Schmidt y Hunter."},
  {"t": "Una charla libre siempre mejora las predicciones del entrevistador.", "r": "a", "e": "Dana y Dawes encontraron que puede empeorarlas."},
  {"t": "Los primeros minutos de charla pueden influir en la evaluación final.", "r": "b", "e": "Lo encontró Barrick."},
  {"t": "Decir «soy demasiado perfeccionista» es la mejor respuesta sobre el mayor defecto.", "r": "a", "e": "Sezer encontró que la falsa modestia perjudica."},
  {"t": "Los currículums idénticos reciben los mismos llamados sin importar el nombre.", "r": "a", "e": "Bertrand y Mullainathan encontraron diferencias."}
  ]);
  LAB.quiz("pedir-ayuda-mitos", [
  {"t": "Solemos subestimar cuántas personas aceptarían ayudarnos.", "r": "b", "e": "Lo encontraron Flynn y Bohns."},
  {"t": "Quienes ayudan suelen sentirse molestos.", "r": "a", "e": "Zhao y Epley encontraron que se sienten mejor de lo que creemos."},
  {"t": "Pedir consejo siempre hace parecer incompetente.", "r": "a", "e": "Brooks encontró que puede hacer parecer más capaz."},
  {"t": "Hacerle un favor a alguien puede hacer que nos caiga mejor.", "r": "b", "e": "Es el efecto Ben Franklin."},
  {"t": "El estigma es una barrera frecuente para pedir ayuda psicológica.", "r": "b", "e": "Lo encontró la revisión de Gulliver."}
  ]);
  LAB.quiz("donacion-mitos", [
  {"t": "Pagar por donar sangre siempre aumenta las donaciones.", "r": "a", "e": "Mellström y Johannesson encontraron que redujo las de mujeres."},
  {"t": "La opción por defecto influye en la donación de órganos.", "r": "b", "e": "Lo encontraron Johnson y Goldstein."},
  {"t": "Una historia individual suele recibir más donaciones que una estadística.", "r": "b", "e": "Lo encontraron Small, Loewenstein y Slovic."},
  {"t": "Nuestra compasión crece en proporción al número de víctimas.", "r": "a", "e": "Slovic describió el adormecimiento psíquico."},
  {"t": "Dar voluntariamente puede activar áreas de recompensa del cerebro.", "r": "b", "e": "Lo encontraron Harbaugh, Mayr y Burghart."}
  ]);
  LAB.quiz("jubilacion-mitos", [
  {"t": "Todas las personas pasan por las mismas fases al jubilarse.", "r": "a", "e": "Atchley aclaró que no todas pasan por todas."},
  {"t": "El trabajo puede aportar estimulación cognitiva y social.", "r": "b", "e": "Lo propusieron Rohwedder y Willis."},
  {"t": "Un empleo puente se asoció con mejor salud en jubilados.", "r": "b", "e": "Lo encontraron Zhan y Wang."},
  {"t": "Jubilarse por elección o por obligación se vive igual.", "r": "a", "e": "Shultz encontró que la jubilación forzada se vive peor."},
  {"t": "El voluntariado en adultos mayores se asocia con menor mortalidad.", "r": "b", "e": "Lo encontró el metaanálisis de Okun."}
  ]);
  LAB.quiz("reuniones-mitos", [
  {"t": "Las reuniones de pie fueron más cortas sin peores decisiones.", "r": "b", "e": "Lo encontró Bluedorn."},
  {"t": "Los grupos de lluvia de ideas generan más ideas que las personas por separado.", "r": "a", "e": "Diehl y Stroebe encontraron lo contrario."},
  {"t": "La inteligencia colectiva depende sobre todo del miembro más inteligente.", "r": "a", "e": "Woolley encontró que importan más los turnos y la sensibilidad social."},
  {"t": "Vernos a nosotros mismos en pantalla puede cansar.", "r": "b", "e": "Lo propuso Bailenson."},
  {"t": "Una mala reunión puede afectar el trabajo posterior.", "r": "b", "e": "Es el síndrome de recuperación."}
  ]);
  LAB.quiz("promesas-mitos", [
  {"t": "Dar más de lo prometido se valora mucho más que cumplir.", "r": "a", "e": "Gneezy y Epley encontraron que no tanto."},
  {"t": "Una promesa, aunque no obligue, puede aumentar la cooperación.", "r": "b", "e": "Lo encontraron Charness y Dufwenberg."},
  {"t": "Los plazos fijados por uno mismo siempre funcionan mejor que los del docente.", "r": "a", "e": "Ariely encontró que los del docente funcionaban mejor."},
  {"t": "Tras una mentira, la confianza puede no recuperarse del todo.", "r": "b", "e": "Lo encontró Schweitzer."},
  {"t": "Los chicos esperan igual con adultos que cumplen o no cumplen.", "r": "a", "e": "Kidd encontró grandes diferencias."}
  ]);
  LAB.quiz("decir-no-mitos", [
  {"t": "Ser asertivo es lo mismo que ser agresivo.", "r": "a", "e": "Alberti y Emmons los distinguieron."},
  {"t": "Decir «no hago» puede ayudar más que «no puedo» a resistir tentaciones.", "r": "b", "e": "Lo encontraron Patrick y Hagtvedt."},
  {"t": "Rechazar una invitación suele dañar mucho el vínculo.", "r": "a", "e": "Givi y Kirk encontraron que tememos más de lo que pasa."},
  {"t": "La sociotropía es una fuerte necesidad de aprobación.", "r": "b", "e": "La describió Beck."},
  {"t": "Los chicos que dicen «no» a los dos años tienen un problema.", "r": "a", "e": "Es una etapa esperable de autonomía."}
  ]);
  LAB.quiz("elogios-mitos", [
  {"t": "Solemos sobreestimar cuánto alegra un cumplido.", "r": "a", "e": "Boothby y Bohns encontraron que lo subestimamos."},
  {"t": "Los elogios exagerados pueden llevar a chicos con baja autoestima a evitar desafíos.", "r": "b", "e": "Lo encontró Brummelman."},
  {"t": "Toda devolución mejora el rendimiento.", "r": "a", "e": "Kluger y DeNisi encontraron que a veces lo empeora."},
  {"t": "Un simple agradecimiento puede aumentar la ayuda futura.", "r": "b", "e": "Lo encontraron Grant y Gino."},
  {"t": "Elogiar a la persona protege más ante los errores que elogiar el proceso.", "r": "a", "e": "Kamins y Dweck encontraron lo contrario."}
  ]);
  LAB.quiz("cafe-mitos", [
  {"t": "La abstinencia de cafeína puede producir dolor de cabeza.", "r": "b", "e": "Lo encontraron Juliano y Griffiths."},
  {"t": "La cafeína tomada seis horas antes de dormir no afecta el sueño.", "r": "a", "e": "Drake encontró que lo reduce."},
  {"t": "Creer que tomamos cafeína puede mejorar la atención.", "r": "b", "e": "Lo encontró Dawkins."},
  {"t": "En dosis altas, la cafeína puede aumentar la ansiedad.", "r": "b", "e": "Puede producir nerviosismo y palpitaciones."},
  {"t": "En consumidores habituales, el café siempre da energía extra.", "r": "a", "e": "Rogers propuso que en gran parte alivia la abstinencia."}
  ]);
  LAB.quiz("trabajo-nuevo-mitos", [
  {"t": "La claridad del rol ayuda a adaptarse a un trabajo nuevo.", "r": "b", "e": "Lo encontró Bauer."},
  {"t": "Invitar a los nuevos a mostrar lo propio aumentó la rotación.", "r": "a", "e": "Cable, Gino y Staats encontraron que la redujo."},
  {"t": "Después de cambiar de trabajo, la satisfacción suele subir y luego bajar.", "r": "b", "e": "Es la luna de miel y la resaca de Boswell."},
  {"t": "Preguntar mucho al empezar perjudica la adaptación.", "r": "a", "e": "Ashford y Black encontraron que ayuda."},
  {"t": "Los mentores asignados siempre funcionan mejor que los informales.", "r": "a", "e": "Los informales suelen funcionar mejor."}
  ]);
  LAB.quiz("interrupciones-mitos", [
  {"t": "Al ser interrumpidos, trabajamos más rápido pero con más estrés.", "r": "b", "e": "Lo encontró Gloria Mark."},
  {"t": "Pasar a otra tarea sin terminar la anterior no afecta el rendimiento.", "r": "a", "e": "Leroy describió el residuo atencional."},
  {"t": "Una notificación que no miramos no nos distrae.", "r": "a", "e": "Stothart encontró que sí distrae."},
  {"t": "Silenciar las notificaciones redujo síntomas de desatención.", "r": "b", "e": "Lo encontraron Kushlev y Dunn."},
  {"t": "Una interrupción de tres segundos no aumenta los errores.", "r": "a", "e": "Altmann y Trafton encontraron que los duplicó."}
  ]);
  LAB.quiz("siesta-mitos", [
  {"t": "Una siesta de unos diez minutos puede mejorar la alerta de inmediato.", "r": "b", "e": "Lo encontraron Brooks y Lack."},
  {"t": "Cuanto más larga la siesta, mejor despertamos.", "r": "a", "e": "Las largas pueden producir inercia del sueño."},
  {"t": "Una siesta puede ayudar a consolidar algunos aprendizajes.", "r": "b", "e": "Lo encontró Mednick."},
  {"t": "Las siestas largas y frecuentes se asociaron siempre con mejor salud cardíaca.", "r": "a", "e": "Algunos estudios las asociaron con más riesgo."},
  {"t": "En Japón, dormir brevemente en público a veces se tolera.", "r": "b", "e": "Es el inemuri que estudió Steger."}
  ]);
  LAB.quiz("turnos-mitos", [
  {"t": "El trabajo por turnos se asoció con más accidentes y problemas metabólicos.", "r": "b", "e": "Lo revisaron Kecklund y Axelsson."},
  {"t": "Todos los trabajadores nocturnos se adaptan por completo con el tiempo.", "r": "a", "e": "La mayoría se adapta solo en parte."},
  {"t": "Rotar de mañana a tarde a noche suele tolerarse mejor que al revés.", "r": "b", "e": "Es la rotación hacia adelante."},
  {"t": "La luz de la mañana ayuda a dormir de día después del turno nocturno.", "r": "a", "e": "Eastman propuso evitarla con anteojos oscuros."},
  {"t": "Los efectos cognitivos de muchos años de turnos parecían recuperarse al dejarlos.", "r": "b", "e": "Lo encontró Marquié."}
  ]);
  LAB.quiz("alcohol-mitos", [
  {"t": "Creer que tomamos alcohol puede cambiar la conducta aunque no lo hayamos tomado.", "r": "b", "e": "Lo mostró Marlatt con el placebo balanceado."},
  {"t": "El alcohol amplía la atención hacia las consecuencias futuras.", "r": "a", "e": "Steele propuso que la estrecha hacia el presente."},
  {"t": "El AUDIT es un test de la OMS para orientarse sobre el consumo de riesgo.", "r": "b", "e": "Tiene diez preguntas."},
  {"t": "Solemos subestimar cuánto toman nuestros pares.", "r": "a", "e": "Perkins encontró que lo sobreestimamos."},
  {"t": "El alcohol mejora toda la noche de sueño.", "r": "a", "e": "Ebrahim encontró que empeora la segunda mitad."}
  ]);
  LAB.quiz("fotos-mitos", [
  {"t": "Fotografiar un objeto en un museo siempre mejora su recuerdo.", "r": "a", "e": "Henkel encontró que puede empeorarlo."},
  {"t": "Sacar fotos puede aumentar el disfrute de una experiencia positiva.", "r": "b", "e": "Lo encontraron Diehl, Zauberman y Barasch."},
  {"t": "Sacar fotos pensando en compartirlas aumenta el disfrute.", "r": "a", "e": "Barasch encontró que lo reduce."},
  {"t": "Una foto trucada puede llevar a recordar algo que nunca pasó.", "r": "b", "e": "Lo encontraron Wade y Garry."},
  {"t": "Registrar una experiencia con el celular mejoró su recuerdo.", "r": "a", "e": "Tamir y Zaki encontraron que lo redujo."}
  ]);
  LAB.quiz("hablar-en-publico-mitos", [
  {"t": "Sentir miedo a hablar en público es poco frecuente.", "r": "a", "e": "Stein encontró que alrededor de un tercio siente ansiedad excesiva."},
  {"t": "Los oradores suelen creer que sus nervios se notan más de lo que se notan.", "r": "b", "e": "Es la ilusión de transparencia."},
  {"t": "Hablar frente a un jurado serio aumenta el cortisol.", "r": "b", "e": "Es el test de estrés social de Trier."},
  {"t": "Las muletillas son siempre errores al azar.", "r": "a", "e": "Clark y Fox Tree encontraron que anuncian pausas."},
  {"t": "Gesticular al explicar puede ayudar a pensar.", "r": "b", "e": "Lo encontró Goldin-Meadow."}
  ]);
  LAB.quiz("caminar-mitos", [
  {"t": "Caminar puede aumentar la cantidad de ideas creativas.", "r": "b", "e": "Lo encontraron Oppezzo y Schwartz."},
  {"t": "Una caminata solo mejora el ánimo si es agradable.", "r": "a", "e": "Miller y Krizan encontraron que lo mejora aun cuando es aburrida."},
  {"t": "La meta de diez mil pasos surgió de un gran estudio científico.", "r": "a", "e": "Surgió de un podómetro japonés de los años sesenta."},
  {"t": "Caminar en la naturaleza redujo la rumiación.", "r": "b", "e": "Lo encontró Bratman."},
  {"t": "Caminar al mismo paso aumentó la cooperación.", "r": "b", "e": "Lo encontraron Wiltermuth y Heath."}
  ]);
  LAB.quiz("nos-hace-reir-mitos", [
  {"t": "Freud pensaba que el chiste deja salir lo que no podríamos decir en serio.", "r": "b", "e": "El chiste tendencioso disfraza lo hostil o lo sexual."},
  {"t": "Para Bergson, reímos cuando alguien actúa con la rigidez de una máquina.", "r": "b", "e": "Lo mecánico calcado sobre lo vivo."},
  {"t": "Para reír hace falta sentir mucha compasión por el que se cae.", "r": "a", "e": "Bergson hablaba de una anestesia momentánea del corazón."},
  {"t": "Koestler propuso que el chiste y el descubrimiento científico tienen algo en común.", "r": "b", "e": "Los dos unen marcos que no se tocaban."},
  {"t": "Según McGraw, todo lo que rompe una norma es gracioso.", "r": "a", "e": "Tiene que ser, a la vez, benigno."}
  ]);
  LAB.quiz("estilos-humor-mitos", [
  {"t": "Todo sentido del humor es bueno para la salud mental.", "r": "a", "e": "Los estilos agresivo y autodescalificador se asocian con malestar."},
  {"t": "Rod Martin distinguió cuatro estilos de humor.", "r": "b", "e": "Afiliativo, de automejora, agresivo y autodescalificador."},
  {"t": "La gelotofobia es el miedo a que se rían de uno.", "r": "b", "e": "La estudiaron Ruch y Proyer."},
  {"t": "Para Vaillant, el humor es una defensa inmadura.", "r": "a", "e": "Lo ubicó entre las defensas maduras."},
  {"t": "La terapia provocativa sirve para cualquier persona en cualquier momento.", "r": "a", "e": "Puede doler en personas frágiles o con historia de burlas."}
  ]);
  LAB.quiz("risa-compartida-mitos", [
  {"t": "La mayoría de las veces nos reímos por chistes.", "r": "a", "e": "Provine encontró que casi siempre reímos en conversación, por frases comunes."},
  {"t": "Es mucho más probable reír acompañado que solo.", "r": "b", "e": "Unas 30 veces más, según Provine."},
  {"t": "Las ratas emiten chillidos ultrasónicos cuando les hacen cosquillas.", "r": "b", "e": "Lo descubrieron Panksepp y Burgdorf."},
  {"t": "Está probado que la risa cura enfermedades.", "r": "a", "e": "Puede aliviar el dolor por un rato, pero no hay evidencia de que cure."},
  {"t": "En el yoga de la risa se ríe sin necesidad de chistes.", "r": "b", "e": "La risa simulada se vuelve real por contagio."}
  ]);
  LAB.quiz("que-harias-vos-mitos", [
  {"t": "En el experimento de Asch, la mayoría de las respuestas siguieron al grupo.", "r": "a", "e": "Alrededor de un tercio; la mayoría fueron independientes."},
  {"t": "Cuando un solo participante disentía del grupo, la conformidad caía mucho.", "r": "b", "e": "Un aliado alcanza para animarse."},
  {"t": "En la versión más conocida de Milgram, el 65 % llegó a la descarga máxima.", "r": "b", "e": "26 de 40 participantes."},
  {"t": "El experimento de la prisión de Stanford es una prueba científica sólida.", "r": "a", "e": "Los guardias recibieron indicaciones y hoy se lo considera una demostración."},
  {"t": "Cuantos más testigos hay, más fácil es que alguien ayude.", "r": "a", "e": "Es al revés: la responsabilidad se diluye, aunque en la calle alguien suele intervenir."}
  ]);
  LAB.quiz("trampas-mente-mitos", [
  {"t": "Es más probable que Linda sea cajera y feminista que solo cajera.", "r": "a", "e": "Dos condiciones juntas nunca son más probables que una sola."},
  {"t": "Un número al azar puede cambiar nuestras estimaciones.", "r": "b", "e": "Es el efecto de anclaje."},
  {"t": "En las tarjetas de Wason, la respuesta correcta es la E y el 7.", "r": "b", "e": "El 7 es el que puede refutar la regla."},
  {"t": "En el video del gorila, casi todos lo ven.", "r": "a", "e": "Alrededor de la mitad no lo vio."},
  {"t": "Tener muchas opciones siempre paraliza a las personas.", "r": "a", "e": "Un metaanálisis encontró que, en promedio, el efecto es casi nulo."}
  ]);
  LAB.quiz("experimentos-cotidianos-mitos", [
  {"t": "Repartir el estudio en varias sesiones rinde más que concentrarlo.", "r": "b", "e": "Es el efecto de la práctica espaciada."},
  {"t": "Premiar algo que a alguien ya le gusta siempre aumenta su interés.", "r": "a", "e": "Los premios esperados pueden apagar la motivación intrínseca."},
  {"t": "Anotar lo que agradecemos tiene efectos enormes en todas las personas.", "r": "a", "e": "Los efectos promedio son pequeños, aunque a muchos les sirve."},
  {"t": "Compartir de a poco cosas personales, por turnos, genera cercanía.", "r": "b", "e": "Lo mostró Arthur Aron con las 36 preguntas."},
  {"t": "Sostener una lapicera con los dientes te hace sentir mucho más feliz.", "r": "a", "e": "Una réplica en 17 laboratorios no encontró el efecto."}
  ]);
  LAB.quiz("funcion-consumo-mitos", [
  {"t": "Según Khantzian, las personas tienden a elegir sustancias que alivian sufrimientos específicos.", "r": "b", "e": "La automedicación."},
  {"t": "La adicción es solo falta de voluntad.", "r": "a", "e": "Cambia circuitos del cerebro."},
  {"t": "En el parque de las ratas, las ratas aisladas tomaban más morfina.", "r": "b", "e": "Según Alexander."},
  {"t": "El parque de las ratas prueba que la adicción es solo falta de conexión.", "r": "a", "e": "Tiene límites y no se replicó con claridad."},
  {"t": "El alivio que da una sustancia suele ser de corta duración.", "r": "b", "e": "Y trae nuevos problemas."}
  ]);
  LAB.quiz("prevencion-recaidas-mitos", [
  {"t": "Un desliz significa que todo el esfuerzo fracasó.", "r": "a", "e": "Un desliz no es una recaída."},
  {"t": "El deseo de consumir suele subir, llegar a un pico y bajar.", "r": "b", "e": "Como una ola."},
  {"t": "Marlatt propuso identificar las situaciones de alto riesgo.", "r": "b", "e": "La prevención de recaídas."},
  {"t": "El manejo de contingencias tiene poca evidencia.", "r": "a", "e": "Es de los más eficaces para estimulantes."},
  {"t": "La culpa tras un desliz puede empujar a consumir más.", "r": "b", "e": "El efecto de violación de la abstinencia."}
  ]);
  LAB.quiz("caminos-salida-mitos", [
  {"t": "Jellinek propuso pensar el alcoholismo como enfermedad.", "r": "b", "e": "En 1960."},
  {"t": "Hay una sola manera de salir de una adicción.", "r": "a", "e": "Hay varios caminos."},
  {"t": "La revisión Cochrane de 2020 encontró que los doce pasos ayudan a sostener la abstinencia.", "r": "b", "e": "Kelly y colegas."},
  {"t": "La reducción de daños exige dejar de consumir para recibir ayuda.", "r": "a", "e": "No exige la abstinencia."},
  {"t": "Dejar de golpe el alcohol después de un consumo intenso puede ser peligroso.", "r": "b", "e": "Conviene supervisión médica."}
  ]);
  LAB.quiz("reloj-social-mitos", [
  {"t": "Cada sociedad tiene expectativas sobre la edad adecuada para cada evento.", "r": "b", "e": "El reloj social de Neugarten."},
  {"t": "Los eventos fuera de tiempo suelen ser más estresantes.", "r": "b", "e": "Según Neugarten."},
  {"t": "Hay una sola manera correcta de envejecer.", "r": "a", "e": "La investigación muestra muchas."},
  {"t": "La teoría de la desvinculación fue criticada por justificar el abandono de las personas mayores.", "r": "b", "e": "Una de sus críticas."},
  {"t": "Según Rowe y Kahn, el estilo de vida influye en cómo envejecemos.", "r": "b", "e": "El estudio MacArthur."}
  ]);
  LAB.quiz("revision-vida-mitos", [
  {"t": "Butler propuso que repasar la vida puede ayudar a darle sentido.", "r": "b", "e": "La revisión de vida."},
  {"t": "La terapia de reminiscencia no tiene evidencia.", "r": "a", "e": "Reduce síntomas de depresión en personas mayores."},
  {"t": "Recordar siempre es agradable.", "r": "a", "e": "Puede traer conflictos no resueltos."},
  {"t": "Tornstam describió un cambio hacia una mirada más amplia en la vejez.", "r": "b", "e": "La gerotrascendencia."},
  {"t": "Querer estar más a solas en la vejez siempre es depresión.", "r": "a", "e": "Puede ser soledad elegida, aunque conviene distinguirlo."}
  ]);
  LAB.quiz("estereotipos-edad-mitos", [
  {"t": "Las creencias sobre la vejez pueden afectar la salud.", "r": "b", "e": "Según Becca Levy."},
  {"t": "El edadismo es la palabra que acuñó Butler para los prejuicios por la edad.", "r": "b", "e": "En 1969."},
  {"t": "La reserva cognitiva impide el Alzheimer.", "r": "a", "e": "Puede retrasar sus efectos, no impedirlo."},
  {"t": "Muchas personas mayores reportan más bienestar emocional que los jóvenes.", "r": "b", "e": "La paradoja del bienestar."},
  {"t": "Todas las personas mayores están bien emocionalmente.", "r": "a", "e": "La depresión en la vejez existe y tiene tratamiento."}
  ]);
  LAB.quiz("cooperacion-conflicto-mitos", [
  {"t": "Según Deutsch, todo conflicto es destructivo.", "r": "a", "e": "Puede ser constructivo."},
  {"t": "Centrarse en los intereses ayuda más que discutir posiciones.", "r": "b", "e": "Según Fisher y Ury."},
  {"t": "El MAAN es lo que harías si no hay acuerdo.", "r": "b", "e": "Mejor alternativa a un acuerdo negociado."},
  {"t": "Los talleres de Kelman buscaban firmar acuerdos obligatorios.", "r": "a", "e": "Buscaban entender al otro."},
  {"t": "La cooperación tiende a generar más cooperación.", "r": "b", "e": "La ley rudimentaria de Deutsch."}
  ]);
  LAB.quiz("narrativas-conflicto-mitos", [
  {"t": "La violencia estructural puede dañar sin un agresor visible.", "r": "b", "e": "Según Galtung."},
  {"t": "Paz es solo ausencia de guerra.", "r": "a", "e": "Galtung habló también de paz positiva."},
  {"t": "Las creencias compartidas pueden sostener un conflicto largo.", "r": "b", "e": "El ethos del conflicto de Bar-Tal."},
  {"t": "Cualquier contacto entre grupos reduce el prejuicio.", "r": "a", "e": "El contacto negativo puede aumentarlo."},
  {"t": "Pettigrew y Tropp encontraron que el contacto reduce el prejuicio en general.", "r": "b", "e": "En más de 500 estudios."}
  ]);
  LAB.quiz("reconciliacion-mitos", [
  {"t": "La violencia colectiva suele avanzar por pasos pequeños.", "r": "b", "e": "El continuo de destrucción."},
  {"t": "Los espectadores no influyen en la violencia.", "r": "a", "e": "Su silencio habilita."},
  {"t": "Perdonar obliga a reconciliarse con quien hizo daño.", "r": "a", "e": "Se puede perdonar sin reconciliarse."},
  {"t": "Worthington distinguió el perdón decisional del emocional.", "r": "b", "e": "Dos procesos distintos."},
  {"t": "Reconciliarse es olvidar lo que pasó.", "r": "a", "e": "La memoria es parte de la reconciliación."}
  ]);
  LAB.quiz("ritmo-sueno-mitos", [
  {"t": "Según Borbély, el sueño se regula por la presión de sueño y por un reloj interno.", "r": "b", "e": "El modelo de dos procesos."},
  {"t": "Una siesta larga a la tarde no afecta el sueño nocturno.", "r": "a", "e": "Puede gastar la presión de sueño."},
  {"t": "El sueño perdido en la semana se recupera del todo durmiendo más el domingo.", "r": "a", "e": "La deuda no se paga del todo."},
  {"t": "Los adolescentes se duermen tarde solo por pereza.", "r": "a", "e": "Su reloj biológico se atrasa."},
  {"t": "Dement fundó el primer centro de trastornos del sueño.", "r": "b", "e": "En Stanford, en 1970."}
  ]);
  LAB.quiz("noche-suena-mitos", [
  {"t": "El sueño REM se descubrió en 1953.", "r": "b", "e": "Aserinsky y Kleitman."},
  {"t": "Solo se sueña en el sueño REM.", "r": "a", "e": "También fuera del REM, aunque menos vívido."},
  {"t": "Durante el REM el cuerpo está casi paralizado.", "r": "b", "e": "Jouvet lo mostró."},
  {"t": "Hobson propuso que los sueños esconden deseos disfrazados.", "r": "a", "e": "Eso era Freud; Hobson lo discutió."},
  {"t": "Cartwright encontró relación entre los sueños y la recuperación emocional.", "r": "b", "e": "En personas que se divorciaban."}
  ]);
  LAB.quiz("pesadillas-lucidos-mitos", [
  {"t": "Soñar que nos persiguen es muy común.", "r": "b", "e": "Revonsuo lo explicó como simulación."},
  {"t": "Las pesadillas frecuentes no tienen tratamiento.", "r": "a", "e": "La terapia de ensayo en imaginación ayuda."},
  {"t": "En la terapia de ensayo en imaginación, la nueva versión tiene que tener un final feliz.", "r": "a", "e": "Puede cambiarse como la persona quiera."},
  {"t": "Los sueños lúcidos fueron demostrados en laboratorio.", "r": "b", "e": "Con señales de los ojos."},
  {"t": "Si una pesadilla viene de un trauma, conviene trabajarla con un profesional.", "r": "b", "e": "Recordar puede angustiar."}
  ]);
  LAB.quiz("cuerpo-emocion-mitos", [
  {"t": "Para James, sentimos la emoción a través de los cambios del cuerpo.", "r": "b", "e": "«Estamos tristes porque lloramos»."},
  {"t": "Cannon criticó que los cambios corporales son lentos y parecidos en distintas emociones.", "r": "b", "e": "La crítica de Cannon y Bard."},
  {"t": "Según Schachter y Singer, la activación sola alcanza para saber qué sentimos.", "r": "a", "e": "Hace falta una interpretación."},
  {"t": "Está probado que se pueden detectar mentiras con solo mirar la cara.", "r": "a", "e": "La evidencia es débil."},
  {"t": "Que las expresiones faciales sean universales es un tema que todavía se discute.", "r": "b", "e": "Barrett y otros lo cuestionan."}
  ]);
  LAB.quiz("evaluacion-emocional-mitos", [
  {"t": "Plutchik propuso ocho emociones básicas en pares opuestos.", "r": "b", "e": "La rueda."},
  {"t": "Para Frijda, cada emoción prepara para actuar de cierta manera.", "r": "b", "e": "La tendencia a la acción."},
  {"t": "Las emociones surgen sin relación con lo que nos importa.", "r": "a", "e": "Surgen cuando algo toca nuestras preocupaciones."},
  {"t": "Scherer propuso que evaluamos una situación en una secuencia rápida.", "r": "b", "e": "El modelo de procesos componentes."},
  {"t": "Sentir ganas de hacer algo obliga a hacerlo.", "r": "a", "e": "Podemos elegir cómo actuar."}
  ]);
  LAB.quiz("estrategias-regulacion-mitos", [
  {"t": "Gross describió cinco familias de estrategias de regulación.", "r": "b", "e": "Según el momento en que actúan."},
  {"t": "Reevaluar es engañarse a uno mismo.", "r": "a", "e": "Es ampliar la mirada."},
  {"t": "Suprimir siempre las emociones no tiene costos.", "r": "a", "e": "Se asocia con más costos."},
  {"t": "Regular antes de una situación difícil puede costar menos que después.", "r": "b", "e": "Por ejemplo, prepararse."},
  {"t": "Hay una estrategia que sirve para todo.", "r": "a", "e": "Depende del contexto."}
  ]);
  LAB.quiz("memoria-de-trabajo-mitos", [
  {"t": "Agrupar información en unidades con sentido ayuda a recordar más.", "r": "b", "e": "El chunking de Miller."},
  {"t": "La memoria de trabajo tiene capacidad ilimitada.", "r": "a", "e": "Es limitada."},
  {"t": "Estudios recientes sugieren que el límite real es menor que siete.", "r": "b", "e": "Cowan propuso unas cuatro unidades."},
  {"t": "Repetir una palabra sin pensar en ella es la mejor forma de recordarla.", "r": "a", "e": "El procesamiento con significado rinde más."},
  {"t": "Anotar lo pendiente puede liberar la memoria de trabajo.", "r": "b", "e": "Descarga la mente."}
  ]);
  LAB.quiz("atencion-selectiva-mitos", [
  {"t": "Podemos escuchar nuestro nombre en otra conversación aunque no la estemos siguiendo.", "r": "b", "e": "El efecto cóctel."},
  {"t": "Si algo está frente a nuestros ojos, siempre lo vemos.", "r": "a", "e": "La ceguera por falta de atención."},
  {"t": "Encontrar un objeto por una combinación de rasgos suele costar más que por un rasgo único.", "r": "b", "e": "Según Treisman."},
  {"t": "Hablar por celular no afecta lo que vemos al manejar.", "r": "a", "e": "Reduce lo que percibimos."},
  {"t": "Hacer varias tareas a la vez no tiene costo.", "r": "a", "e": "La atención es limitada."}
  ]);
  LAB.quiz("recuerdo-reconstruido-mitos", [
  {"t": "La memoria funciona como una grabación exacta.", "r": "a", "e": "Recordar es reconstruir."},
  {"t": "Bartlett mostró que los relatos se adaptan a la cultura de quien recuerda.", "r": "b", "e": "La guerra de los fantasmas."},
  {"t": "Si estoy muy seguro de un recuerdo, entonces es exacto.", "r": "a", "e": "Neisser mostró que la seguridad no garantiza precisión."},
  {"t": "Dos personas pueden recordar el mismo hecho de forma distinta.", "r": "b", "e": "Y las dos pueden estar seguras."},
  {"t": "Las preguntas pueden modificar un recuerdo.", "r": "b", "e": "Según Loftus."}
  ]);
  LAB.quiz("medio-mensaje-mitos", [
  {"t": "McLuhan sostuvo que el medio es el mensaje.", "r": "b", "e": "La forma del medio cambia la experiencia."},
  {"t": "Según Gerbner, mirar mucha televisión puede hacer que el mundo parezca más peligroso.", "r": "b", "e": "El síndrome del mundo malo."},
  {"t": "Las relaciones parasociales son siempre patológicas.", "r": "a", "e": "Son comunes y pueden dar compañía."},
  {"t": "El concepto de interacción parasocial nació con los influencers.", "r": "a", "e": "Horton y Wohl lo propusieron en 1956."},
  {"t": "Los efectos de cultivo medidos fueron grandes y claros.", "r": "a", "e": "Fueron chicos y discutidos."}
  ]);
  LAB.quiz("maquinas-hablan-mitos", [
  {"t": "Las personas suelen ser corteses con las computadoras.", "r": "b", "e": "Según Reeves y Nass."},
  {"t": "ELIZA entendía lo que le decían.", "r": "a", "e": "Solo devolvía frases."},
  {"t": "Weizenbaum se preocupó al ver que la gente le contaba intimidades a ELIZA.", "r": "b", "e": "El efecto ELIZA."},
  {"t": "Un chatbot reemplaza a un terapeuta.", "r": "a", "e": "No: puede ayudar en algo, pero no reemplaza la terapia."},
  {"t": "Turkle propone recuperar la conversación cara a cara.", "r": "b", "e": "En defensa de la conversación."}
  ]);
  LAB.quiz("vida-en-linea-mitos", [
  {"t": "La desinhibición online puede ser benigna.", "r": "b", "e": "Como animarse a pedir ayuda."},
  {"t": "Está probado que el tiempo de pantalla tiene efectos grandes en todos los adolescentes.", "r": "a", "e": "Los efectos promedio son chicos y se debaten."},
  {"t": "Importa qué se hace con la pantalla, no solo cuánto.", "r": "b", "e": "Según Orben y Przybylski."},
  {"t": "Según Fogg, una conducta necesita motivación, capacidad y un disparador.", "r": "b", "e": "El modelo de Fogg."},
  {"t": "La nomofobia es un diagnóstico oficial.", "r": "a", "e": "No figura en los manuales."}
  ]);
  LAB.quiz("transparencia-psiquica-mitos", [
  {"t": "Durante el embarazo, los recuerdos infantiles pueden aflorar con más facilidad.", "r": "b", "e": "La transparencia psíquica de Bydlowski."},
  {"t": "Quien sufrió en su infancia va a repetirlo sí o sí con sus hijos.", "r": "a", "e": "Recordar y elaborar el dolor protege."},
  {"t": "El bebé imaginado y el bebé real suelen ser distintos.", "r": "b", "e": "Según Lebovici."},
  {"t": "Extrañar la vida anterior significa no querer al bebé.", "r": "a", "e": "La ambivalencia es frecuente."},
  {"t": "La palabra matrescencia la acuñó Dana Raphael.", "r": "b", "e": "En 1973."}
  ]);
  LAB.quiz("dialogo-bebe-mitos", [
  {"t": "El recién nacido no responde a nada en sus primeras semanas.", "r": "a", "e": "Brazelton mostró que ya responde."},
  {"t": "En el experimento del rostro inmóvil, el bebé intenta recuperar el contacto.", "r": "b", "e": "Y se angustia si no lo logra."},
  {"t": "Un buen vínculo no tiene desencuentros.", "r": "a", "e": "Tronick mostró que son normales; importa la reparación."},
  {"t": "Pensar qué siente el bebé se asocia con un apego más seguro.", "r": "b", "e": "La función reflexiva de Slade."},
  {"t": "La depresión posparto es culpa de la madre.", "r": "a", "e": "Es un problema de salud que necesita apoyo."}
  ]);
  LAB.quiz("posparto-mitos", [
  {"t": "Los padres varones también pueden tener depresión perinatal.", "r": "b", "e": "Alrededor del 10 %."},
  {"t": "Si el bebé está bien, el parto no puede haber sido traumático.", "r": "a", "e": "Importa cómo se vivió."},
  {"t": "La psicosis posparto es una urgencia médica.", "r": "b", "e": "Requiere atención inmediata."},
  {"t": "La tristeza de los primeros días después del parto es frecuente.", "r": "b", "e": "Si dura más de dos semanas, conviene consultar."},
  {"t": "La psicosis posparto no tiene tratamiento.", "r": "a", "e": "Con tratamiento, la mayoría se recupera."}
  ]);
  LAB.quiz("mirada-estetica-mitos", [
  {"t": "Fechner propuso estudiar la belleza preguntando a las personas qué les gusta.", "r": "b", "e": "La estética desde abajo."},
  {"t": "Está comprobado que todos preferimos el rectángulo áureo.", "r": "a", "e": "Los estudios posteriores no lo confirmaron con claridad."},
  {"t": "Según Berlyne, lo moderadamente complejo suele gustar más.", "r": "b", "e": "Una U invertida."},
  {"t": "Arnheim sostuvo que ver ya es una forma de pensar.", "r": "b", "e": "El pensamiento visual."},
  {"t": "Para Dissanayake, el arte es solo lo que está en los museos.", "r": "a", "e": "Es hacer especial lo cotidiano."}
  ]);
  LAB.quiz("escucha-musical-mitos", [
  {"t": "Huron propuso que la emoción musical surge de las expectativas.", "r": "b", "e": "La teoría ITPRA."},
  {"t": "La música solo emociona por su letra.", "r": "a", "e": "Juslin describió muchos mecanismos."},
  {"t": "La emoción que la música expresa y la que sentimos son siempre la misma.", "r": "a", "e": "Pueden diferir."},
  {"t": "Sloboda encontró que ciertos cambios musicales se asocian con escalofríos.", "r": "b", "e": "Como cambios armónicos inesperados."},
  {"t": "Para algunas personas, la música triste puede alimentar la rumiación.", "r": "b", "e": "Conviene notarlo."}
  ]);
  LAB.quiz("expresion-artistica-mitos", [
  {"t": "Para hacer arteterapia hay que saber dibujar.", "r": "a", "e": "Importa la expresión, no la técnica."},
  {"t": "Kramer propuso que el proceso creativo en sí puede ser terapéutico.", "r": "b", "e": "El arte como terapia."},
  {"t": "Prinzhorn reunió obras de pacientes psiquiátricos y las valoró como arte.", "r": "b", "e": "Unas 5000 obras."},
  {"t": "Las recompensas siempre aumentan la creatividad.", "r": "a", "e": "Amabile mostró que a veces la reducen."},
  {"t": "El sufrimiento es necesario para crear.", "r": "a", "e": "Es un mito romántico."}
  ]);
  LAB.quiz("autoritarismo-grupo-mitos", [
  {"t": "Le Bon sostuvo que en la multitud la persona pierde su juicio.", "r": "b", "e": "Hoy se critica esa idea."},
  {"t": "La escala F de Adorno no tuvo críticas.", "r": "a", "e": "Tuvo problemas de medición."},
  {"t": "Altemeyer definió el autoritarismo con sumisión, agresión y convencionalismo.", "r": "b", "e": "El RWA."},
  {"t": "La dominancia social y el autoritarismo son exactamente lo mismo.", "r": "a", "e": "Uno se centra en obedecer; la otra, en la jerarquía."},
  {"t": "Los sesgos autoritarios aparecen solo en un lado del espectro político.", "r": "a", "e": "Se estudian en distintos grupos."}
  ]);
  LAB.quiz("fundamentos-morales-mitos", [
  {"t": "Para Haidt, el juicio moral suele llegar antes que el razonamiento.", "r": "b", "e": "El elefante y el jinete."},
  {"t": "Todas las personas priorizan los mismos fundamentos morales.", "r": "a", "e": "Varían entre personas y grupos."},
  {"t": "Según Lakoff, negar un marco lo refuerza.", "r": "b", "e": "«No pienses en un elefante»."},
  {"t": "La justificación del sistema implica defender el orden incluso si nos perjudica.", "r": "b", "e": "Según Jost."},
  {"t": "La psicología puede decir qué ideología es la correcta.", "r": "a", "e": "Estudia cómo pensamos, no qué es correcto."}
  ]);
  LAB.quiz("polarizacion-mitos", [
  {"t": "La polarización afectiva es el rechazo hacia quienes votan distinto.", "r": "b", "e": "Más allá de las ideas."},
  {"t": "Solemos estimar bien qué piensan los del otro bando.", "r": "a", "e": "Tendemos a exagerar su extremismo."},
  {"t": "Kahan encontró que saber más de números siempre reduce el sesgo político.", "r": "a", "e": "En temas identitarios puede aumentarlo."},
  {"t": "Tetlock encontró que los expertos que dudan aciertan más.", "r": "b", "e": "Los zorros."},
  {"t": "Burlarse de alguien que cree en una conspiración suele hacerlo cambiar de idea.", "r": "a", "e": "Suele reforzar la creencia."}
  ]);
  LAB.quiz("imagen-dios-mitos", [
  {"t": "Según Rizzuto, también las personas no creyentes tienen una imagen de Dios.", "r": "b", "e": "Se forma con la historia personal."},
  {"t": "La imagen de Dios no cambia a lo largo de la vida.", "r": "a", "e": "Puede transformarse."},
  {"t": "Para Freud, una ilusión es siempre una creencia falsa.", "r": "a", "e": "Es una creencia motivada por un deseo."},
  {"t": "Boyer propuso que las ideas apenas extrañas se recuerdan mejor.", "r": "b", "e": "Los conceptos mínimamente contraintuitivos."},
  {"t": "La psicología puede probar si Dios existe.", "r": "a", "e": "Estudia la experiencia, no la verdad de la creencia."}
  ]);
  LAB.quiz("afrontamiento-espiritual-mitos", [
  {"t": "La religión siempre ayuda a afrontar las crisis.", "r": "a", "e": "Pargament mostró formas que ayudan y formas que dañan."},
  {"t": "Sentirse castigado por Dios se asocia con peor salud mental.", "r": "b", "e": "Es una lucha espiritual."},
  {"t": "La participación religiosa se asocia en promedio con menos depresión.", "r": "b", "e": "Según las revisiones de Koenig, como asociación."},
  {"t": "Koenig propone que los médicos receten religión.", "r": "a", "e": "Propone respetar la fe del paciente."},
  {"t": "Enojarse con Dios en un duelo es una experiencia común.", "r": "b", "e": "Merece ser escuchada."}
  ]);
  LAB.quiz("sagrado-experiencia-mitos", [
  {"t": "Para Otto, lo numinoso produce temor y fascinación a la vez.", "r": "b", "e": "Tremendum et fascinans."},
  {"t": "Solo las personas religiosas tienen experiencias de unidad.", "r": "a", "e": "También las reportan no religiosos."},
  {"t": "Luhrmann mostró que sentir la presencia de Dios puede aprenderse con prácticas.", "r": "b", "e": "Como la oración imaginativa."},
  {"t": "En el experimento del buen samaritano, la prisa redujo la ayuda.", "r": "b", "e": "Batson y Darley, 1973."},
  {"t": "Encontrar una base cerebral de una experiencia prueba que es falsa.", "r": "a", "e": "Según Newberg, no decide la cuestión."}
  ]);
  LAB.quiz("atajos-mentales-mitos", [
  {"t": "Una heurística es un atajo mental para decidir rápido.", "r": "b", "e": "Según Tversky y Kahneman."},
  {"t": "Los atajos mentales siempre llevan a errores.", "r": "a", "e": "Gigerenzer mostró que muchas veces funcionan."},
  {"t": "El primer número que vemos puede influir en lo que consideramos razonable.", "r": "b", "e": "El anclaje."},
  {"t": "Simon propuso que buscamos siempre la opción óptima.", "r": "a", "e": "Propuso que nos conformamos con lo suficiente."},
  {"t": "Expresar un riesgo como «10 de cada 1000» suele entenderse mejor que un porcentaje.", "r": "b", "e": "Las frecuencias naturales."}
  ]);
  LAB.quiz("dinero-mente-mitos", [
  {"t": "Para la mente, todo el dinero vale lo mismo sin importar de dónde viene.", "r": "a", "e": "Thaler describió la contabilidad mental."},
  {"t": "Valorar más algo por tenerlo se llama efecto dotación.", "r": "b", "e": "Como en el experimento de las tazas."},
  {"t": "La aversión a la pérdida es una ley que se cumple siempre.", "r": "a", "e": "Su alcance se discute."},
  {"t": "La escasez puede ocupar la mente y producir visión de túnel.", "r": "b", "e": "Según Mullainathan y Shafir."},
  {"t": "Automatizar decisiones, como el ahorro, puede ayudar.", "r": "b", "e": "Un plan de Thaler y Benartzi."}
  ]);
  LAB.quiz("empujones-justicia-mitos", [
  {"t": "Un nudge orienta decisiones sin prohibir opciones.", "r": "b", "e": "Según Thaler y Sunstein."},
  {"t": "Todos los nudges tienen efectos grandes y probados.", "r": "a", "e": "Algunos tienen efectos chicos y se discuten."},
  {"t": "En el juego del ultimátum, muchas personas rechazan ofertas injustas.", "r": "b", "e": "Aunque pierdan dinero."},
  {"t": "Cuando estamos tranquilos, predecimos bien cómo vamos a actuar con hambre o enojo.", "r": "a", "e": "La brecha frío-caliente de Loewenstein."},
  {"t": "Un estudio sobre firmar al principio de un formulario fue retractado en 2021.", "r": "b", "e": "Por datos fabricados."}
  ]);
  LAB.quiz("zona-optima-mitos", [
  {"t": "Según Yerkes-Dodson, el rendimiento mejora con la activación hasta un punto.", "r": "b", "e": "Después empeora: la U invertida."},
  {"t": "Todos los deportistas rinden mejor totalmente relajados.", "r": "a", "e": "Cada uno tiene su zona, según Hanin."},
  {"t": "Pensar en movimientos automatizados puede hacer fallar a un experto.", "r": "b", "e": "La parálisis por análisis."},
  {"t": "Escribir las preocupaciones antes de un examen siempre empeora el rendimiento.", "r": "a", "e": "Beilock encontró que puede ayudar."},
  {"t": "El estudio original de Yerkes y Dodson se hizo con ratones.", "r": "b", "e": "En 1908."}
  ]);
  LAB.quiz("atencion-juego-mitos", [
  {"t": "Nideffer describió la atención en dos ejes: amplitud y dirección.", "r": "b", "e": "Cuatro estilos atencionales."},
  {"t": "Criticarse con dureza durante el juego mejora el rendimiento.", "r": "a", "e": "Gallwey propuso callar al Yo 1."},
  {"t": "Las rutinas previas ayudan a volver al presente.", "r": "b", "e": "Las usan muchos deportistas."},
  {"t": "La visualización reemplaza al entrenamiento físico.", "r": "a", "e": "Lo complementa."},
  {"t": "Orlick estudió a atletas olímpicos para conocer sus estrategias mentales.", "r": "b", "e": "La rueda de la excelencia."}
  ]);
  LAB.quiz("equipo-motivacion-mitos", [
  {"t": "Un clima centrado en mejorar se asocia con más disfrute y menos abandono.", "r": "b", "e": "Según Duda."},
  {"t": "La cohesión social y la de tarea son lo mismo.", "r": "a", "e": "Carron las distinguió."},
  {"t": "Triplett encontró que los ciclistas eran más rápidos compitiendo contra otros.", "r": "b", "e": "En 1898."},
  {"t": "El ejercicio reemplaza siempre cualquier tratamiento para la depresión.", "r": "a", "e": "Ayuda, pero no siempre alcanza solo."},
  {"t": "Para la salud mental, la regularidad importa más que la intensidad.", "r": "b", "e": "Algo es mejor que nada."}
  ]);
  LAB.quiz("aceleradores-frenos-mitos", [
  {"t": "El deseo depende de un acelerador y de un freno.", "r": "b", "e": "El modelo de control dual."},
  {"t": "Si no aparece el deseo antes de empezar, hay un problema.", "r": "a", "e": "El deseo responsivo es normal."},
  {"t": "El estrés y el cansancio pueden frenar el deseo.", "r": "b", "e": "Son frenos frecuentes."},
  {"t": "Para aumentar el deseo, lo único que sirve es más estimulación.", "r": "a", "e": "Muchas veces ayuda más soltar los frenos."},
  {"t": "El mindfulness se estudió para dificultades del deseo.", "r": "b", "e": "Lori Brotto lo investigó."}
  ]);
  LAB.quiz("deseo-pareja-mitos", [
  {"t": "Para Perel, el deseo necesita cierta distancia y autonomía.", "r": "b", "e": "Ver al otro como alguien separado."},
  {"t": "La presión por rendir ayuda a disfrutar.", "r": "a", "e": "La ansiedad de desempeño suele apagar."},
  {"t": "Kaplan agregó el deseo al modelo de respuesta sexual.", "r": "b", "e": "Deseo, excitación y orgasmo."},
  {"t": "Que el deseo cambie en una relación larga significa que se terminó el amor.", "r": "a", "e": "Es frecuente que cambie."},
  {"t": "La focalización sensorial propone contacto sin presión por cumplir.", "r": "b", "e": "Según Masters y Johnson."}
  ]);
  LAB.quiz("diversidad-estigma-mitos", [
  {"t": "Evelyn Hooker mostró que no había más patología en hombres homosexuales no clínicos.", "r": "b", "e": "Estudio de 1957."},
  {"t": "La homosexualidad sigue figurando como trastorno en el DSM.", "r": "a", "e": "Se quitó en 1973."},
  {"t": "Los informes Kinsey usaron muestras representativas de toda la población.", "r": "a", "e": "Sus muestras tenían sesgos."},
  {"t": "Los nazis quemaron la biblioteca del instituto de Hirschfeld en 1933.", "r": "b", "e": "Una de las quemas de libros más conocidas."},
  {"t": "El caso Reimer fue un éxito de la teoría de Money.", "r": "a", "e": "Fue un fracaso con consecuencias trágicas."}
  ]);
  LAB.quiz("sentido-comunidad-mitos", [
  {"t": "Para Sarason, el sentido de comunidad debía ser un valor central.", "r": "b", "e": "En 1974."},
  {"t": "McMillan y Chavis describieron cuatro elementos del sentido de comunidad.", "r": "b", "e": "Pertenencia, influencia, necesidades y conexión."},
  {"t": "El capital social solo importa en la política.", "r": "a", "e": "Putnam lo asoció también con la salud y la educación."},
  {"t": "Una pertenencia fuerte nunca excluye a nadie.", "r": "a", "e": "Puede cerrar el grupo."},
  {"t": "Kelly propuso pensar las comunidades como ecosistemas.", "r": "b", "e": "La perspectiva ecológica."}
  ]);
  LAB.quiz("investigacion-accion-mitos", [
  {"t": "En la investigación acción participativa, la comunidad participa en todo el proceso.", "r": "b", "e": "Según Fals Borda."},
  {"t": "Fals Borda tomó la palabra «sentipensante» de pescadores colombianos.", "r": "b", "e": "Pensar con el corazón y sentir con la cabeza."},
  {"t": "El conocimiento popular no tiene valor científico.", "r": "a", "e": "La IAP lo reconoce como saber."},
  {"t": "Silvia Lane impulsó una psicología social crítica en Brasil.", "r": "b", "e": "Y fundó la ABRAPSO."},
  {"t": "Investigar con la comunidad significa que el académico no aporta nada.", "r": "a", "e": "Aporta, pero sin imponer."}
  ]);
  LAB.quiz("prevencion-poder-mitos", [
  {"t": "Albee sostenía que nunca habrá suficientes terapeutas.", "r": "b", "e": "Por eso defendía la prevención."},
  {"t": "Empoderar es lo mismo que dar ayuda.", "r": "a", "e": "Es aumentar el control sobre la propia vida."},
  {"t": "Prilleltensky une el bienestar con la justicia.", "r": "b", "e": "Bienestar personal, relacional y colectivo."},
  {"t": "La salud mental comunitaria prohíbe toda internación.", "r": "a", "e": "Propone internaciones breves cuando son necesarias."},
  {"t": "Cerrar manicomios sin abrir servicios comunitarios puede dejar a las personas solas.", "r": "b", "e": "Por eso hacen falta recursos."}
  ]);
  LAB.quiz("aprendizaje-significativo-mitos", [
  {"t": "Para Ausubel, lo más importante es lo que el alumno ya sabe.", "r": "b", "e": "Su frase más citada."},
  {"t": "Memorizar y comprender son lo mismo.", "r": "a", "e": "El aprendizaje memorístico queda aislado y se olvida."},
  {"t": "En la taxonomía revisada de Bloom, crear está en la cima.", "r": "b", "e": "Revisión de 2001."},
  {"t": "Cuanta más información se da a la vez, mejor se aprende.", "r": "a", "e": "La memoria de trabajo es limitada."},
  {"t": "Dewey creía que cualquier actividad educa por sí sola.", "r": "a", "e": "Insistía en la reflexión."}
  ]);
  LAB.quiz("practica-dificultad-mitos", [
  {"t": "Releer el apunte varias veces es la mejor forma de estudiar.", "r": "a", "e": "Tomarse preguntas y espaciar funciona mejor."},
  {"t": "Algunas dificultades al estudiar mejoran el aprendizaje duradero.", "r": "b", "e": "Las dificultades deseables de Bjork."},
  {"t": "Según Ericsson, alcanza con acumular 10.000 horas de cualquier práctica.", "r": "a", "e": "Él rechazó esa simplificación."},
  {"t": "Mezclar tipos de ejercicios puede ayudar más que practicar uno por uno.", "r": "b", "e": "La práctica intercalada."},
  {"t": "Aprender latín entrena automáticamente toda la mente.", "r": "a", "e": "Thorndike mostró que la transferencia es limitada."}
  ]);
  LAB.quiz("expectativas-aula-mitos", [
  {"t": "Las expectativas de un docente pueden influir en sus alumnos.", "r": "b", "e": "Aunque menos de lo que se popularizó."},
  {"t": "El estudio de Pigmalión nunca fue criticado.", "r": "a", "e": "Recibió muchas críticas metodológicas."},
  {"t": "Feuerstein sostenía que la inteligencia puede modificarse con mediación.", "r": "b", "e": "La modificabilidad cognitiva."},
  {"t": "Decir «sos muy inteligente» es la retroalimentación más útil.", "r": "a", "e": "Ayuda más hablar del proceso."},
  {"t": "Hattie destacó la retroalimentación entre lo que más influye.", "r": "b", "e": "En Visible Learning."}
  ]);
  LAB.quiz("demandas-recursos-mitos", [
  {"t": "Según Karasek, lo más dañino es mucha demanda con poco control.", "r": "b", "e": "Los trabajos de alta tensión."},
  {"t": "El burnout es una enfermedad mental oficial.", "r": "a", "e": "La OMS lo considera un fenómeno laboral."},
  {"t": "Siegrist mostró que enferma dar mucho y recibir poco.", "r": "b", "e": "El desequilibrio esfuerzo-recompensa."},
  {"t": "El burnout depende solo de la personalidad de quien lo sufre.", "r": "a", "e": "Depende sobre todo de las condiciones de trabajo."},
  {"t": "Los recursos laborales, como el apoyo, protegen del desgaste.", "r": "b", "e": "Según Bakker y Demerouti."}
  ]);
  LAB.quiz("sentido-trabajo-mitos", [
  {"t": "Para Herzberg, un buen sueldo alcanza para motivar.", "r": "a", "e": "Evita el malestar, pero no motiva por sí solo."},
  {"t": "Dejours distingue el trabajo prescrito del real.", "r": "b", "e": "Lo que se pide y lo que hay que hacer."},
  {"t": "El reconocimiento puede transformar el sufrimiento en placer en el trabajo.", "r": "b", "e": "Según Dejours."},
  {"t": "Jahoda mostró que el trabajo da más que dinero: estructura, contacto, identidad.", "r": "b", "e": "Los beneficios latentes."},
  {"t": "El mobbing es cualquier discusión puntual con un compañero.", "r": "a", "e": "Son conductas hostiles repetidas y prolongadas."}
  ]);
  LAB.quiz("equipo-cultura-mitos", [
  {"t": "La seguridad psicológica significa que nadie te exige nada.", "r": "a", "e": "Significa poder hablar sin miedo."},
  {"t": "En el estudio de Edmondson, los mejores equipos reportaban más errores.", "r": "b", "e": "Porque se animaban a decirlo."},
  {"t": "Para Schein, la cultura real está en los valores escritos en la pared.", "r": "a", "e": "Está sobre todo en los supuestos básicos."},
  {"t": "Según McGregor, lo que un jefe cree de su gente puede cumplirse.", "r": "b", "e": "Una profecía autocumplida."},
  {"t": "Los resultados de Hawthorne están libres de discusión.", "r": "a", "e": "Fueron reanalizados y discutidos."}
  ]);
  LAB.quiz("cerebro-recuerda-mitos", [
  {"t": "Tulving distinguió la memoria episódica de la semántica.", "r": "b", "e": "En 1972."},
  {"t": "Lashley encontró el lugar exacto donde se guarda cada recuerdo.", "r": "a", "e": "No lo encontró; propuso que estaba distribuido."},
  {"t": "Un lugar u olor puede traer recuerdos porque coincide con las pistas del aprendizaje.", "r": "b", "e": "Es la especificidad de la codificación."},
  {"t": "Usamos solo el 10 % del cerebro.", "r": "a", "e": "Es un neuromito."},
  {"t": "Recordar el pasado e imaginar el futuro usan capacidades parecidas.", "r": "b", "e": "El viaje mental en el tiempo."}
  ]);
  LAB.quiz("mapa-cuerpo-mitos", [
  {"t": "En el homúnculo de Penfield, las manos y la boca ocupan mucho espacio.", "r": "b", "e": "Por su gran sensibilidad y control."},
  {"t": "La caja de espejos de Ramachandran se usa para el dolor del miembro fantasma.", "r": "b", "e": "Con resultados variables."},
  {"t": "Según LeDoux, la amígdala es el centro del sentimiento consciente de miedo.", "r": "a", "e": "Él mismo corrigió esa idea."},
  {"t": "La heminegligencia es un problema de la vista.", "r": "a", "e": "Es un problema de la atención."},
  {"t": "La prosopagnosia del desarrollo afecta a alrededor del 2 % de las personas.", "r": "b", "e": "Muchas no lo saben."}
  ]);
  LAB.quiz("funciones-ejecutivas-mitos", [
  {"t": "Las funciones ejecutivas incluyen planificar, iniciar y frenar impulsos.", "r": "b", "e": "Según Goldberg y otros."},
  {"t": "Los juegos de entrenamiento cerebral mejoran mucho la vida diaria.", "r": "a", "e": "Tienen poca evidencia de transferencia."},
  {"t": "Barbara Wilson mostró la utilidad de las ayudas externas, como alarmas.", "r": "b", "e": "Por ejemplo, NeuroPage."},
  {"t": "Para Lezak, alcanza con el puntaje de un test.", "r": "a", "e": "Insistía en mirar a la persona entera."},
  {"t": "El cansancio y el estrés empeoran las funciones ejecutivas.", "r": "b", "e": "Les pasa a todos."}
  ]);
  LAB.quiz("atencion-restaurada-mitos", [
  {"t": "Los Kaplan propusieron que la naturaleza ayuda a recuperar la atención cansada.", "r": "b", "e": "La teoría de la restauración de la atención."},
  {"t": "En el estudio de Ulrich, los pacientes con vista a árboles se recuperaron un poco mejor.", "r": "b", "e": "Science, 1984."},
  {"t": "El déficit de naturaleza es un diagnóstico médico oficial.", "r": "a", "e": "Louv aclaró que es una metáfora."},
  {"t": "Un estudio encontró beneficios a partir de unas dos horas por semana en la naturaleza.", "r": "b", "e": "White y colegas, 2019."},
  {"t": "Caminar por un parque reemplaza cualquier tratamiento psicológico.", "r": "a", "e": "Puede complementar, no reemplazar."}
  ]);
  LAB.quiz("tierra-duele-mitos", [
  {"t": "La solastalgia es el malestar de ver cómo se degrada el lugar donde uno vive.", "r": "b", "e": "Acuñada por Glenn Albrecht."},
  {"t": "La ansiedad climática siempre es un trastorno mental.", "r": "a", "e": "Puede ser una respuesta razonable."},
  {"t": "Joanna Macy propone honrar el dolor por el mundo en lugar de esconderlo.", "r": "b", "e": "En el trabajo que reconecta."},
  {"t": "Harold Searles escribió sobre el ambiente no humano en 1960.", "r": "b", "e": "Un antecedente de la ecopsicología."},
  {"t": "Theodore Roszak acuñó la palabra ecopsicología.", "r": "b", "e": "En La voz de la Tierra, 1992."}
  ]);
  LAB.quiz("animales-companeros-mitos", [
  {"t": "Boris Levinson notó que su perro ayudaba a un chico retraído en la consulta.", "r": "b", "e": "El perro se llamaba Jingles."},
  {"t": "La evidencia sobre terapias con animales es definitiva y muy sólida.", "r": "a", "e": "Todavía es limitada."},
  {"t": "Temple Grandin diseñó instalaciones para reducir el estrés del ganado.", "r": "b", "e": "Mirando lo que veían los animales."},
  {"t": "Todas las personas autistas piensan en imágenes.", "r": "a", "e": "Grandin describe su propia experiencia."},
  {"t": "El duelo por un animal no puede ser tan intenso como otros duelos.", "r": "a", "e": "Puede doler mucho, aunque a veces no se reconozca."}
  ]);
  LAB.quiz("dimensiones-culturales-mitos", [
  {"t": "Hofstede propuso sus dimensiones a partir de encuestas a empleados de IBM.", "r": "b", "e": "Entre 1967 y 1973."},
  {"t": "Las dimensiones de un país describen bien a cada persona de ese país.", "r": "a", "e": "Son promedios; dentro de cada país hay mucha variedad."},
  {"t": "Triandis distinguió formas horizontales y verticales de individualismo y colectivismo.", "r": "b", "e": "Igualdad o jerarquía."},
  {"t": "Nisbett encontró diferencias en cómo personas de distintas culturas describen una escena.", "r": "b", "e": "El estudio del acuario."},
  {"t": "El colectivismo es una forma inferior de organización.", "r": "a", "e": "Ninguna orientación es mejor en sí misma."}
  ]);
  LAB.quiz("aculturacion-mitos", [
  {"t": "Para Berry, la aculturación implica dos preguntas: mantener la cultura propia y relacionarse con la nueva.", "r": "b", "e": "De ahí salen cuatro estrategias."},
  {"t": "Las personas siempre eligen libremente su estrategia de aculturación.", "r": "a", "e": "La discriminación puede empujar a estrategias no elegidas."},
  {"t": "Achotegui considera el síndrome de Ulises una enfermedad mental.", "r": "a", "e": "Lo considera una reacción a condiciones extremas."},
  {"t": "Kleinman distinguió entre la enfermedad biológica y la dolencia vivida.", "r": "b", "e": "Disease e illness."},
  {"t": "Preguntar al paciente qué cree que tiene es parte de los modelos explicativos.", "r": "b", "e": "Según Kleinman."}
  ]);
  LAB.quiz("mente-cultural-mitos", [
  {"t": "Rogoff estudió cómo los chicos aprenden participando en actividades con otros.", "r": "b", "e": "La participación guiada."},
  {"t": "Shweder propuso que toda la moral se reduce a evitar el daño.", "r": "a", "e": "Propuso tres éticas: autonomía, comunidad y divinidad."},
  {"t": "La investigación de Mead en Samoa no recibió críticas.", "r": "a", "e": "Derek Freeman la criticó en 1983."},
  {"t": "WEIRD significa occidental, educado, industrializado, rico y democrático.", "r": "b", "e": "Henrich, Heine y Norenzayan, 2010."},
  {"t": "Cole mostró que los resultados en tareas cognitivas dependen de que la tarea sea familiar.", "r": "b", "e": "En sus estudios en Liberia."}
  ]);
  LAB.quiz("coherencia-salud-mitos", [
  {"t": "Antonovsky se preguntó qué nos mantiene sanos, no solo qué nos enferma.", "r": "b", "e": "Es la salutogénesis."},
  {"t": "El modelo biopsicosocial dice que todas las enfermedades son psicológicas.", "r": "a", "e": "Integra lo biológico, lo psicológico y lo social."},
  {"t": "Las ideas que tenemos sobre una enfermedad pueden influir en cómo nos cuidamos.", "r": "b", "e": "Según Leventhal."},
  {"t": "Si alguien se enferma, es porque no pensó de forma positiva.", "r": "a", "e": "Enfermarse no es una falla personal."},
  {"t": "La personalidad resistente incluye compromiso, control y desafío.", "r": "b", "e": "Según Kobasa."}
  ]);
  LAB.quiz("etapas-cambio-mitos", [
  {"t": "Para Prochaska y DiClemente, la recaída forma parte del proceso de cambio.", "r": "b", "e": "No es un fracaso."},
  {"t": "Confrontar con fuerza a alguien suele ayudarlo a cambiar.", "r": "a", "e": "Miller notó que suele generar resistencia."},
  {"t": "Sentir ambivalencia ante un cambio es normal.", "r": "b", "e": "Querer y no querer a la vez."},
  {"t": "La entrevista motivacional busca que la persona exprese sus propias razones.", "r": "b", "e": "Es el discurso de cambio."},
  {"t": "El modelo de las etapas no recibió críticas.", "r": "a", "e": "Robert West, entre otros, lo criticó."}
  ]);
  LAB.quiz("cuerpo-escucha-mitos", [
  {"t": "Cannon describió la respuesta de lucha o huida.", "r": "b", "e": "En 1915."},
  {"t": "Según la teoría de la compuerta, la atención y las emociones influyen en el dolor.", "r": "b", "e": "Melzack y Wall, 1965."},
  {"t": "Si un placebo te alivia, tu dolor era imaginario.", "r": "a", "e": "El dolor y su alivio son reales."},
  {"t": "El nocebo es cuando las expectativas negativas causan síntomas.", "r": "b", "e": "Por ejemplo, al leer efectos adversos."},
  {"t": "En los estudios de Cohen, el estrés no influyó en los resfríos.", "r": "a", "e": "Más estrés, más riesgo de resfriarse."}
  ]);
  LAB.quiz("memoria-maleable-mitos", [
  {"t": "La memoria funciona como una grabación fiel.", "r": "a", "e": "Se reconstruye cada vez que recordamos."},
  {"t": "La forma de hacer una pregunta puede cambiar lo que recuerda un testigo.", "r": "b", "e": "Loftus y Palmer, 1974."},
  {"t": "Que la memoria sea maleable significa que las víctimas de abuso no recuerdan bien.", "r": "a", "e": "La mayoría de las personas recuerda lo que vivió."},
  {"t": "Las preguntas repetidas y sugestivas pueden llevar a niños a relatar hechos falsos.", "r": "b", "e": "Estudio Sam Stone."},
  {"t": "Münsterberg publicó On the Witness Stand en 1908.", "r": "b", "e": "Fue un pionero de la psicología forense."}
  ]);
  LAB.quiz("interrogatorio-mitos", [
  {"t": "Nadie confiesa un delito que no cometió.", "r": "a", "e": "Muchas condenas erróneas incluyeron confesiones falsas."},
  {"t": "La seguridad de un testigo en el juicio garantiza que tenga razón.", "r": "a", "e": "La seguridad puede crecer sin que crezca la exactitud."},
  {"t": "En una rueda a doble ciego, quien la conduce no sabe quién es el sospechoso.", "r": "b", "e": "Así no influye sin querer."},
  {"t": "Evitar la mirada es una señal confiable de mentira.", "r": "a", "e": "Se relaciona poco con mentir."},
  {"t": "El polígrafo mide la activación fisiológica, no la mentira.", "r": "b", "e": "Y tiene problemas de validez."}
  ]);
  LAB.quiz("riesgo-cambio-mitos", [
  {"t": "La PCL-R de Hare es un diagnóstico oficial del DSM.", "r": "a", "e": "El DSM habla de trastorno antisocial de la personalidad."},
  {"t": "Lombroso demostró que los criminales se reconocen por la cara.", "r": "a", "e": "Su teoría fue refutada."},
  {"t": "Los programas adecuados pueden reducir la reincidencia.", "r": "b", "e": "Según los metaanálisis del modelo RNR."},
  {"t": "Para Andrews y Bonta, conviene dar más intervención a quien tiene más riesgo.", "r": "b", "e": "Es el principio de riesgo."},
  {"t": "Pensar en la reinserción implica restar importancia al daño de las víctimas.", "r": "a", "e": "Son cosas distintas."}
  ]);
  LAB.quiz("relacion-terapeutica-mitos", [
  {"t": "La FAP usa la relación terapéutica como lugar de cambio.", "r": "b", "e": "Kohlenberg y Tsai, 1991."},
  {"t": "Para la terapia de esquemas, los esquemas se forman cuando necesidades de la infancia no fueron cubiertas.", "r": "b", "e": "Según Jeffrey Young."},
  {"t": "Mentalizar es adivinar con certeza lo que piensa el otro.", "r": "a", "e": "Es entender la conducta en términos de estados mentales, con curiosidad."},
  {"t": "La terapia basada en la mentalización se desarrolló para el trastorno límite.", "r": "b", "e": "Por Bateman y Fonagy."},
  {"t": "La reparentalización limitada significa que el terapeuta reemplaza a los padres.", "r": "a", "e": "Ofrece, dentro de límites, algo de lo que faltó."}
  ]);
  LAB.quiz("pareja-aceptacion-mitos", [
  {"t": "La terapia de pareja integral combina cambio y aceptación.", "r": "b", "e": "Jacobson y Christensen."},
  {"t": "Aceptar una diferencia significa resignarse a cualquier cosa.", "r": "a", "e": "Aceptar no es tolerar el maltrato ni renunciar a pedir."},
  {"t": "La distancia unificada propone mirar juntos el problema como un tercero.", "r": "b", "e": "A veces con humor."},
  {"t": "Si hay violencia en la pareja, la terapia de pareja es la primera opción.", "r": "a", "e": "La prioridad es la seguridad."},
  {"t": "En un gran ensayo, alrededor de la mitad de las parejas con problemas graves mejoró a largo plazo.", "r": "b", "e": "Christensen y colegas, 2010."}
  ]);
  LAB.quiz("procesos-mitos", [
  {"t": "La RFT es la base teórica de la terapia de aceptación y compromiso.", "r": "b", "e": "Hayes, Barnes-Holmes y Roche."},
  {"t": "La MBCT se pensó sobre todo para prevenir recaídas en la depresión.", "r": "b", "e": "En personas con varios episodios."},
  {"t": "Las terapias de tercera generación son siempre mucho mejores que la TCC clásica.", "r": "a", "e": "En general, los resultados son parecidos."},
  {"t": "La terapia basada en procesos propone tratar lo que mantiene el sufrimiento de cada persona.", "r": "b", "e": "Hofmann y Hayes."},
  {"t": "Ver un pensamiento como un evento mental significa que no importa.", "r": "a", "e": "Significa tomar distancia, no ignorarlo."}
  ]);
  LAB.quiz("emociones-alarmas-mitos", [
  {"t": "Darwin escribió sobre la expresión de las emociones en humanos y animales.", "r": "b", "e": "En 1872."},
  {"t": "Según Nesse, la ansiedad se dispara de más porque una falsa alarma cuesta menos que no reaccionar.", "r": "b", "e": "Es el principio del detector de humo."},
  {"t": "Si una emoción tiene una función evolutiva, hay que aguantarla aunque sea intensa.", "r": "a", "e": "La ansiedad o la tristeza intensas merecen tratamiento."},
  {"t": "Que los celos tengan raíces evolutivas justifica controlar a la pareja.", "r": "a", "e": "Explicar no es justificar."},
  {"t": "Todas las expresiones emocionales son idénticas en todas las culturas.", "r": "a", "e": "La cultura modula cómo y cuándo se muestran."}
  ]);
  LAB.quiz("cerebro-social-mitos", [
  {"t": "Dunbar propuso que podemos mantener unas 150 relaciones estables.", "r": "b", "e": "Aunque el número exacto se discute."},
  {"t": "Para Dunbar, el chisme puede cumplir la función del acicalamiento.", "r": "b", "e": "Mantiene los vínculos."},
  {"t": "Trivers explicó la cooperación entre no parientes con el altruismo recíproco.", "r": "b", "e": "En 1971."},
  {"t": "La regla de Hamilton explica el altruismo hacia desconocidos.", "r": "a", "e": "Explica la ayuda a los parientes."},
  {"t": "De Waal mostró que los primates buscan reconciliarse después de un conflicto.", "r": "b", "e": "En chimpancés y otros primates."}
  ]);
  LAB.quiz("desajuste-mitos", [
  {"t": "El desajuste evolutivo describe tendencias útiles en el pasado que hoy causan problemas.", "r": "b", "e": "Como el gusto por el azúcar."},
  {"t": "El ambiente ancestral fue un paraíso sin problemas.", "r": "a", "e": "Había hambre, violencia y enfermedades."},
  {"t": "Hrdy propuso que los humanos evolucionamos como criadores cooperativos.", "r": "b", "e": "Con ayuda de abuelas, hermanos y otros."},
  {"t": "Gould y Lewontin sostuvieron que todo rasgo es una adaptación.", "r": "a", "e": "Advirtieron que algunos son subproductos."},
  {"t": "La falacia naturalista confunde lo natural con lo bueno.", "r": "b", "e": "Es una de las críticas frecuentes."}
  ]);
  LAB.quiz("rasgos-mitos", [
  {"t": "Los Cinco Grandes son apertura, responsabilidad, extraversión, amabilidad y neuroticismo.", "r": "b", "e": "Según McCrae y Costa."},
  {"t": "La personalidad no cambia nada en la adultez.", "r": "a", "e": "Es bastante estable, pero cambia de forma moderada."},
  {"t": "El modelo HEXACO suma el factor honestidad-humildad.", "r": "b", "e": "Propuesto por Ashton y Lee."},
  {"t": "Para Gray, el sistema de inhibición es sensible a la recompensa.", "r": "a", "e": "Es sensible al castigo y la novedad; el de activación, a la recompensa."},
  {"t": "Un test rápido de internet mide con precisión tu personalidad.", "r": "a", "e": "Las versiones breves tienen poca precisión."}
  ]);
  LAB.quiz("situaciones-relatos-mitos", [
  {"t": "Mischel mostró que los rasgos predicen poco la conducta en situaciones concretas.", "r": "b", "e": "En Personality and Assessment (1968)."},
  {"t": "El test del malvavisco predice con fuerza el éxito futuro.", "r": "a", "e": "Una replicación de 2018 encontró efectos mucho menores."},
  {"t": "Los perfiles «si… entonces» describen patrones estables según la situación.", "r": "b", "e": "Propuestos con Yuichi Shoda."},
  {"t": "McAdams propuso tres niveles: rasgos, adaptaciones y relato.", "r": "b", "e": "La identidad narrativa es el tercero."},
  {"t": "Toda historia de vida debería tener un final redentor.", "r": "a", "e": "Forzar un lado bueno puede doler."}
  ]);
  LAB.quiz("inteligencia-herencia-mitos", [
  {"t": "Binet creía que la inteligencia es una cantidad fija.", "r": "a", "e": "Sostenía que puede desarrollarse."},
  {"t": "Los puntajes de cociente intelectual subieron durante el siglo XX.", "r": "b", "e": "Es el efecto Flynn."},
  {"t": "La inteligencia cristalizada suele crecer con la edad.", "r": "b", "e": "Por la experiencia acumulada."},
  {"t": "Heredabilidad alta significa que el ambiente no importa.", "r": "a", "e": "Describe poblaciones y cambia según el ambiente."},
  {"t": "Galton acuñó la palabra eugenesia.", "r": "b", "e": "En 1883; hoy sus ideas se rechazan."}
  ]);
  LAB.quiz("estilo-vida-mitos", [
  {"t": "Para Adler, el primer recuerdo dice algo de cómo vemos la vida hoy.", "r": "b", "e": "No importa si es exacto."},
  {"t": "Los grandes estudios confirman que el orden de nacimiento define la personalidad.", "r": "a", "e": "No encontraron efectos importantes."},
  {"t": "El sentimiento de inferioridad es universal según Adler.", "r": "b", "e": "Todos empezamos la vida pequeños y dependientes."},
  {"t": "Los recuerdos tempranos son una prueba diagnóstica validada.", "r": "a", "e": "Son una herramienta para conversar."},
  {"t": "Los Ansbacher ordenaron la obra de Adler en un libro de 1956.", "r": "b", "e": "The Individual Psychology of Alfred Adler."}
  ]);
  LAB.quiz("aliento-mitos", [
  {"t": "Dreikurs propuso cuatro metas del mal comportamiento.", "r": "b", "e": "Atención, poder, venganza y mostrar insuficiencia."},
  {"t": "El aliento y el elogio son lo mismo.", "r": "a", "e": "El aliento valora el esfuerzo; el elogio, el resultado."},
  {"t": "Las consecuencias lógicas deben estar relacionadas con la conducta.", "r": "b", "e": "Y acordarse con respeto."},
  {"t": "La disciplina positiva propone ser permisivo.", "r": "a", "e": "Propone firmeza y amabilidad a la vez."},
  {"t": "Dreikurs fundó en Chicago el instituto que hoy es la Universidad Adler.", "r": "b", "e": "Tras emigrar en 1937."}
  ]);
  LAB.quiz("coraje-comunidad-mitos", [
  {"t": "Para Adler, el sentimiento de comunidad es la medida de la salud psíquica.", "r": "b", "e": "El interés genuino por los otros."},
  {"t": "Las tres tareas de la vida son trabajo, amistad y amor.", "r": "b", "e": "Según Adler."},
  {"t": "La separación de tareas significa no ocuparse de nadie.", "r": "a", "e": "Significa distinguir lo propio de lo ajeno."},
  {"t": "El sentimiento de comunidad implica sacrificarse siempre por los demás.", "r": "a", "e": "No es olvidarse de uno."},
  {"t": "El coraje de no gustar es un libro de Kishimi y Koga.", "r": "b", "e": "Publicado en Japón en 2013."}
  ]);
  LAB.quiz("ecosistema-mitos", [
  {"t": "Bronfenbrenner propuso que el desarrollo ocurre en sistemas encajados.", "r": "b", "e": "Del microsistema al macrosistema."},
  {"t": "El exosistema son los entornos en los que la persona participa directamente.", "r": "a", "e": "Son entornos que la afectan sin que participe, como el trabajo de los padres."},
  {"t": "En Kauai, ningún chico de alto riesgo llegó bien a la adultez.", "r": "a", "e": "Alrededor de un tercio lo logró."},
  {"t": "Los chicos adoptados de orfanatos rumanos tras pocos meses se recuperaron casi por completo.", "r": "b", "e": "Según el estudio de Rutter."},
  {"t": "Los bebés señalan solo para pedir cosas.", "r": "a", "e": "También señalan para compartir la atención."}
  ]);
  LAB.quiz("temperamento-ambiente-mitos", [
  {"t": "Thomas y Chess describieron tres tipos: fácil, difícil y lento para entusiasmarse.", "r": "b", "e": "Muchos chicos no encajan en ninguno."},
  {"t": "Un niño de temperamento difícil está destinado a tener problemas.", "r": "a", "e": "Depende de la bondad de ajuste con su ambiente."},
  {"t": "Los monos de Harlow preferían la madre de alambre que daba leche.", "r": "a", "e": "Preferían la de tela, que daba contacto."},
  {"t": "Pikler propuso sentar al bebé lo antes posible para estimularlo.", "r": "a", "e": "Propuso el movimiento libre, a su ritmo."},
  {"t": "La evidencia sobre el método Montessori es todavía limitada.", "r": "b", "e": "Hay estudios favorables con muestras chicas."}
  ]);
  LAB.quiz("identidad-relato-mitos", [
  {"t": "Marcia describió cuatro estados de identidad.", "r": "b", "e": "Difusión, hipotecada, moratoria y lograda."},
  {"t": "La identidad hipotecada es un compromiso asumido sin explorar alternativas.", "r": "b", "e": "Por ejemplo, seguir la carrera que eligió la familia."},
  {"t": "La adultez emergente es igual en todos los países.", "r": "a", "e": "Depende del contexto económico y cultural."},
  {"t": "Bruner llamó andamiaje al apoyo que se retira a medida que el niño gana competencia.", "r": "b", "e": "Con Wood y Ross, en 1976."},
  {"t": "Una vez lograda, la identidad ya no cambia.", "r": "a", "e": "Puede revisarse a lo largo de la vida."}
  ]);
  LAB.quiz("envejecer-bien-mitos", [
  {"t": "Para Baltes, el desarrollo termina en la adultez temprana.", "r": "a", "e": "Dura toda la vida, con ganancias y pérdidas."},
  {"t": "SOC significa selección, optimización y compensación.", "r": "b", "e": "Tres estrategias para envejecer bien."},
  {"t": "Las personas mayores tienden a reducir su red social y priorizar vínculos significativos.", "r": "b", "e": "Según la selectividad socioemocional."},
  {"t": "En promedio, el bienestar emocional empeora siempre con la edad.", "r": "a", "e": "Suele mejorar, aunque no en todos los casos."},
  {"t": "La selectividad socioemocional depende solo de la edad.", "r": "a", "e": "Depende de cómo se percibe el tiempo que queda."}
  ]);
  LAB.quiz("atomo-social-mitos", [
  {"t": "Moreno llamó átomo social a las personas significativas para alguien.", "r": "b", "e": "Cercanas o lejanas, vivas o no."},
  {"t": "El sociograma es un dibujo de las elecciones y rechazos de un grupo.", "r": "b", "e": "Lo presentó en Who Shall Survive? (1934)."},
  {"t": "Bustos propuso tres clusters de roles: materno, paterno y fraterno.", "r": "b", "e": "Que se aprenden en la familia."},
  {"t": "El síndrome de aniversario tiene un fuerte respaldo empírico.", "r": "a", "e": "Las coincidencias pueden deberse al azar o a la búsqueda selectiva."},
  {"t": "Un patrón familiar determina el destino de cada persona.", "r": "a", "e": "Un patrón no es un destino."}
  ]);
  LAB.quiz("teatro-oprimido-mitos", [
  {"t": "Boal creó el teatro del oprimido.", "r": "b", "e": "Influido por Paulo Freire."},
  {"t": "En el teatro foro, el público solo mira.", "r": "a", "e": "Los espectadores interrumpen y prueban otras salidas."},
  {"t": "El policía en la cabeza son prohibiciones que interiorizamos.", "r": "b", "e": "Una técnica de El arco iris del deseo."},
  {"t": "Boal fue encarcelado por la dictadura brasileña.", "r": "b", "e": "En 1971, y luego vivió en el exilio."},
  {"t": "El teatro del oprimido es una forma de psicoterapia individual.", "r": "a", "e": "Es teatro, con objetivos sociales y políticos."}
  ]);
  LAB.quiz("escena-rol-mitos", [
  {"t": "La realidad suplementaria representa escenas que nunca ocurrieron.", "r": "b", "e": "Una despedida que no hubo, por ejemplo."},
  {"t": "Rojas-Bermúdez introdujo el psicodrama en la Argentina.", "r": "b", "e": "A comienzos de los años sesenta."},
  {"t": "Un objeto intermediario es un objeto que permite comunicarse sin contacto directo amenazante.", "r": "b", "e": "Como un títere."},
  {"t": "Para hacer psicodrama hay que saber actuar.", "r": "a", "e": "No se trata de actuar bien, sino de explorar."},
  {"t": "El teatro playback representa historias inventadas por los actores.", "r": "a", "e": "Representa historias reales del público."}
  ]);
  LAB.quiz("voz-propia-mitos", [
  {"t": "Gilligan propuso la ética del cuidado frente a la ética de la justicia de Kohlberg.", "r": "b", "e": "En In a Different Voice (1982)."},
  {"t": "Los metaanálisis mostraron enormes diferencias de género en el razonamiento moral.", "r": "a", "e": "Las diferencias encontradas fueron pequeñas."},
  {"t": "Para Baker Miller, madurar es necesitar cada vez menos de los demás.", "r": "a", "e": "Propuso que crecemos en relación."},
  {"t": "Harvard le otorgó el doctorado a Mary Calkins en 1895.", "r": "a", "e": "Se lo negó por ser mujer."},
  {"t": "Calkins fue la primera mujer presidenta de la Asociación Estadounidense de Psicología.", "r": "b", "e": "En 1905."}
  ]);
  LAB.quiz("roles-genero-mitos", [
  {"t": "Bem propuso medir masculinidad y feminidad como dimensiones separadas.", "r": "b", "e": "Con su Inventario de Roles Sexuales (1974)."},
  {"t": "Hyde encontró que en la mayoría de los rasgos las diferencias de género son grandes.", "r": "a", "e": "La mayoría eran pequeñas o casi nulas."},
  {"t": "Hollingworth mostró que la menstruación reduce el rendimiento mental.", "r": "a", "e": "No encontró ninguna caída."},
  {"t": "Chodorow propuso la crianza compartida para cambiar la división del cuidado.", "r": "b", "e": "Si varones y mujeres cuidan por igual."},
  {"t": "Los esquemas de género se aprenden.", "r": "b", "e": "Según Bem, organizamos el mundo según el género porque lo aprendemos."}
  ]);
  LAB.quiz("cuidado-carga-mitos", [
  {"t": "Para bell hooks, el amor y el abuso pueden coexistir.", "r": "a", "e": "Sostuvo que no pueden coexistir."},
  {"t": "bell hooks definió el amor como una práctica.", "r": "b", "e": "Cuidado, compromiso, conocimiento, responsabilidad, respeto y confianza."},
  {"t": "Burin estudió el techo de cristal.", "r": "b", "e": "Las barreras invisibles en la carrera de las mujeres."},
  {"t": "Para Burin, el malestar de las mujeres es solo un problema individual.", "r": "a", "e": "Lo vinculó también con las condiciones de vida."},
  {"t": "La carga mental del cuidado incluye pensar, anticipar y recordar.", "r": "b", "e": "No solo las tareas visibles."}
  ]);
  LAB.quiz("seguridad-reconexion-mitos", [
  {"t": "Para Herman, la recuperación empieza por contar todo lo que pasó.", "r": "a", "e": "Empieza por la seguridad."},
  {"t": "El trauma complejo resulta de un daño prolongado y repetido.", "r": "b", "e": "Según Herman."},
  {"t": "Walker describió un ciclo de tensión, explosión y arrepentimiento.", "r": "b", "e": "En The Battered Woman (1979)."},
  {"t": "Todas las relaciones violentas siguen exactamente el ciclo de Walker.", "r": "a", "e": "Hay violencia y control sin ese patrón."},
  {"t": "Si alguien se queda en una relación violenta es porque quiere.", "r": "a", "e": "Influyen el miedo, la dependencia, las amenazas y más."}
  ]);
  LAB.quiz("atribuciones-mitos", [
  {"t": "Heider fundó la teoría de la atribución.", "r": "b", "e": "En The Psychology of Interpersonal Relations (1958)."},
  {"t": "Solemos explicar la conducta ajena por la situación más que por la persona.", "r": "a", "e": "Tendemos a lo contrario: es el error fundamental de atribución."},
  {"t": "En la animación de Heider y Simmel, la gente vio intenciones en figuras geométricas.", "r": "b", "e": "Un triángulo «matón», por ejemplo."},
  {"t": "Fiske propuso que juzgamos a los grupos por su calidez y su competencia.", "r": "b", "e": "El modelo del contenido de los estereotipos."},
  {"t": "La mera exposición hace que lo repetido nos guste menos.", "r": "a", "e": "En general nos gusta más, sobre todo si era neutro."}
  ]);
  LAB.quiz("espectador-mitos", [
  {"t": "Darley y Latané mostraron que, con más testigos, cada uno ayuda menos.", "r": "b", "e": "Por la difusión de la responsabilidad."},
  {"t": "En el caso Kitty Genovese hubo 38 testigos que vieron todo y no hicieron nada.", "r": "a", "e": "El relato del diario fue exagerado; algunos llamaron a la policía."},
  {"t": "En conflictos reales grabados por cámaras, casi siempre alguien interviene.", "r": "b", "e": "En nueve de cada diez casos, según un estudio de 2020."},
  {"t": "Janis propuso designar un abogado del diablo para evitar el pensamiento grupal.", "r": "b", "e": "Junto con otros remedios."},
  {"t": "En Robbers Cave, el conflicto se resolvió con charlas sobre la paz.", "r": "a", "e": "Se redujo con objetivos que exigían cooperar."}
  ]);
  LAB.quiz("representaciones-mitos", [
  {"t": "Moscovici propuso la teoría de las representaciones sociales.", "r": "b", "e": "En 1961."},
  {"t": "Una minoría nunca puede influir en la mayoría.", "r": "a", "e": "Moscovici mostró que una minoría consistente puede hacerlo."},
  {"t": "Jodelet estudió un pueblo donde familias alojaban a pacientes psiquiátricos.", "r": "b", "e": "Ainay-le-Château, en Francia."},
  {"t": "La amenaza del estereotipo se replicó siempre con efectos grandes.", "r": "a", "e": "Los estudios posteriores encontraron efectos más pequeños y variables."},
  {"t": "El test de asociación implícita sirve para diagnosticar si una persona es racista.", "r": "a", "e": "Predice poco la conducta individual."}
  ]);
  LAB.quiz("persuasion-evidencia-mitos", [
  {"t": "La reciprocidad es uno de los principios de Cialdini.", "r": "b", "e": "Junto con la prueba social, la autoridad y la escasez."},
  {"t": "Valoramos menos lo que nos costó conseguir.", "r": "a", "e": "Aronson mostró que tendemos a valorarlo más."},
  {"t": "En 2015, la mayoría de los 100 estudios replicados dio el mismo resultado.", "r": "a", "e": "Alrededor del 36% dio resultados significativos."},
  {"t": "El prerregistro consiste en declarar las hipótesis antes de recoger los datos.", "r": "b", "e": "Es una de las respuestas a la crisis."},
  {"t": "La crisis de replicación significa que toda la psicología es falsa.", "r": "a", "e": "Muchos hallazgos sí se replicaron."}
  ]);
  LAB.quiz("aferramiento-mitos", [
  {"t": "Imre Hermann describió un instinto de aferrarse.", "r": "b", "e": "Observando bebés y primates."},
  {"t": "Bowlby nunca citó a Hermann.", "r": "a", "e": "Lo citó como antecedente de la teoría del apego."},
  {"t": "Langmeier y Matějček describieron la privación psíquica en la infancia.", "r": "b", "e": "En 1963, en Praga."},
  {"t": "Si un chico tiene todo lo material, no puede sufrir privación psíquica.", "r": "a", "e": "Puede faltar vínculo, estimulación o sentido aunque no falte nada material."},
  {"t": "Una de las cinco necesidades es un futuro abierto.", "r": "b", "e": "Junto con estimulación, sentido, vínculo e identidad."}
  ]);
  LAB.quiz("respeto-nino-mitos", [
  {"t": "Korczak escribió El derecho del niño al respeto.", "r": "b", "e": "En 1929."},
  {"t": "El orfanato de Korczak tenía un tribunal de los propios chicos.", "r": "b", "e": "Y un parlamento y un periódico."},
  {"t": "Para Korczak, los chicos son personas recién cuando crecen.", "r": "a", "e": "Para él, son personas plenas hoy."},
  {"t": "Korczak abandonó a los chicos en 1942 para salvarse.", "r": "a", "e": "Se negó a abandonarlos y fue con ellos a Treblinka."},
  {"t": "Se lo considera un inspirador de la Convención sobre los Derechos del Niño.", "r": "b", "e": "Aprobada en 1989."}
  ]);
  LAB.quiz("trabajo-curso-mitos", [
  {"t": "El estudio de Marienthal encontró que el desempleo produce sobre todo rebelión.", "r": "a", "e": "Encontró sobre todo apatía y resignación."},
  {"t": "Jahoda propuso que el trabajo estructura el tiempo.", "r": "b", "e": "Es una de sus funciones latentes."},
  {"t": "Las funciones latentes del trabajo incluyen el contacto social.", "r": "b", "e": "Y el propósito, el estatus y la actividad."},
  {"t": "Charlotte Bühler estudió las metas a lo largo de la vida.", "r": "b", "e": "En El curso de la vida humana como problema psicológico (1933)."},
  {"t": "Karl Bühler propuso el modelo del órganon del lenguaje.", "r": "b", "e": "Expresión, apelación y representación."}
  ]);
  LAB.quiz("destino-familiar-mitos", [
  {"t": "El test de Szondi tiene buen respaldo empírico.", "r": "a", "e": "No mostró validez en los estudios."},
  {"t": "Szondi propuso un inconsciente familiar.", "r": "b", "e": "Entre el personal de Freud y el colectivo de Jung."},
  {"t": "Kępiński estudió a sobrevivientes de Auschwitz.", "r": "b", "e": "Con su equipo de Cracovia."},
  {"t": "En los clubes de Hudolin participa solo la persona que bebe.", "r": "a", "e": "Participa toda la familia."},
  {"t": "Hudolin creó el primer club en Zagreb en 1964.", "r": "b", "e": "El método se difundió luego en Italia."}
  ]);
  LAB.quiz("aldea-mitos", [
  {"t": "Thomas Lambo creó en Aro una aldea donde los pacientes vivían con sus familias.", "r": "b", "e": "Desde 1954, en Nigeria."},
  {"t": "En Fann, Henri Collomb prohibía la presencia de las familias.", "r": "a", "e": "Al contrario: abrió el hospital a las familias."},
  {"t": "El pënc de Fann se inspiraba en la asamblea de la aldea senegalesa.", "r": "b", "e": "Reunía a pacientes, familias y equipo."},
  {"t": "En Uganda, la terapia grupal la conducían solo psiquiatras.", "r": "a", "e": "La conducían facilitadores locales con formación breve."},
  {"t": "La terapia interpersonal trabaja sobre el duelo, los conflictos, los cambios de rol y el aislamiento.", "r": "b", "e": "Son sus cuatro áreas."}
  ]);
  LAB.quiz("pensar-demasiado-mitos", [
  {"t": "Kufungisisa significa pensar demasiado en shona.", "r": "b", "e": "Es una palabra de Zimbabue."},
  {"t": "El DSM-5 no menciona la kufungisisa.", "r": "a", "e": "La incluye entre los conceptos culturales de malestar."},
  {"t": "El brain fag se describió en estudiantes nigerianos.", "r": "b", "e": "Raymond Prince, 1960."},
  {"t": "Pensar más en un problema siempre ayuda a resolverlo.", "r": "a", "e": "Dar vueltas sin avanzar suele aumentar el malestar."},
  {"t": "El Friendship Bench usa la resolución de problemas.", "r": "b", "e": "Con trabajadoras comunitarias de salud."}
  ]);
  LAB.quiz("desarrollo-contexto-mitos", [
  {"t": "Nsamenang propuso una teoría del desarrollo desde Camerún.", "r": "b", "e": "Human Development in Cultural Context, 1992."},
  {"t": "Para Nsamenang, solo los padres crían a los hijos.", "r": "a", "e": "Destacó a los hermanos y la familia extensa."},
  {"t": "La psicología del desarrollo clásica se basó casi solo en niños occidentales.", "r": "b", "e": "Fue una de sus críticas."},
  {"t": "Nwoye propuso definir la psicología africana desde las propias cosmovisiones.", "r": "b", "e": "En un artículo de 2015."},
  {"t": "Las responsabilidades tempranas siempre son buenas para los chicos.", "r": "a", "e": "Pueden enseñar, pero también pueden volverse una carga excesiva."}
  ]);
  LAB.quiz("mirada-identidad-mitos", [
  {"t": "Manganyi escribió Being-Black-in-the-World.", "r": "b", "e": "En 1973, bajo el apartheid."},
  {"t": "Para Manganyi, el racismo no afecta la experiencia del cuerpo.", "r": "a", "e": "Estudió justamente cómo se inscribe en el cuerpo."},
  {"t": "Black Hamlet narra el trabajo de Wulf Sachs con un sanador.", "r": "b", "e": "John Chavafambira, en Johannesburgo."},
  {"t": "Wulf Sachs nació en Sudáfrica.", "r": "a", "e": "Nació en Lituania y se instaló en Sudáfrica en 1922."},
  {"t": "Manganyi escribió biografías de artistas y escritores.", "r": "b", "e": "Como forma de comprender la vida psíquica."}
  ]);
  LAB.quiz("penas-mitos", [
  {"t": "Al-Kindi propuso ver los bienes materiales como prestados.", "r": "b", "e": "En Sobre el modo de alejar las penas."},
  {"t": "Para al-Kindi, toda tristeza se cura pensando bien.", "r": "a", "e": "Sus consejos sirven para pérdidas materiales; el duelo y la depresión necesitan otro acompañamiento."},
  {"t": "Ishaq ibn Imran escribió un tratado sobre la melancolía.", "r": "b", "e": "Traducido al latín por Constantino el Africano."},
  {"t": "La melancolía antigua es lo mismo que la depresión actual.", "r": "a", "e": "Era una categoría más amplia, explicada por la teoría de los humores."},
  {"t": "Ibn Qayyim aconsejaba no seguir ni discutir los pensamientos intrusivos.", "r": "b", "e": "El waswas."}
  ]);
  LAB.quiz("caracter-mitos", [
  {"t": "Para Miskawayh, el carácter no puede cambiarse.", "r": "a", "e": "Sostuvo que se forma con el hábito y la educación."},
  {"t": "Miskawayh pensaba la virtud como un punto medio entre dos excesos.", "r": "b", "e": "Siguiendo a Aristóteles."},
  {"t": "Ibn Hazm advirtió que vemos mejor los defectos ajenos que los propios.", "r": "b", "e": "En Los caracteres y la conducta."},
  {"t": "Ibn Qayyim llamó enfermedades del corazón a la envidia y el rencor.", "r": "b", "e": "Junto con el orgullo y la duda."},
  {"t": "Sentir envidia es siempre un defecto grave.", "r": "a", "e": "Es una emoción humana; importa qué hacemos con ella."}
  ]);
  LAB.quiz("collar-mitos", [
  {"t": "El collar de la paloma es un tratado sobre el amor.", "r": "b", "e": "Escrito por Ibn Hazm hacia 1022."},
  {"t": "Ibn Hazm escribió en Bagdad.", "r": "a", "e": "Escribió en al-Ándalus; nació en Córdoba."},
  {"t": "Ibn Hazm describió señales del amor como la mirada y la búsqueda de cercanía.", "r": "b", "e": "Con mucho detalle."},
  {"t": "Para Ibn Hazm, el amor solo empieza por una mirada.", "r": "a", "e": "También por el trato, por una descripción o incluso en sueños."},
  {"t": "El libro habla también de la separación y el olvido.", "r": "b", "e": "Les dedica varios capítulos."}
  ]);
  LAB.quiz("solitario-grupo-mitos", [
  {"t": "El filósofo autodidacto cuenta la historia de un niño que crece solo en una isla.", "r": "b", "e": "Escrito por Ibn Tufayl."},
  {"t": "La novela de Ibn Tufayl muestra que crecer sin otros no causa daño.", "r": "a", "e": "Es una ficción filosófica; los niños reales aislados sufren graves daños."},
  {"t": "Ibn al-Haytham mostró que la percepción incluye juicios.", "r": "b", "e": "En su Libro de la óptica."},
  {"t": "Para Ibn Khaldun, la cohesión de grupo crece con el lujo.", "r": "a", "e": "El lujo y la comodidad la debilitan."},
  {"t": "Al-Farabi pensó que la imaginación trabaja libre en los sueños.", "r": "b", "e": "Traduce en imágenes lo que sentimos."}
  ]);
  LAB.quiz("yo-entre-otros-mitos", [
  {"t": "Markus y Kitayama distinguieron el yo independiente del interdependiente.", "r": "b", "e": "En «Cultura y el yo» (1991)."},
  {"t": "Todos los japoneses tienen un yo interdependiente.", "r": "a", "e": "Son tendencias promedio con mucha variación."},
  {"t": "Para Watsuji, la palabra ningen une persona y «entre».", "r": "b", "e": "El ser humano existe entre otros."},
  {"t": "El kapwa es simplemente «el otro», alguien ajeno.", "r": "a", "e": "Es el yo compartido con el otro."},
  {"t": "El pakikiramdam es la sensibilidad para sentir lo que el otro siente.", "r": "b", "e": "Concepto de la psicología filipina."}
  ]);
  LAB.quiz("amae-ajase-mitos", [
  {"t": "Para Doi, el amae solo existe en Japón.", "r": "a", "e": "Es universal; lo propio de Japón es tener una palabra y un lugar para él."},
  {"t": "Omote es la cara pública y ura lo que queda detrás.", "r": "b", "e": "Doi, La anatomía del yo (1985)."},
  {"t": "El complejo de Ajase está centrado en la madre y el perdón.", "r": "b", "e": "A diferencia del Edipo, centrado en el padre y el castigo."},
  {"t": "Kosawa presentó su trabajo sobre el Ajase a Freud.", "r": "b", "e": "En Viena, en 1932."},
  {"t": "Ante festum y post festum son diagnósticos de la vida cotidiana.", "r": "a", "e": "Kimura los pensó para cuadros clínicos; en la vida cotidiana son solo una analogía."}
  ]);
  LAB.quiz("cara-favor-mitos", [
  {"t": "Hwang describió la cara y el favor en las relaciones chinas.", "r": "b", "e": "«Cara y favor: el juego de poder chino» (1987)."},
  {"t": "El renqing es el favor y la reciprocidad.", "r": "b", "e": "Organiza los vínculos mixtos."},
  {"t": "La lógica de la cara existe solo en China.", "r": "a", "e": "Existe, con otras formas, en muchas culturas."},
  {"t": "Yang Kuo-Shu impulsó la indigenización de la psicología en Taiwán.", "r": "b", "e": "Desde fines de los años setenta."},
  {"t": "Para Yang, tradición y modernidad son incompatibles.", "r": "a", "e": "Conviven en las personas de maneras complejas."}
  ]);
  LAB.quiz("mente-descolonizada-mitos", [
  {"t": "Para Nandy, el colonialismo puede seguir dentro de la mente.", "r": "b", "e": "Es el enemigo íntimo."},
  {"t": "Nandy pensó que el colonialismo solo afecta al colonizado.", "r": "a", "e": "Transforma también al colonizador."},
  {"t": "Sinha distinguió la indigenización desde afuera y desde adentro.", "r": "b", "e": "En La psicología en un país del Tercer Mundo (1986)."},
  {"t": "Enriquez fundó la Sikolohiyang Pilipino.", "r": "b", "e": "Desde 1975."},
  {"t": "Las psicologías indígenas rechazan toda ciencia occidental.", "r": "a", "e": "Buscan que la psicología responda a la propia cultura."}
  ]);
  LAB.quiz("actividad-mitos", [
  {"t": "Para Leóntiev, la actividad responde a un motivo.", "r": "b", "e": "Las acciones responden a metas y las operaciones a condiciones."},
  {"t": "El significado y el sentido personal son lo mismo.", "r": "a", "e": "El significado es compartido; el sentido depende de los motivos de cada uno."},
  {"t": "Elkonin propuso una actividad rectora para cada etapa del desarrollo.", "r": "b", "e": "Por ejemplo, el juego de roles en la edad preescolar."},
  {"t": "Bozhóvich estudió la posición interna del niño.", "r": "b", "e": "Cómo vive el lugar que ocupa entre los demás."},
  {"t": "Para Ilienkov, la mente está solo en el cerebro.", "r": "a", "e": "Se forma en la actividad social con objetos y personas."}
  ]);
  LAB.quiz("zona-desarrollo-mitos", [
  {"t": "La zona de desarrollo próximo es lo que alguien puede hacer con ayuda pero todavía no solo.", "r": "b", "e": "Concepto de Vygotsky."},
  {"t": "Para Elkonin, el juego de roles es una pérdida de tiempo escolar.", "r": "a", "e": "Es la actividad que más impulsa el desarrollo en preescolar."},
  {"t": "Davydov propuso enseñar de lo abstracto a lo concreto.", "r": "b", "e": "Partir de la relación esencial que origina un concepto."},
  {"t": "Zaporózhets defendió acelerar el desarrollo infantil.", "r": "a", "e": "Defendió amplificarlo, enriqueciendo cada etapa."},
  {"t": "El sistema Elkonin-Davydov busca formar pensamiento teórico desde la primaria.", "r": "b", "e": "La enseñanza desarrolladora."}
  ]);
  LAB.quiz("movimiento-mitos", [
  {"t": "Para Bernstein, practicar es repetir exactamente el mismo movimiento.", "r": "a", "e": "Es repetición sin repetición: resolver el problema cada vez."},
  {"t": "Bernstein fue criticado en 1950 por apartarse de la ortodoxia pavloviana.", "r": "b", "e": "Perdió sus cargos."},
  {"t": "Anojin describió el aceptor del resultado de la acción.", "r": "b", "e": "Un modelo anticipado de lo que debería ocurrir."},
  {"t": "La aferentación inversa es una forma de retroalimentación.", "r": "b", "e": "La información que vuelve sobre el resultado."},
  {"t": "Los errores motores no sirven para aprender.", "r": "a", "e": "El error entre lo esperado y lo obtenido permite corregir."}
  ]);
  LAB.quiz("vivencia-mitos", [
  {"t": "Vygotsky usó la palabra perezhivanie para hablar de la vivencia.", "r": "b", "e": "Explica por qué un mismo hecho afecta distinto a cada persona."},
  {"t": "Para Vasiliuk, la vivencia es una emoción pasajera.", "r": "a", "e": "Es un trabajo interno para reconstruir el sentido."},
  {"t": "Vasiliuk distinguió estrés, frustración, conflicto y crisis.", "r": "b", "e": "Cuatro situaciones críticas."},
  {"t": "Spielrein propuso que la destrucción puede ser parte del devenir.", "r": "b", "e": "En un artículo de 1912."},
  {"t": "Spielrein fue solo una paciente de Jung.", "r": "a", "e": "Fue psicoanalista, autora y pionera del psicoanálisis infantil en Rusia."}
  ]);
  LAB.quiz("finitud-mitos", [
  {"t": "Para Becker, gran parte de la cultura es una defensa contra el miedo a morir.", "r": "b", "e": "La negación de la muerte (1973)."},
  {"t": "Becker ganó el Premio Pulitzer en 1974.", "r": "b", "e": "Por La negación de la muerte."},
  {"t": "Todos los efectos de la teoría del manejo del terror están confirmados.", "r": "a", "e": "Un gran estudio de 2022 no replicó el efecto básico."},
  {"t": "Yalom propuso que mirar la muerte puede despertarnos a una vida más plena.", "r": "b", "e": "Mirar al sol (2008)."},
  {"t": "Pensar en la propia finitud siempre hace daño.", "r": "a", "e": "Con cuidado, puede ayudar a elegir con más conciencia."}
  ]);
  LAB.quiz("actitudes-muerte-mitos", [
  {"t": "Feifel publicó The Meaning of Death en 1959.", "r": "b", "e": "Uno de los textos fundadores de la tanatología."},
  {"t": "Todas las personas tienen la misma actitud ante la muerte.", "r": "a", "e": "Hay varias actitudes, y suelen mezclarse."},
  {"t": "Para Ariès, la modernidad oculta la muerte.", "r": "b", "e": "Es la muerte prohibida."},
  {"t": "En la Edad Media, según Ariès, la muerte era pública y familiar.", "r": "b", "e": "La muerte domesticada."},
  {"t": "Hablar de la muerte con quien está enfermo siempre lo daña.", "r": "a", "e": "Muchas personas se sienten aliviadas al poder hablar."}
  ]);
  LAB.quiz("proceso-dual-mitos", [
  {"t": "Para Stroebe y Schut, distraerse del dolor es negar la pérdida.", "r": "a", "e": "Tomarse descansos es parte del duelo sano."},
  {"t": "El modelo de proceso dual habla de oscilar entre pérdida y restauración.", "r": "b", "e": "Propuesto en 1999."},
  {"t": "Parkes pensó el duelo como una transición psicosocial.", "r": "b", "e": "Hay que reconstruir el mundo asumido."},
  {"t": "El estilo de duelo instrumental indica que la persona no siente.", "r": "a", "e": "Siente, pero lo procesa actuando y pensando."},
  {"t": "El trastorno por duelo prolongado está en la CIE-11 y el DSM-5-TR.", "r": "b", "e": "Con criterios de tiempo y afectación de la vida diaria."}
  ]);
  LAB.quiz("legado-dignidad-mitos", [
  {"t": "Cicely Saunders fundó el primer hospicio moderno en 1967.", "r": "b", "e": "El St Christopher's Hospice, en Londres."},
  {"t": "El dolor total es solo el dolor físico intenso.", "r": "a", "e": "Incluye lo físico, psicológico, social y espiritual."},
  {"t": "La terapia de la dignidad produce un documento de legado.", "r": "b", "e": "Una entrevista que se transcribe y se entrega."},
  {"t": "Las etapas de Kübler-Ross se viven siempre en orden.", "r": "a", "e": "Pueden aparecer en cualquier orden, o no aparecer."},
  {"t": "Para Neimeyer, el duelo implica reconstruir el significado.", "r": "b", "e": "La pérdida rompe la narrativa de vida."}
  ]);
  LAB.quiz("campo-analitico-mitos", [
  {"t": "Para Racker, lo que siente el analista puede ser información sobre el paciente.", "r": "b", "e": "Es la contratransferencia como instrumento."},
  {"t": "En la identificación complementaria, el analista siente lo mismo que el paciente.", "r": "a", "e": "Eso es la concordante; la complementaria es con sus figuras internas."},
  {"t": "Los Baranger pensaron la sesión como un campo creado por los dos.", "r": "b", "e": "El campo bipersonal (1961-1962)."},
  {"t": "Un baluarte es un secreto que oculta solo el paciente.", "r": "a", "e": "Es una zona que ambos evitan sin saberlo."},
  {"t": "Liberman describió estilos comunicativos como el narrativo y el lírico.", "r": "b", "e": "Seis estilos en total."}
  ]);
  LAB.quiz("culpa-migracion-mitos", [
  {"t": "Grinberg distinguió la culpa persecutoria de la depresiva.", "r": "b", "e": "En Culpa y depresión (1963)."},
  {"t": "La culpa persecutoria lleva a reparar el daño.", "r": "a", "e": "La que mueve a reparar es la depresiva."},
  {"t": "La contraidentificación proyectiva es actuar lo que el otro proyecta en uno.", "r": "b", "e": "Grinberg la describió en 1956."},
  {"t": "Para los Grinberg, migrar implica un único duelo.", "r": "a", "e": "Implica muchos duelos a la vez."},
  {"t": "León Grinberg se exilió en Barcelona en 1976.", "r": "b", "e": "Durante la dictadura argentina."}
  ]);
  LAB.quiz("lo-vincular-mitos", [
  {"t": "Puget y Berenstein estudiaron la pareja como un vínculo con estructura propia.", "r": "b", "e": "Psicoanálisis de la pareja matrimonial (1988)."},
  {"t": "Lo ajeno del otro es lo que podemos controlar de él.", "r": "a", "e": "Es lo que no podemos representar ni controlar."},
  {"t": "García Badaracco reunió a muchas familias en grandes grupos.", "r": "b", "e": "El psicoanálisis multifamiliar."},
  {"t": "La virtualidad sana es exclusiva de las personas sin problemas graves.", "r": "a", "e": "Todas las personas la tienen, según García Badaracco."},
  {"t": "Knobel describió el síndrome de la adolescencia normal.", "r": "b", "e": "Con Arminda Aberastury, en 1970."}
  ]);
  LAB.quiz("jugar-subjetividad-mitos", [
  {"t": "Para Rodulfo, jugar es un pasatiempo sin importancia psíquica.", "r": "a", "e": "Es el trabajo de constitución subjetiva."},
  {"t": "Janin critica el diagnóstico apresurado en niños.", "r": "b", "e": "Propone escuchar al niño en su contexto."},
  {"t": "El TDAH no existe.", "r": "a", "e": "Es una condición del neurodesarrollo reconocida; el debate es sobre el sobrediagnóstico."},
  {"t": "Para Hornstein, la autoestima depende también de los vínculos y de la época.", "r": "b", "e": "No es un rasgo fijo."},
  {"t": "Maldavsky creó un método de análisis del discurso.", "r": "b", "e": "El algoritmo David Liberman."}
  ]);
  LAB.quiz("reconocimiento-mutuo-mitos", [
  {"t": "Para Benjamin, necesitamos ser reconocidos por alguien a quien también reconocemos.", "r": "b", "e": "Es el reconocimiento mutuo."},
  {"t": "En la lógica del hacedor y el padecido hay lugar para los dos.", "r": "a", "e": "Solo hay lugar para uno: uno hace y el otro padece."},
  {"t": "Rendirse y someterse son lo mismo para Ghent.", "r": "a", "e": "Rendirse abre y libera; someterse empobrece."},
  {"t": "Aron pensó la relación terapéutica como mutua pero asimétrica.", "r": "b", "e": "Ambos se influyen, pero los roles son distintos."},
  {"t": "El tercero, para Benjamin, es un espacio compartido más allá de los dos.", "r": "b", "e": "Permite salir del uno-u-otro."}
  ]);
  LAB.quiz("estados-del-self-mitos", [
  {"t": "Para Bromberg, la salud es tener un self único y sin fisuras.", "r": "a", "e": "Es poder estar en los espacios entre estados distintos."},
  {"t": "La disociación puede ser una defensa ante el trauma.", "r": "b", "e": "Protege, pero desconecta partes del self."},
  {"t": "La experiencia no formulada es lo mismo que lo reprimido.", "r": "a", "e": "Lo no formulado nunca llegó a pensarse."},
  {"t": "Donnel Stern sostiene que pensamos con otros.", "r": "b", "e": "Partners in Thought (2010)."},
  {"t": "Tener distintos estados del self es siempre un trastorno.", "r": "a", "e": "La multiplicidad es normal; los trastornos disociativos son otra cosa."}
  ]);
  LAB.quiz("rupturas-reparaciones-mitos", [
  {"t": "Safran y Muran distinguieron rupturas de retirada y de confrontación.", "r": "b", "e": "Dos formas de deterioro en la alianza."},
  {"t": "Reparar rupturas en terapia se asocia con mejores resultados.", "r": "b", "e": "Lo muestran estudios y metaanálisis."},
  {"t": "Metacomunicar es acusar al otro de lo que hizo.", "r": "a", "e": "Es describir lo que pasa entre los dos y preguntar."},
  {"t": "Para Wachtel, nuestras conductas pueden provocar lo que tememos.", "r": "b", "e": "Es la psicodinámica cíclica."},
  {"t": "Levenson proponía interpretar antes de conocer los detalles.", "r": "a", "e": "Proponía la indagación detallada."}
  ]);
  LAB.quiz("momentos-encuentro-mitos", [
  {"t": "Stern llamó sintonía afectiva a copiar exactamente la conducta del otro.", "r": "a", "e": "Es responder al estado interno con otra forma."},
  {"t": "Para el Grupo de Boston, la terapia cambia solo por la interpretación.", "r": "a", "e": "También por momentos de encuentro y conocimiento implícito."},
  {"t": "Ogden propuso el tercero analítico.", "r": "b", "e": "Una subjetividad creada entre paciente y analista."},
  {"t": "Para Hoffman, ritual y espontaneidad son ambos necesarios.", "r": "b", "e": "La tensión entre los dos es terapéutica."},
  {"t": "Mitchell pensó que la seguridad total en la pareja aviva la pasión.", "r": "a", "e": "Sostuvo que puede apagar el deseo."}
  ]);
  LAB.quiz("necesidades-self-mitos", [
  {"t": "Para Kohut, al crecer dejamos de necesitar a otros.", "r": "a", "e": "Necesitamos selfobjetos toda la vida; cambia la forma."},
  {"t": "El espejamiento es que alguien refleje con alegría lo que somos.", "r": "b", "e": "Es una de las tres necesidades básicas del self."},
  {"t": "Ernest Wolf sumó el selfobjeto adversario.", "r": "b", "e": "Alguien con quien oponernos sin perder el vínculo."},
  {"t": "La ira narcisista es una reacción ante una herida al self.", "r": "b", "e": "Kohut la describió como respuesta a una ofensa que toca algo frágil."},
  {"t": "La gemelaridad es tener a alguien a quien admirar.", "r": "a", "e": "Eso es la idealización; la gemelaridad es sentirse parecido."}
  ]);
  LAB.quiz("empatia-respuesta-optima-mitos", [
  {"t": "Kohut definió la empatía como introspección vicaria.", "r": "b", "e": "Conocer la experiencia de otro desde adentro."},
  {"t": "Empatizar con alguien es aprobar lo que hizo.", "r": "a", "e": "Es comprender, no justificar."},
  {"t": "Bacal propuso la respuesta óptima en lugar de la frustración óptima.", "r": "b", "e": "Lo que ayuda es la respuesta que esa persona necesita."},
  {"t": "Para Tolpin, en cada problema hay solo repetición del pasado.", "r": "a", "e": "También hay un borde que avanza: intentos de crecer."},
  {"t": "Las fallas empáticas pueden repararse.", "r": "b", "e": "Reconocerlas y repararlas fortalece el vínculo."}
  ]);
  LAB.quiz("intersubjetividad-mitos", [
  {"t": "Para Stolorow y Atwood, la experiencia se forma entre dos subjetividades.", "r": "b", "e": "Es la base de la teoría intersubjetiva."},
  {"t": "Los principios organizadores son reglas conscientes que elegimos.", "r": "a", "e": "Son convicciones inconscientes formadas en la historia."},
  {"t": "La acomodación patológica es adaptarse a otros a costa de uno mismo.", "r": "b", "e": "Bernard Brandchaft la describió."},
  {"t": "Donna Orange propone escuchar siempre con sospecha.", "r": "a", "e": "Propone una hermenéutica de la confianza."},
  {"t": "Faces in a Cloud leyó las teorías de grandes psicólogos a la luz de sus vidas.", "r": "b", "e": "Freud, Jung, Reich y Rank."}
  ]);
  LAB.quiz("motivacion-vinculo-mitos", [
  {"t": "Lichtenberg propuso un único motor: la pulsión sexual.", "r": "a", "e": "Propuso varios sistemas motivacionales."},
  {"t": "Beebe filmó interacciones madre-bebé y las analizó cuadro a cuadro.", "r": "b", "e": "Microanálisis de la interacción cara a cara."},
  {"t": "La ruptura y reparación debilita los vínculos.", "r": "a", "e": "Bien reparada, fortalece la confianza."},
  {"t": "En la escisión vertical la persona sabe lo que hace, pero lo vive como ajeno.", "r": "b", "e": "Arnold Goldberg la estudió."},
  {"t": "Para Hugo Bleichmar, todas las depresiones tienen el mismo origen.", "r": "a", "e": "Distingue distintos caminos hacia la depresión."}
  ]);
  LAB.quiz("fantasia-inconsciente-mitos", [
  {"t": "Susan Isaacs definió la fantasía inconsciente como expresión mental de las pulsiones.", "r": "b", "e": "En su trabajo presentado en las Controversias."},
  {"t": "La fantasía inconsciente es lo mismo que un ensueño consciente.", "r": "a", "e": "Es una actividad inconsciente que acompaña toda la vida psíquica."},
  {"t": "En la ecuación simbólica, el símbolo se vive como si fuera la cosa.", "r": "b", "e": "Hanna Segal la distinguió del símbolo verdadero."},
  {"t": "Joan Riviere describió la feminidad como máscara.", "r": "b", "e": "En 1929."},
  {"t": "La reacción terapéutica negativa es mejorar rápido en terapia.", "r": "a", "e": "Es empeorar cuando el tratamiento avanza."}
  ]);
  LAB.quiz("transferencia-refugios-mitos", [
  {"t": "Para Heimann, lo que siente el analista es solo un estorbo.", "r": "a", "e": "Propuso usarlo como herramienta para comprender."},
  {"t": "Betty Joseph pensó la transferencia como una situación total.", "r": "b", "e": "Incluye todo lo que el paciente hace en la sesión."},
  {"t": "Los refugios psíquicos dan alivio pero pueden aislar.", "r": "b", "e": "Así los describió John Steiner."},
  {"t": "El narcisismo destructivo protege de verdad a la persona.", "r": "a", "e": "Se presenta como protector, pero ataca la ayuda que necesita."},
  {"t": "Rosenfeld trabajó con pacientes psicóticos.", "r": "b", "e": "Fue uno de los pioneros."}
  ]);
  LAB.quiz("piel-psiquica-mitos", [
  {"t": "Esther Bick creó la observación de bebés en la Tavistock.", "r": "b", "e": "En 1948."},
  {"t": "En la observación de bebés, el observador interviene y aconseja.", "r": "a", "e": "Observa sin intervenir."},
  {"t": "La segunda piel sustituye una contención que faltó.", "r": "b", "e": "Por ejemplo, la hiperactividad o la tensión muscular."},
  {"t": "Meltzer llamó conflicto estético al impacto de la belleza y su misterio.", "r": "b", "e": "Lo ubicó en el origen de la vida psíquica."},
  {"t": "Hoy se sabe que el autismo lo causa la crianza.", "r": "a", "e": "Es una condición del neurodesarrollo."}
  ]);
  LAB.quiz("independientes-mitos", [
  {"t": "El grupo independiente siguió a Melanie Klein.", "r": "a", "e": "No se alineó ni con Klein ni con Anna Freud."},
  {"t": "Marion Milner publicó como Joanna Field.", "r": "b", "e": "Una vida propia (1934)."},
  {"t": "Para Khan, solo un gran golpe puede ser traumático.", "r": "a", "e": "Habló del trauma acumulativo: pequeñas fallas repetidas."},
  {"t": "Bollas llamó lo sabido no pensado a experiencias que nunca pudimos pensar.", "r": "b", "e": "Forman parte de nuestro modo de ser."},
  {"t": "Guntrip se analizó con Fairbairn y con Winnicott.", "r": "b", "e": "Y escribió sobre ambas experiencias."}
  ]);
  LAB.quiz("significante-mitos", [
  {"t": "Para Lacan, el inconsciente está estructurado como un lenguaje.", "r": "b", "e": "Es una de sus tesis centrales."},
  {"t": "En el estadio del espejo, el yo se forma a partir de una imagen.", "r": "b", "e": "Por eso el yo tiene algo de ilusión."},
  {"t": "Lo real, en Lacan, es lo mismo que la realidad cotidiana.", "r": "a", "e": "Lo real es lo que no se puede decir ni representar."},
  {"t": "Oscar Masotta introdujo a Lacan en la Argentina.", "r": "b", "e": "Con una conferencia en 1964 y un libro en 1970."},
  {"t": "Un significante vale solo por su significado de diccionario.", "r": "a", "e": "Vale por su lugar en una cadena y en una historia."}
  ]);
  LAB.quiz("deseo-goce-mitos", [
  {"t": "Para Lacan, el deseo puede satisfacerse del todo.", "r": "a", "e": "El deseo nace de una falta y nunca se colma."},
  {"t": "Detrás de toda demanda hay también un pedido de amor.", "r": "b", "e": "Es la distinción entre necesidad, demanda y deseo."},
  {"t": "El goce es lo mismo que el placer.", "r": "a", "e": "El goce va más allá del placer y puede doler."},
  {"t": "Para Lacan, la angustia es un afecto que no engaña.", "r": "b", "e": "Colette Soler retoma esta idea."},
  {"t": "El objeto a es lo que deseamos alcanzar.", "r": "a", "e": "Es la causa del deseo, no su meta."}
  ]);
  LAB.quiz("herencia-nombre-del-padre-mitos", [
  {"t": "El Nombre del Padre requiere un padre presente.", "r": "a", "e": "Es una función simbólica que puede venir de muchos lugares."},
  {"t": "Leclaire propuso matar al niño maravilloso, la imagen ideal depositada en un hijo.", "r": "b", "e": "En Matan a un niño (1975)."},
  {"t": "Para Recalcati, heredar es repetir lo recibido sin cambios.", "r": "a", "e": "Es reconquistarlo y hacerlo propio."},
  {"t": "Aulagnier llamó violencia primaria a una interpretación necesaria para el bebé.", "r": "b", "e": "Se vuelve dañina si nunca deja pensar distinto."},
  {"t": "Piera Aulagnier fundó el Cuarto Grupo tras separarse de Lacan.", "r": "b", "e": "En 1969."}
  ]);
  LAB.quiz("sujeto-lazo-social-mitos", [
  {"t": "Lacan propuso cuatro discursos para pensar el lazo social.", "r": "b", "e": "El del amo, la universidad, la histérica y el analista."},
  {"t": "Los cuatro discursos son tipos fijos de personas.", "r": "a", "e": "Todos pasamos por ellos según el vínculo."},
  {"t": "Para Verhaeghe, la identidad se forma sin influencia de la sociedad.", "r": "a", "e": "Se arma con lo que la sociedad nos devuelve."},
  {"t": "Žižek es psicoanalista clínico.", "r": "a", "e": "Es filósofo y usa a Lacan para pensar la cultura."},
  {"t": "Jorge Alemán habla de una soledad común.", "r": "b", "e": "La singularidad de cada uno es lo que compartimos."}
  ]);
  LAB.quiz("estados-conciencia-mitos", [
  {"t": "Charles Tart propuso estudiar científicamente los estados de conciencia.", "r": "b", "e": "Editó Estados alterados de conciencia (1969)."},
  {"t": "Para Tart, la vigilia cotidiana es un estado plenamente despierto.", "r": "a", "e": "La llamó trance de consenso: llena de automatismos aprendidos."},
  {"t": "Maslow habló de experiencias meseta, más serenas y sostenidas que las cumbre.", "r": "b", "e": "Las describió hacia el final de su vida."},
  {"t": "Sutich y Maslow fundaron el Journal of Transpersonal Psychology en 1969.", "r": "b", "e": "Sutich fue su primer editor."},
  {"t": "La parapsicología que estudió Tart tiene respaldo científico sólido.", "r": "a", "e": "No lo tiene."}
  ]);
  LAB.quiz("ego-despertar-mitos", [
  {"t": "Engler dijo que hay que ser alguien antes de ser nadie.", "r": "b", "e": "La práctica del no-yo supone un yo suficientemente integrado."},
  {"t": "Según Engler, la meditación reemplaza la psicoterapia.", "r": "a", "e": "Para él se complementan."},
  {"t": "Mark Epstein une el budismo con el psicoanálisis.", "r": "b", "e": "En Pensamientos sin pensador (1995)."},
  {"t": "Washburn imaginó el desarrollo como una escalera lineal.", "r": "a", "e": "Esa es la imagen de Wilber; Washburn propuso una espiral."},
  {"t": "Almaas propone tapar rápido los vacíos con logros.", "r": "a", "e": "Propone quedarse con el vacío para encontrar lo que faltaba."}
  ]);
  LAB.quiz("practica-corazon-mitos", [
  {"t": "RAIN significa reconocer, permitir, investigar y nutrir.", "r": "b", "e": "Tara Brach difundió esta práctica."},
  {"t": "Para Kornfield, una experiencia espiritual intensa resuelve los problemas personales.", "r": "a", "e": "Insistía en integrarla en la vida cotidiana."},
  {"t": "Walsh propuso siete prácticas comunes a las grandes tradiciones.", "r": "b", "e": "En Espiritualidad esencial (1999)."},
  {"t": "Ram Dass había sido profesor de psicología en Harvard.", "r": "b", "e": "Con el nombre de Richard Alpert."},
  {"t": "Aceptar una emoción con RAIN es resignarse a ella.", "r": "a", "e": "Para Brach, aceptar es la base para actuar con claridad."}
  ]);
  LAB.quiz("discernimiento-espiritual-mitos", [
  {"t": "Toda práctica espiritual hace bien.", "r": "a", "e": "Vaughan propuso criterios para distinguir lo que libera de lo que somete."},
  {"t": "El DSM-IV incluyó en 1994 la categoría problema religioso o espiritual.", "r": "b", "e": "Lukoff, Lu y Turner la impulsaron."},
  {"t": "Una experiencia mística siempre es una psicosis.", "r": "a", "e": "No necesariamente, pero una evaluación profesional es clave si hay pérdida de contacto con la realidad."},
  {"t": "Welwood nombró el bypass espiritual.", "r": "b", "e": "En 1984."},
  {"t": "Ferrer sostiene que todas las tradiciones llevan a la misma cumbre.", "r": "a", "e": "Criticó esa idea y propuso muchas cumbres posibles."}
  ]);
  LAB.quiz("coraza-segmentos-mitos", [
  {"t": "Reich describió la coraza muscular como anillos de tensión de los ojos a la pelvis.", "r": "b", "e": "Navarro la organizó en siete segmentos."},
  {"t": "Navarro proponía empezar el trabajo por el segmento pélvico.", "r": "a", "e": "Proponía empezar por los ojos e ir bajando."},
  {"t": "La relación entre cada segmento y una emoción está comprobada científicamente.", "r": "a", "e": "Es una hipótesis clínica de esta tradición."},
  {"t": "La energía orgónica de Reich no tiene respaldo científico.", "r": "b", "e": "Es la parte de su obra que la ciencia no confirmó."},
  {"t": "Elsworth Baker continuó la orgonomía médica en Estados Unidos.", "r": "b", "e": "Escribió El hombre en la trampa (1967)."}
  ]);
  LAB.quiz("energia-caracter-mitos", [
  {"t": "Pierrakos y Lowen fundaron juntos la bioenergética.", "r": "b", "e": "En 1956."},
  {"t": "Para Pierrakos, conviene saltear el yo inferior e ir directo al núcleo.", "r": "a", "e": "Proponía reconocer esa capa antes de llegar al núcleo."},
  {"t": "Boadella habló de centrarse, enraizarse y enfrentar.", "r": "b", "e": "Son las tres corrientes de la biosíntesis."},
  {"t": "Para Marcher, todos los músculos con problemas están tensos.", "r": "a", "e": "También describió músculos flojos o hiporreactivos."},
  {"t": "El psicoperistaltismo de Boyesen está confirmado por la investigación.", "r": "a", "e": "Es una hipótesis clínica."}
  ]);
  LAB.quiz("conciencia-sensorial-mitos", [
  {"t": "Elsa Gindler enseñaba a percibir actos simples como estar de pie o respirar.", "r": "b", "e": "Su escuela es una raíz de muchos métodos somáticos."},
  {"t": "Toda la psicología corporal viene de Wilhelm Reich.", "r": "a", "e": "Una parte importante viene de Gindler y la pedagogía del cuerpo."},
  {"t": "Charlotte Selver trabajó con Fritz Perls.", "r": "b", "e": "Su conciencia sensorial influyó en la terapia Gestalt."},
  {"t": "Middendorf proponía imponer un ritmo fijo a la respiración.", "r": "a", "e": "Proponía dejarla venir, dejarla ir y esperar que vuelva."},
  {"t": "Patricia Stokoe pensaba la expresión corporal para todas las personas.", "r": "b", "e": "No solo para bailarines."}
  ]);
  LAB.quiz("cuerpo-memoria-mitos", [
  {"t": "Rothschild propone desarrollar recursos para calmarse antes de acercarse al trauma.", "r": "b", "e": "Frenar antes de acelerar."},
  {"t": "Toda persona con trauma necesita revivir sus recuerdos para mejorar.", "r": "a", "e": "A veces alcanza con fortalecer recursos y entender lo que pasó."},
  {"t": "Pesso describió cinco necesidades: lugar, alimento, apoyo, protección y límites.", "r": "b", "e": "Son las necesidades básicas de su sistema."},
  {"t": "Imaginar una figura ideal borra lo que pasó.", "r": "a", "e": "No lo borra, pero puede darle al cuerpo una experiencia nueva."},
  {"t": "Totton piensa el cuerpo en relación con los otros y con el mundo.", "r": "b", "e": "Es la base de la terapia corporal relacional."}
  ]);
  LAB.quiz("percepcion-gestaltica-mitos", [
  {"t": "Wertheimer estudió el fenómeno phi en 1912, con Köhler y Koffka como sujetos.", "r": "b", "e": "Ese estudio se toma como el nacimiento de la psicología de la Gestalt."},
  {"t": "Para la Gestalt, percibimos sumando sensaciones sueltas.", "r": "a", "e": "Sostuvo lo contrario: percibimos totalidades organizadas."},
  {"t": "Köhler estudió el insight en chimpancés en Tenerife.", "r": "b", "e": "Entre 1913 y 1920."},
  {"t": "La psicología de la Gestalt y la terapia Gestalt son la misma escuela.", "r": "a", "e": "La primera estudió la percepción; la segunda es una psicoterapia que tomó algunas de sus ideas."},
  {"t": "Kurt Goldstein usó el término autorrealización antes que Maslow.", "r": "b", "e": "En El organismo (1934)."}
  ]);
  LAB.quiz("contacto-self-mitos", [
  {"t": "Para Goodman, el self es una estructura fija dentro de la persona.", "r": "a", "e": "Es un proceso de contacto en la frontera entre organismo y ambiente."},
  {"t": "Paul Goodman escribió la parte teórica de Terapia Gestalt (1951).", "r": "b", "e": "El libro lo firmaron Perls, Hefferline y Goodman."},
  {"t": "Los Polster describieron funciones de contacto como mirar, escuchar, tocar y hablar.", "r": "b", "e": "También moverse, oler y saborear."},
  {"t": "En el ciclo de Salama, la postergación es dejar para después lo que empieza a aparecer.", "r": "b", "e": "Es el bloqueo entre el reposo y la sensación."},
  {"t": "La Gestalt de la costa este fue la de Fritz Perls en Esalen.", "r": "a", "e": "La costa este fue la de Laura Perls, Goodman e Isadore From en Nueva York."}
  ]);
  LAB.quiz("gestalt-relacional-mitos", [
  {"t": "La Gestalt dialógica se inspira en la filosofía de Martin Buber.", "r": "b", "e": "Sobre todo en su distinción entre yo-tú y yo-ello."},
  {"t": "Para Yontef, el terapeuta debe frustrar y confrontar al paciente para que cambie.", "r": "a", "e": "Criticó ese estilo y propuso el diálogo, la presencia y el cuidado de la vergüenza."},
  {"t": "Inclusión significa sentir la experiencia del otro sin perder la propia.", "r": "b", "e": "Es una de las actitudes dialógicas."},
  {"t": "Parlett tomó la teoría de campo de Kurt Lewin.", "r": "b", "e": "La resumió en cinco principios en 1991."},
  {"t": "Para Robine, el self pertenece solo a la persona y no depende de la situación.", "r": "a", "e": "Propone que el self emerge de la situación y del contacto."},
  {"t": "Francesetti propone leer el sufrimiento como una ausencia en el contacto.", "r": "b", "e": "Algo que falta en el campo relacional."}
  ]);
  LAB.quiz("cuerpo-creatividad-mitos", [
  {"t": "Para Zinker, un experimento gestáltico se gradúa según el riesgo que la persona puede tomar.", "r": "b", "e": "Se diseña en pasos y se acuerda con la persona."},
  {"t": "La teoría paradójica del cambio dice que hay que esforzarse por ser distinto.", "r": "a", "e": "Dice que el cambio llega cuando uno se vuelve lo que es."},
  {"t": "Arnold Beisser quedó paralizado por la polio a los veinticinco años.", "r": "b", "e": "Aun así se formó como psiquiatra."},
  {"t": "El diálogo con los órganos de Schnake reemplaza el tratamiento médico.", "r": "a", "e": "Acompaña la experiencia de la enfermedad, no sustituye la medicina."},
  {"t": "El vacío fértil es el momento de no saber entre lo viejo y lo nuevo.", "r": "b", "e": "Si se atraviesa sin llenarlo enseguida, puede dar lugar a algo nuevo."}
  ]);
  LAB.quiz("formulacion-cognitiva-mitos", [
  {"t": "Judith Beck distingue pensamientos automáticos, creencias intermedias y creencias nucleares.", "r": "b", "e": "Son los tres niveles de su formulación cognitiva."},
  {"t": "Una creencia nuclear se cambia en una sola sesión si se la discute bien.", "r": "a", "e": "Suele cambiar de a poco, con datos y experiencias que se acumulan."},
  {"t": "La flecha descendente pregunta qué significaría un pensamiento si fuera cierto.", "r": "b", "e": "Así se baja del pensamiento a la creencia."},
  {"t": "Padesky propone que el terapeuta convenza al paciente de que su creencia es irracional.", "r": "a", "e": "Propone guiar el descubrimiento, no cambiar la mente del otro."},
  {"t": "El continuo reemplaza el todo o nada por una escala.", "r": "b", "e": "Ayuda a ver los grises entre los extremos."},
  {"t": "Un experimento conductual busca demostrar que la persona estaba equivocada.", "r": "a", "e": "Busca averiguar qué pasa en la realidad, sin un resultado decidido de antemano."},
  {"t": "Las reglas como «tengo que agradar a todos» suelen proteger de una creencia más dolorosa.", "r": "b", "e": "Son estrategias que protegen, pero tienen costos."}
  ]);
  LAB.quiz("inoculacion-estres-mitos", [
  {"t": "Wolpe creó la desensibilización sistemática.", "r": "b", "e": "La presentó en Psicoterapia por inhibición recíproca (1958)."},
  {"t": "El artículo de Eysenck de 1952 demostró que la psicoterapia no sirve.", "r": "a", "e": "Tenía errores y fue refutado; pero impulsó la investigación sobre la eficacia."},
  {"t": "La escala SUDS mide el malestar subjetivo de 0 a 100.", "r": "b", "e": "La creó Wolpe y se usa en cualquier exposición."},
  {"t": "El BASIC I.D. de Lazarus tiene siete modalidades.", "r": "b", "e": "Conducta, afecto, sensaciones, imágenes, cogniciones, relaciones y biología."},
  {"t": "Las autoinstrucciones de Meichenbaum son frases para convencerse de que todo está bien.", "r": "a", "e": "Son frases realistas que guían la tarea."},
  {"t": "La inoculación de estrés tiene tres fases: entender, adquirir habilidades y aplicarlas.", "r": "b", "e": "Así la organizó Meichenbaum."}
  ]);
  LAB.quiz("metacognicion-mitos", [
  {"t": "Para Wells, creer que preocuparse ayuda puede mantener la preocupación.", "r": "b", "e": "Es una creencia metacognitiva positiva."},
  {"t": "En la ansiedad social conviene concentrarse en cómo uno se ve para corregirlo.", "r": "a", "e": "Clark y Wells mostraron que la atención autofocalizada empeora la ansiedad."},
  {"t": "Los pensamientos intrusivos son raros y señal de un trastorno.", "r": "a", "e": "Casi todo el mundo los tiene; lo que importa es cómo se interpretan."},
  {"t": "Salkovskis vinculó el TOC con un sentido de responsabilidad inflado.", "r": "b", "e": "Lo propuso en 1985."},
  {"t": "Las conductas de seguridad impiden comprobar que lo temido no iba a pasar.", "r": "b", "e": "Por eso mantienen el miedo."},
  {"t": "El protocolo unificado de Barlow es un tratamiento distinto para cada trastorno.", "r": "a", "e": "Es transdiagnóstico: apunta a lo común de los trastornos emocionales."}
  ]);
  LAB.quiz("constructivista-mitos", [
  {"t": "Para el constructivismo, las personas construyen activamente sus significados.", "r": "b", "e": "Es la idea central de Mahoney y Guidano."},
  {"t": "Guidano llamaba moviola a una técnica para reconstruir escenas.", "r": "b", "e": "Como la máquina de edición de películas: panorámica, zoom y vuelta atrás."},
  {"t": "Las organizaciones de significado personal de Guidano son diagnósticos psiquiátricos.", "r": "a", "e": "Son estilos de construir el sentido de sí, no diagnósticos."},
  {"t": "Mahoney pensaba que el cambio siempre es lineal y progresivo.", "r": "a", "e": "Pensaba que suele pasar por desorden y reorganización."},
  {"t": "Fernández-Álvarez fundó la Fundación Aiglé en Buenos Aires.", "r": "b", "e": "En 1977."}
  ]);
  LAB.quiz("terapia-estrategica-mitos", [
  {"t": "Don Jackson describió la homeostasis familiar: la tendencia de la familia a mantener su equilibrio.", "r": "b", "e": "Lo propuso en 1957 y fundó el MRI en 1959."},
  {"t": "La terapia estratégica busca sobre todo que la familia entienda el origen del problema.", "r": "a", "e": "Busca cambiar las secuencias que lo mantienen, más que explicarlo."},
  {"t": "Haley llamó triángulo perverso a una coalición encubierta entre generaciones.", "r": "b", "e": "Por ejemplo, una madre y un hijo aliados contra el padre."},
  {"t": "Para Madanes, un síntoma nunca cumple ninguna función en la familia.", "r": "a", "e": "Observó que a veces un síntoma protege o une a otros miembros."},
  {"t": "La técnica de cómo empeorar invita a hacer lo que empeora el problema.", "r": "a", "e": "Invita a pensarlo, para ver lo que ya se hace y dejar de hacerlo."}
]);

LAB.quiz("escuela-milan-mitos", [
  {"t": "La escuela de Milán fue fundada por Mara Selvini Palazzoli y sus colegas.", "r": "b", "e": "Con Boscolo, Cecchin y Prata, desde 1967."},
  {"t": "Para el equipo de Milán, una hipótesis debe descubrir la verdad sobre la familia.", "r": "a", "e": "Buscaban hipótesis útiles para orientar las preguntas, no la verdad."},
  {"t": "La connotación positiva valora la conducta de todos, incluido el síntoma.", "r": "b", "e": "La presenta como un intento de mantener unido el sistema."},
  {"t": "Cecchin propuso reemplazar la neutralidad por la curiosidad.", "r": "b", "e": "Lo hizo en un artículo de 1987."},
  {"t": "En los casos de violencia también hay que connotar positivamente al agresor.", "r": "a", "e": "Ante la violencia, la prioridad es la protección y hay responsables."}
]);

LAB.quiz("generaciones-ciclo-vital-mitos", [
  {"t": "Boszormenyi-Nagy pensó la familia como un libro mayor de lo dado y recibido.", "r": "b", "e": "Cuando el balance es muy injusto, aparecen síntomas."},
  {"t": "Exonerar a los padres significa negar el daño que hicieron.", "r": "a", "e": "Es entender sus límites a la luz de su historia, sin negar el daño."},
  {"t": "La parentificación es cuando un hijo asume funciones de adulto en la familia.", "r": "b", "e": "Como cuidar a sus hermanos o consolar a un padre."},
  {"t": "McGoldrick distinguió estresores horizontales del presente y verticales heredados.", "r": "b", "e": "Cuando se cruzan en una transición, aumenta el riesgo de síntomas."},
  {"t": "Las etapas del ciclo vital valen igual para todos los tipos de familia.", "r": "a", "e": "Se pensaron para un modelo de familia y hoy se adaptan a familias diversas."},
  {"t": "Carl Whitaker usaba el juego y el absurdo en la terapia.", "r": "b", "e": "Para aflojar la rigidez y llegar a la experiencia emocional."}
]);

LAB.quiz("conversacion-colaborativa-mitos", [
  {"t": "En la terapia colaborativa, el cliente es considerado experto en su propia vida.", "r": "b", "e": "Es la idea de Anderson y Goolishian."},
  {"t": "La posición de no saber significa que el terapeuta no tiene opinión.", "r": "a", "e": "Es dejar en suspenso lo que cree saber para escuchar algo nuevo."},
  {"t": "En el equipo reflexivo los terapeutas conversan delante de la familia.", "r": "b", "e": "Tom Andersen lo creó en 1985 en Noruega."},
  {"t": "Para Linares, alcanza con que los padres sientan amor para que un hijo crezca nutrido.", "r": "a", "e": "El amor tiene que llegar como reconocimiento, valoración, cariño, protección y normas."},
  {"t": "El diálogo abierto busca que todas las voces de la red se escuchen.", "r": "b", "e": "Y tolerar la incertidumbre sin apurarse a decidir."}
]);

LAB.quiz("triangulos-conflicto-mitos", [
  {"t": "Una defensa es siempre algo malo que hay que eliminar.", "r": "a", "e": "Las defensas protegieron alguna vez; el trabajo es reconocerlas y que se vuelvan menos necesarias."},
  {"t": "El triángulo del conflicto de Malan une sentimiento, ansiedad y defensa.", "r": "b", "e": "Un sentimiento temido despierta ansiedad, que se maneja con una defensa."},
  {"t": "Según Malan, un mismo patrón puede repetirse con los otros de hoy, las figuras del pasado y el terapeuta.", "r": "b", "e": "Es el triángulo de las personas."},
  {"t": "La ISTDP de Davanloo es una terapia que evita las emociones intensas.", "r": "a", "e": "Busca justamente llegar rápido a los sentimientos evitados."},
  {"t": "McCullough propuso acercarse a los sentimientos temidos de forma gradual, como en una exposición.", "r": "b", "e": "Por eso habló de fobia al afecto."}
]);

LAB.quiz("tiempo-limitado-mitos", [
  {"t": "La psicoterapia de James Mann dura doce sesiones fijas.", "r": "b", "e": "El número y la fecha de finalización se conocen desde el comienzo."},
  {"t": "Para Mann, el final de la terapia es un trámite sin importancia.", "r": "a", "e": "El final despierta las separaciones de la vida y es parte central del trabajo."},
  {"t": "La experiencia emocional correctiva fue propuesta por Franz Alexander y Thomas French.", "r": "b", "e": "La presentaron en Psychoanalytic Therapy (1946)."},
  {"t": "La propuesta de Alexander fue aceptada sin discusión por los psicoanalistas.", "r": "a", "e": "Despertó una fuerte polémica: muchos la vieron como manipulación de la transferencia."},
  {"t": "Sifneos distinguía la motivación para aliviar el síntoma de la motivación para cambiar.", "r": "b", "e": "Solo la segunda predecía buenos resultados en su terapia."},
  {"t": "Peter Sifneos acuñó, con John Nemiah, el término alexitimia.", "r": "b", "e": "Describe la dificultad para reconocer y nombrar las propias emociones."}
]);

LAB.quiz("patrones-relacionales-mitos", [
  {"t": "El CCRT de Luborsky identifica un deseo, la respuesta del otro y la respuesta propia.", "r": "b", "e": "Es el tema relacional conflictivo central."},
  {"t": "El veredicto del pájaro dodo dice que una sola terapia es claramente superior a todas.", "r": "a", "e": "Dice lo contrario: las distintas terapias tienen resultados parecidos."},
  {"t": "Para Strupp y Binder, el terapeuta nunca queda atrapado en el patrón del paciente.", "r": "a", "e": "Lo esperable es quedar atrapado; lo importante es darse cuenta y salir."},
  {"t": "Los roles recíprocos de Ryle pueden repetirse también con uno mismo.", "r": "b", "e": "Alguien criticado de chico puede volverse muy crítico consigo mismo."},
  {"t": "En la terapia cognitivo-analítica el terapeuta escribe una carta de reformulación.", "r": "b", "e": "Cuenta la historia del paciente y sus patrones con respeto."},
  {"t": "Un dilema, para Ryle, es creer que solo hay dos opciones y que las dos son malas.", "r": "b", "e": "El trabajo es encontrar una tercera posibilidad."}
]);

LAB.quiz("crisis-foco-interpersonal-mitos", [
  {"t": "La psicoterapia de emergencia de Bellak dura unas cinco o seis sesiones.", "r": "b", "e": "Se centra en el hecho que precipitó la crisis y en los recursos de la persona."},
  {"t": "Las fases de Horowitz se dan siempre en el mismo orden y sin retrocesos.", "r": "a", "e": "Hay idas y vueltas; la mente alterna entre evitar y revivir."},
  {"t": "La terapia interpersonal trabaja con cuatro áreas: duelo, disputas, transiciones y aislamiento.", "r": "b", "e": "Elige una como foco durante doce a dieciséis semanas."},
  {"t": "La terapia interpersonal es un tipo de psicoanálisis.", "r": "a", "e": "Comparte el foco y el tiempo limitado, pero no trabaja con la transferencia ni el inconsciente."},
  {"t": "En una crisis grave, la seguridad de la persona es lo primero.", "r": "b", "e": "Ningún ejercicio reemplaza la atención inmediata."}
]);

LAB.quiz("analisis-existencial-mitos", [
  {"t": "El análisis existencial de Längle se centra solo en el sentido de la vida.", "r": "a", "e": "El sentido es la cuarta motivación; antes vienen poder ser, gustar de la vida y ser uno mismo."},
  {"t": "Längle trabajó junto a Frankl y después desarrolló un enfoque propio.", "r": "b", "e": "Fundó la GLE en 1983 y a comienzos de los noventa se separó de Frankl."},
  {"t": "Aceptar algo, para Längle, es aprobarlo.", "r": "a", "e": "Aceptar es dejar que algo esté, sin pelearse todo el tiempo con eso; no implica aprobarlo."},
  {"t": "Según Längle, cuando falla la segunda motivación suele aparecer la depresión.", "r": "b", "e": "La pérdida de la relación con el valor de la vida se asocia al desgano y la depresión."},
  {"t": "La modulación de actitudes de Lukas es pensar en positivo.", "r": "a", "e": "Es elegir una actitud sostenible frente a lo que no se puede cambiar, sin negar el dolor."},
  {"t": "Elisabeth Lukas fue alumna de Viktor Frankl.", "r": "b", "e": "Estudió en Viena con Frankl y difundió la logoterapia en decenas de libros."},
  {"t": "El análisis existencial busca que actuemos con consentimiento interior.", "r": "b", "e": "Hacer lo que uno puede sostener desde adentro es la meta del análisis existencial personal."}
]);

LAB.quiz("fenomenologia-existencial-mitos", [
  {"t": "La fenomenología propone explicar la experiencia antes de describirla.", "r": "a", "e": "Es al revés: primero describir con cuidado, después, si hace falta, explicar."},
  {"t": "Medard Boss organizó seminarios en los que Heidegger enseñó a médicos.", "r": "b", "e": "Los seminarios de Zollikon se hicieron entre 1959 y 1969."},
  {"t": "Para Boss, cada elemento de un sueño es un símbolo que hay que traducir.", "r": "a", "e": "Boss describía el mundo del sueño y la forma de estar en él, sin traducir símbolos."},
  {"t": "Emmy van Deurzen propone cuatro dimensiones: física, social, personal y espiritual.", "r": "b", "e": "Amplió los tres mundos de Binswanger con una dimensión espiritual."},
  {"t": "La terapia existencial británica tiene muchos ensayos clínicos controlados.", "r": "a", "e": "Privilegia la reflexión filosófica y tiene poca investigación de ese tipo."}
]);

LAB.quiz("presencia-encuentro-mitos", [
  {"t": "Para Bugental, hablar sobre un problema es lo mismo que estar presente en él.", "r": "a", "e": "Bugental distinguía hablar sobre algo de estar en algo, y buscaba lo segundo."},
  {"t": "James Bugental fue el primer presidente de la Asociación de Psicología Humanista.", "r": "b", "e": "Lo fue en 1962."},
  {"t": "Jourard recomendaba contar todo a todo el mundo.", "r": "a", "e": "Hablaba de una autorrevelación adecuada: a la persona correcta, en el momento correcto."},
  {"t": "La autorrevelación tiende a ser recíproca.", "r": "b", "e": "Jourard mostró que cuando alguien se abre, el otro tiende a abrirse."},
  {"t": "Moustakas consideraba toda soledad como algo dañino.", "r": "a", "e": "Distinguió la soledad existencial, valiosa, de la ansiedad de la soledad."},
  {"t": "Schneider propone que la salud está en moverse entre constricción y expansión.", "r": "b", "e": "El problema es quedarse fijado en uno de los dos polos."}
]);

LAB.quiz("curso-vida-madurez-mitos", [
  {"t": "Charlotte Bühler estudió la vida humana como un recorrido orientado a metas.", "r": "b", "e": "Lo hizo a partir de cientos de biografías, en Viena."},
  {"t": "Para Allport, un motivo siempre conserva la razón que le dio origen.", "r": "a", "e": "La autonomía funcional dice lo contrario: un motivo puede independizarse de su origen."},
  {"t": "Karl Jaspers fue psiquiatra antes que filósofo.", "r": "b", "e": "Escribió la Psicopatología general en 1913, trabajando en Heidelberg."},
  {"t": "Las situaciones límite se resuelven con la técnica adecuada.", "r": "a", "e": "Según Jaspers, frente a ellas fracasan las soluciones técnicas y hay que tomar posición."},
  {"t": "En las artes expresivas de Natalie Rogers, el terapeuta interpreta el dibujo.", "r": "a", "e": "El sentido lo encuentra la persona; el terapeuta no interpreta las obras."}
]);

LAB.quiz("bienestar-psicologico-mitos", [
    { t: "Sentirse bien y estar bien psicológicamente son exactamente lo mismo.", r: "a", e: "Mito. Carol Ryff distinguió el bienestar hedónico (sentirse bien) del eudaimónico (desarrollarse)." },
    { t: "Una persona puede no tener ningún trastorno y, aun así, no estar bien.", r: "b", e: "Verdad. Corey Keyes llamó languidecer a ese estado." },
    { t: "Según Diener, el bienestar subjetivo tiene tres componentes.", r: "b", e: "Verdad. Satisfacción con la vida, emociones agradables frecuentes y emociones desagradables poco frecuentes." },
    { t: "En el modelo de Ryff, cuanto más alta cada dimensión, siempre mejor.", r: "a", e: "Mito. Giovanni Fava subraya que el bienestar también puede ser excesivo; la meta es el equilibrio." },
    { t: "La terapia del bienestar de Fava se estudió para prevenir recaídas en la depresión.", r: "b", e: "Verdad. Se usa después de tratar los síntomas, en combinación con la terapia cognitivo-conductual." }
  ]);

  LAB.quiz("autodeterminacion-mitos", [
    { t: "Pagar por una actividad que a alguien le gusta siempre aumenta su motivación.", r: "a", e: "Mito. En los experimentos de Deci, el pago redujo el interés por la actividad cuando el premio se retiraba." },
    { t: "Las tres necesidades básicas son autonomía, competencia y vinculación.", r: "b", e: "Verdad. Son el centro de la teoría de la autodeterminación." },
    { t: "Autonomía significa no depender de nadie.", r: "a", e: "Mito. Significa sentir que lo que hacés es tuyo; se puede ser autónomo y muy conectado con otros." },
    { t: "Hacer algo para no sentir culpa es una forma de motivación controlada.", r: "b", e: "Verdad. Es la regulación introyectada." },
    { t: "Lograr metas de dinero o fama siempre aumenta el bienestar.", r: "a", e: "Mito. Las metas intrínsecas, como crecer o tener vínculos, se asocian más con el bienestar que las extrínsecas." }
  ]);

  LAB.quiz("esperanza-resiliencia-mitos", [
    { t: "Para Snyder, la esperanza es solo un sentimiento.", r: "a", e: "Mito. Es un modo de pensar con metas, caminos y agencia." },
    { t: "Ann Masten describió la resiliencia como «magia ordinaria».", r: "b", e: "Verdad. Surge de sistemas comunes de protección, no de un don excepcional." },
    { t: "Para florecer hay que tener exactamente tres emociones positivas por cada negativa.", r: "a", e: "Mito. Esa proporción se basó en un modelo matemático refutado en 2013." },
    { t: "El optimismo aprendido consiste en negar los propios errores.", r: "a", e: "Mito. Busca explicar lo que pasó con más precisión, sin exagerar su permanencia ni su alcance." },
    { t: "La resiliencia depende también de la familia, la escuela y la comunidad.", r: "b", e: "Verdad. Masten la piensa como el resultado de muchos sistemas conectados." }
  ]);

  LAB.quiz("sentido-psicoterapia-positiva-mitos", [
    { t: "Tener sentido en la vida y buscarlo son lo mismo.", r: "a", e: "Mito. Michael Steger mide la presencia y la búsqueda de sentido por separado." },
    { t: "Lo que da sentido no siempre hace sentir bien en el momento.", r: "b", e: "Verdad. Criar hijos o cuidar a alguien puede dar mucho sentido y poca alegría inmediata." },
    { t: "La psicología positiva 2.0 de Paul Wong integra el sufrimiento en el bienestar.", r: "b", e: "Verdad. Propone que el bienestar surge de la tensión entre lo positivo y lo negativo." },
    { t: "La psicoterapia positiva de Rashid ignora los síntomas y solo trabaja fortalezas.", r: "a", e: "Mito. Trabaja las fortalezas junto con los síntomas, no en su lugar." },
    { t: "En la psicoterapia positiva, perdonar es obligatorio para sanar.", r: "a", e: "Mito. El perdón se propone como un proceso posible, no como una obligación ni como olvido." },
    { t: "La psicoterapia positiva de Seligman y Rashid es la misma que la de Peseschkian.", r: "a", e: "Mito. Son dos enfoques distintos que comparten el nombre." }
  ]);

  LAB.quiz("guion-de-vida-mitos", [
    { t: "Para Berne, el guion de vida es un plan decidido en la infancia.", r: "b", e: "Verdad. Lo definió como un plan de vida decidido en la infancia, reforzado por los padres y justificado por los hechos posteriores." },
    { t: "Los mandatos de los Goulding siempre se dicen con palabras.", r: "a", e: "Mito. Casi siempre llegan sin palabras: en gestos, silencios y escenas." },
    { t: "Para los Goulding, frente al mandato el chico toma una decisión, y por eso de adulto puede volver a decidir.", r: "b", e: "Verdad. Es la base de la terapia de redecisión." },
    { t: "Los impulsores de Kahler son defectos de personalidad.", r: "a", e: "Mito. Son condiciones para sentirse bien; detrás de cada uno hay una cualidad valiosa." },
    { t: "La economía de las caricias de Steiner describe reglas que racionan el afecto.", r: "b", e: "Verdad. Cinco reglas aprendidas: no dar, no pedir, no aceptar, no rechazar y no darse caricias a uno mismo." },
    { t: "Un guion de vida no se puede cambiar.", r: "a", e: "Mito. Todo el análisis transaccional se apoya en la idea contraria: lo que se decidió se puede volver a decidir." }
  ]);

  LAB.quiz("at-relacional-mitos", [
    { t: "Richard Erskine describió ocho necesidades relacionales que duran toda la vida.", r: "b", e: "Verdad. Seguridad, validación, protección, experiencia compartida, autodefinición, impacto, iniciativa del otro y expresar amor." },
    { t: "Para Erskine, el guion es sobre todo un capricho del chico.", r: "a", e: "Mito. Lo entiende como una protección que el chico construyó cuando sus necesidades no fueron atendidas." },
    { t: "El análisis transaccional relacional considera que lo que siente el terapeuta puede ser información sobre el paciente.", r: "b", e: "Verdad. Hargaden y Sills trabajan la contratransferencia como herramienta, siempre con supervisión." },
    { t: "Berne puso la transferencia en el centro de su método.", r: "a", e: "Mito. Berne prefería lo observable y consciente; la transferencia volvió al centro con la corriente relacional." },
    { t: "William Cornell sumó el cuerpo y las experiencias preverbales a la teoría del guion.", r: "b", e: "Verdad. Retomó la idea de protocolo de Berne y la trabajó desde su formación en terapia corporal." },
    { t: "Una relación terapéutica puede reemplazar por completo lo que faltó en la infancia.", r: "a", e: "Mito. Puede reparar mucho, pero no borra la historia; ofrecerla como sustituto total genera dependencia." }
  ]);

  LAB.quiz("adaptaciones-juegos-mitos", [
    { t: "Las seis adaptaciones de la personalidad son trastornos.", r: "a", e: "Mito. Joines y Stewart las presentan como estilos con fortalezas que se vuelven rígidos bajo presión." },
    { t: "El triángulo dramático de Karpman describe tres roles que se intercambian en los conflictos repetitivos.", r: "b", e: "Verdad. Perseguidor, Salvador y Víctima; lo central es el cambio de rol." },
    { t: "Decirle a alguien que sufre violencia que «se pone en Víctima» es un buen uso del triángulo.", r: "a", e: "Mito. El triángulo describe roles en un juego, no la responsabilidad en una agresión real." },
    { t: "Un descuento es dejar afuera, sin darse cuenta, información necesaria para resolver un problema.", r: "b", e: "Verdad. Es un concepto de la escuela de catexis de Jacqui Schiff." },
    { t: "Para Berne, el antídoto de los juegos es la intimidad.", r: "b", e: "Verdad. Pedir de forma directa lo que el juego busca de forma indirecta." }
  ]);

  LAB.quiz("autonomia-sentido-mitos", [
    { t: "Berne describió la autonomía con tres capacidades: conciencia, espontaneidad e intimidad.", r: "b", e: "Verdad. Lo planteó al final de Juegos en que participamos (1964)." },
    { t: "Ser autónomo, para Berne, es no necesitar a nadie.", r: "a", e: "Mito. La intimidad es una de las tres capacidades de la autonomía." },
    { t: "La physis es la fuerza de crecimiento que Berne tomó de los filósofos griegos.", r: "b", e: "Verdad. Petrūska Clarkson la desarrolló y la puso en el centro de la terapia." },
    { t: "La autorreparentalización de Muriel James consiste en culpar a los padres.", r: "a", e: "Mito. Consiste en construir un Padre interno nuevo que dé los cuidados que faltaron." },
    { t: "Clarkson describió cinco tipos de relación terapéutica, incluida una transpersonal.", r: "b", e: "Verdad. Alianza de trabajo, transferencial, reparadora, de persona a persona y transpersonal." },
    { t: "En análisis transaccional, un buen contrato depende de que otro cambie.", r: "a", e: "Mito. Un buen contrato es concreto, posible y está en manos de quien lo hace." }
  ]);

  LAB.quiz("escuela-clasica-mitos", [
    { t: "Jolande Jacobi fue una de las primeras en ordenar y explicar de forma sistemática la psicología de Jung.", r: "b", e: "Verdad. Su libro La psicología de C. G. Jung (1940) fue durante décadas la introducción más usada, y Jung lo aprobó." },
    { t: "Para von Franz, los cuentos de hadas son simples entretenimientos infantiles sin valor psicológico.", r: "a", e: "Mito. Los consideraba la expresión más pura y simple del inconsciente colectivo, más aún que los grandes mitos." },
    { t: "El «puer aeternus» de von Franz es un diagnóstico clínico de los manuales actuales.", r: "a", e: "Mito. Es una imagen arquetípica para describir una actitud, no una categoría de los manuales diagnósticos." },
    { t: "Neumann leyó los mitos de la creación y del héroe como etapas del desarrollo de la conciencia.", r: "b", e: "Verdad. Es la tesis de Historia del origen de la conciencia (1949)." },
    { t: "Hoy se acepta sin discusión que hay pueblos con una conciencia menos desarrollada que otros.", r: "a", e: "Mito. La idea de una escala evolutiva entre culturas, presente en Neumann, hoy se critica con fuerza." },
    { t: "La escuela clásica pone el acento en los arquetipos, los símbolos y la individuación.", r: "b", e: "Verdad. Así la caracterizó Andrew Samuels en Jung y los posjunguianos (1985)." }
  ]);

  LAB.quiz("escuela-evolutiva-mitos", [
    { t: "Michael Fordham fue de los primeros junguianos en trabajar a fondo con niños.", r: "b", e: "Verdad. Propuso que el sí-mismo existe desde el nacimiento y se despliega en la relación con quienes cuidan al bebé." },
    { t: "Para Fordham, la deintegración es un problema que hay que evitar.", r: "a", e: "Mito. Es un movimiento sano: el sí-mismo se abre al mundo y después reintegra lo vivido." },
    { t: "La escuela evolutiva dialogó con el psicoanálisis de Klein y Winnicott.", r: "b", e: "Verdad. Esa cercanía la distingue de las otras escuelas y le valió críticas de los junguianos más clásicos." },
    { t: "Andrew Samuels propuso la división en escuelas clásica, evolutiva y arquetipal.", r: "b", e: "Verdad. Lo hizo en Jung y los posjunguianos (1985), y él mismo aclaró que es un mapa, no un territorio cerrado." },
    { t: "Para Samuels, la política no tiene nada que hacer en un consultorio.", r: "a", e: "Mito. En La psique política (1993) sostuvo lo contrario: lo social entra a la terapia y la psicología puede aportar a la política." }
  ]);

  LAB.quiz("escuela-arquetipal-mitos", [
    { t: "Rafael López-Pedraza escribió su obra en castellano, desde Venezuela.", r: "b", e: "Verdad. Es uno de los pocos autores posjunguianos importantes que escribieron en nuestra lengua." },
    { t: "Para López-Pedraza, el dios de la psicoterapia es el héroe que vence al monstruo.", r: "a", e: "Mito. Propuso a Hermes: el dios de las fronteras, los pasajes y los rodeos." },
    { t: "Lo titánico, en López-Pedraza, es una imagen del exceso sin medida humana.", r: "b", e: "Verdad. Tomó a los Titanes de los mitos griegos para describir la desmesura de la cultura contemporánea." },
    { t: "Wolfgang Giegerich propuso volver a los mitos como refugio frente al mundo moderno.", r: "a", e: "Mito. Criticó justamente esa nostalgia y propuso pensar las imágenes hasta el final." },
    { t: "Giegerich fue cercano a Hillman antes de tomar su propio camino, más filosófico.", r: "b", e: "Verdad. Empezó en diálogo con la psicología arquetipal y después se apoyó sobre todo en Hegel." }
  ]);

  LAB.quiz("hillman-mitos", [
  { t: "James Hillman se formó como analista en el Instituto C. G. Jung de Zúrich.", r: "b", e: "Recibió su diploma en 1959 y fue director de estudios del Instituto durante una década. Después fundó la psicología arquetipal." },
  { t: "Hillman siguió a Jung en todo y nunca lo discutió.", r: "a", e: "Es un posjunguiano disidente: desconfió del sí-mismo como centro que unifica, criticó el yo heroico y prefirió quedarse con las imágenes antes que traducirlas a conceptos." },
  { t: "Según la teoría de la bellota, todo en la vida ya está escrito.", r: "a", e: "Hillman habló de un llamado, no de un guion. Tomada al pie de la letra, la idea se vuelve fatalismo; conviene usarla como imagen para pensar la vocación." },
  { t: "Para Hillman, un síntoma puede tener algo que mostrar.", r: "b", e: "Llamó patologizar a la tendencia del alma a expresarse a través de lo enfermo. Pero que un síntoma tenga sentido no significa que no haya que tratarlo." },
  { t: "La psicología arquetipal fue validada con ensayos clínicos controlados.", r: "a", e: "Es una propuesta filosófica y clínica, una manera de leer la experiencia, y no pretende ser un método con evidencia experimental." },
  { t: "«Hacer alma» es una expresión que Hillman tomó del poeta John Keats.", r: "b", e: "Keats escribió en una carta de 1819 que el mundo es «el valle donde se hace el alma». Hillman la usó para nombrar la tarea de profundizar la experiencia." },
  { t: "Para Hillman, el alma está solo dentro de las personas.", r: "a", e: "Retomó la idea del anima mundi, el alma del mundo: las ciudades, los objetos y la naturaleza también expresan algo y también sufren." },
  ]);

  LAB.quiz("razon-autonomia-mitos", [
  { t: "Para Kant, la experiencia surge de dos cosas: lo que llega por los sentidos y las formas que pone la mente.", r: "b", e: "Entre esas formas están el espacio, el tiempo y la causa. Separar lo que pasó de lo que agregamos es un ejercicio de lucidez." },
  { t: "Para Epicteto, la reputación es algo que depende de nosotros.", r: "a", e: "Epicteto separó lo que depende de nosotros, que son los juicios, los deseos y las acciones, de lo que no: el cuerpo, la reputación y lo que hacen los demás." },
  { t: "Según Kant, usar a alguien para conseguir algo es siempre algo malo.", r: "a", e: "Kant propuso tratar a las personas como fines y nunca solo como medios. Usar a alguien no siempre es malo, pero conviene notarlo." },
  { t: "Para Schopenhauer, lo que creemos querer muchas veces responde a una necesidad más honda.", r: "b", e: "Por debajo de la representación hay una voluntad que nos mueve. Preguntar «¿para qué?» varias veces ayuda a verlo." },
  { t: "Nietzsche propuso evitar todas las obligaciones para pasar del camello al niño.", r: "a", e: "No se trata de evitar las obligaciones, sino de elegirlas: del «tú debes» al «yo quiero»." },
  { t: "Gran parte del malestar viene de querer controlar lo que no depende de nosotros.", r: "b", e: "Concentrar la energía en la propia respuesta, y no en el resultado de todo, cambia cómo vivimos lo que no controlamos." },
  ]);

  LAB.quiz("vida-breve-mitos", [
  { t: "Séneca sostuvo que la vida es corta por naturaleza.", r: "a", e: "Séneca sostuvo que la vida no es corta por naturaleza, sino porque la malgastamos." },
  { t: "Para Séneca, la vida es suficientemente larga si se usa bien.", r: "b", e: "Eso no quiere decir que la muerte no exista: quiere decir que pensarla puede ayudarnos a elegir mejor." },
  { t: "Pensar en la finitud tiene que ser siempre una experiencia angustiante.", r: "a", e: "Usada como guía, la muerte ayuda a distinguir lo importante de lo urgente, y no hace falta angustiarse para hacerlo." },
  { t: "Mirar un día entero, y no una semana, muestra con claridad dónde está la vida.", r: "b", e: "Permite separar lo que elegiste, lo que te impusieron y lo que se fue sin querer, y decidir qué parte querés recuperar." },
  { t: "Para vivir un momento completo hay que esperar una ocasión especial.", r: "a", e: "Es al revés: una actividad cotidiana, como comer, caminar o lavar los platos, hecha con atención, deja de ser un trámite." },
  { t: "Si pensar en la muerte te genera angustia o desesperanza, conviene dejar el ejercicio y buscar acompañamiento.", r: "b", e: "El laboratorio lo aclara desde el comienzo. Si la reflexión deriva en pensamientos de no querer vivir, podés llamar al 135 (CABA y GBA) o al 0800-345-1435 (todo el país)." },
  ]);

  LAB.quiz("tradiciones-orientales-mitos", [
  { t: "Para el Buda, el sufrimiento no tiene salida.", r: "a", e: "Las cuatro nobles verdades dicen que el sufrimiento existe, que tiene un origen en el apego, que puede cesar y que hay un camino para que cese." },
  { t: "El wu wei es actuar sin forzar, acompañando el curso de las cosas.", r: "b", e: "Lao Tse lo asoció con el agua, que, blanda como es, gasta la piedra." },
  { t: "Según los Yoga Sutras, la práctica consiste en no distraerse nunca.", r: "a", e: "La práctica es notar la distracción y volver al punto, cada vez, sin reproche. Volver también es parte de la práctica." },
  { t: "Un koan del zen no se resuelve con la lógica.", r: "b", e: "Lo que importa es sostener la pregunta hasta que la mente deje de dar vueltas. La duda que genera puede abrir el satori." },
  { t: "Para el taoísmo, el yin y el yang se oponen y no se mezclan nunca.", r: "a", e: "El yin y el yang no se oponen: se transforman uno en otro. Actuar sin forzar es seguir ese movimiento." },
  { t: "Si una de estas prácticas te desborda, podés dejarla y volver cuando quieras.", r: "b", e: "Las prácticas pueden remover emociones o recuerdos. Si algo te desborda, apoyate en el respiro y pedí ayuda si lo necesitás." },
  ]);

  LAB.quiz("lenguajes-amor-mitos", [
  { t: "Según Chapman, hay diez lenguajes del amor.", r: "a", e: "Chapman propuso cinco: palabras de afirmación, tiempo de calidad, actos de servicio, contacto físico y regalos." },
  { t: "El marco de los lenguajes del amor es útil para conversar, pero no tiene el respaldo de investigación de otros enfoques.", r: "b", e: "Por eso conviene tomarlo como punto de partida y no como un diagnóstico de la pareja." },
  { t: "Solemos dar cariño en la forma exacta que el otro necesita.", r: "a", e: "Muchas veces lo damos en la forma que a nosotros nos gusta, no en la que el otro necesita." },
  { t: "Traducir el cariño no es adivinar: es preguntar y observar qué le hace bien a esa persona.", r: "b", e: "Después se prueba una acción concreta en su idioma, y se mira cómo reacciona." },
  { t: "Si en un vínculo hay control del celular, gritos o amenazas, es un tema de lenguajes del amor.", r: "a", e: "No es un tema de lenguajes del amor sino de seguridad. Podés llamar al 144 (violencia de género, las 24 horas) o al 911." },
  { t: "Muchas veces el malentendido en una pareja no es falta de amor, sino de idioma.", r: "b", e: "Mirar la diferencia sin culpa abre una conversación más amable." },
  ]);

  LAB.quiz("marco-aurelio-mitos", [
  { t: "Marco Aurelio escribió las Meditaciones pensando en publicarlas.", r: "a", e: "Escribió para sí mismo y no tenía intención de publicar sus notas. Eso las vuelve directas: son consejos para uno mismo." },
  { t: "Marco Aurelio escribió sus recordatorios para sí mismo, en griego.", r: "b", e: "Eran recordatorios de cómo actuar bien, que podemos probar en el día." },
  { t: "Mirar a los demás con benevolencia exige aprobar lo que hacen.", r: "a", e: "La benevolencia no es aprobar: es reconocer que todos somos parte de algo común, incluso quien nos molesta." },
  { t: "Separar el hecho del juicio es un reencuadre que Marco Aurelio y Epicteto compartían.", r: "b", e: "Un hecho es un dato. El juicio y la historia que le agregamos son otra cosa, y separarlos cambia lo que sentimos." },
  { t: "Recordar que la vida es breve sirve para angustiarse y no postergar nada.", r: "a", e: "Esa conciencia no es para angustiarse, sino para elegir qué importa hoy." },
  { t: "Al empezar la jornada, Marco Aurelio se recordaba con quiénes iba a tratar, qué iba a encontrar y cómo quería actuar.", r: "b", e: "Empezar con propósito le da forma al día." },
  ]);

  LAB.quiz("pensamientos-repetitivos-mitos", [
  { t: "Con suficiente práctica se puede apagar la mente.", r: "a", e: "Nadie puede apagar la mente. Lo que se puede aprender es darse cuenta de que uno está dando vueltas, tomar distancia y elegir qué hacer después." },
  { t: "Pelearse con un pensamiento suele hacerlo más fuerte.", r: "b", e: "Por eso la idea no es ganarle al pensamiento, sino soltarlo." },
  { t: "Pensar un problema y rumiar son lo mismo.", r: "a", e: "Pensar un problema avanza: aparecen ideas, opciones, decisiones. Rumiar da vueltas sin llegar a ningún lado." },
  { t: "Defusión es dejar de estar fundido con un pensamiento y verlo como algo que la mente produce.", r: "b", e: "Es un término de la terapia de aceptación y compromiso. El pensamiento no cambia, pero cambia tu relación con él." },
  { t: "El mindfulness desapegado de Wells consiste en vaciar la mente.", r: "a", e: "No se trata de vaciar la mente, sino de dejar que un pensamiento esté ahí sin hacer nada con él, como el tigre del ejercicio." },
  { t: "Las preguntas abstractas de «por qué» alimentan el bucle, y las concretas ayudan a salir.", r: "b", e: "Preguntas como «¿qué pasó?» y «¿qué hago ahora?» ayudan a salir. Ese es el cambio que hace el formulario del «por qué» al «cómo»." },
  ]);

  LAB.quiz("pesadillas-mitos", [
  { t: "Ensayar de día una versión nueva de la pesadilla no sirve para nada.", r: "a", e: "El ensayo en imaginación consiste en cambiar un elemento del sueño y ensayar la versión nueva de día. En el estudio de Krakow y su equipo (2001, JAMA), tres sesiones bastaron para reducir las pesadillas." },
  { t: "Al despertar de una pesadilla, anclar la atención en lo que te rodea le avisa al cuerpo que ya no estás en el sueño.", r: "b", e: "Mirar, nombrar y sentir el apoyo son tres formas de avisarle al cuerpo dónde estás." },
  { t: "Para trabajar una pesadilla hay que escribir todos los detalles más dolorosos.", r: "a", e: "La consigna pide escribirla sin entrar en los detalles más dolorosos. Y si viene de un trauma, conviene hacerlo con acompañamiento profesional." },
  { t: "Escribir antes de dormir lo que da vueltas ayuda a separar lo que se puede hacer mañana de lo que solo se puede soltar.", r: "b", e: "Lo que se escribe deja de dar vueltas en la cabeza." },
  { t: "Si te despertás con calor o inquietud, lo mejor es mirar el reloj para saber cuánto falta.", r: "a", e: "El laboratorio sugiere destaparte un poco, tomar agua y volver a acostarte sin mirar el reloj." },
  { t: "Si las pesadillas se relacionan con una experiencia de violencia o trauma, no tenés que trabajarlas sola o solo.", r: "b", e: "Hay líneas de ayuda: el 144, el 911, el 135 (CABA y GBA) y el 0800-345-1435 (todo el país)." },
  ]);

  LAB.quiz("presencia-mitos", [
  { t: "Prestar atención plena es dejar la mente en blanco.", r: "a", e: "Es darte cuenta de que estabas en otro lado y volver: a la respiración, a los pies en el piso, al ruido de la calle." },
  { t: "Ir y volver con paciencia, una y otra vez, es la práctica.", r: "b", e: "Volver a la respiración cada vez que te distraés no es un fracaso: es la práctica misma." },
  { t: "La atención plena reemplaza un tratamiento.", r: "a", e: "No lo reemplaza, aunque puede ayudar a bajar la ansiedad y a tomar distancia de los pensamientos que no paran." },
  { t: "Exhalar más largo de lo que inhalás le indica al cuerpo que puede bajar la guardia.", r: "b", e: "Por eso el ritmo calmante de la respiración guiada es 4 · 6." },
  { t: "Es mejor practicar mucho de vez en cuando que poco y seguido.", r: "a", e: "El laboratorio propone lo contrario: un minuto alcanza, y es mejor poco y seguido que mucho de vez en cuando." },
  { t: "En algunas personas, sobre todo con historias de trauma, prestar atención al cuerpo puede traer malestar en lugar de calma.", r: "b", e: "Si te pasa, abrí los ojos, mirá a tu alrededor y volvé a algo concreto. No es un error tuyo: es una señal para hacerlo acompañado." },
  ]);

  LAB.quiz("psicoanalisis-practica-mitos", [
  { t: "Freud pidió a sus pacientes decir todo lo que se les ocurriera, sin seleccionar.", r: "b", e: "De ahí nació el método de la asociación libre. Escribir sin corregir durante unos minutos muestra qué se repite." },
  { t: "El objeto transicional de Winnicott sirve solo en la infancia.", r: "a", e: "Ese espacio intermedio también existe en los adultos: un lugar, una canción o un objeto que calma sin que tenga que estar otra persona." },
  { t: "Para Winnicott, el objeto transicional es la persona misma.", r: "a", e: "No es la persona, pero la representa en su ausencia. Ayuda a estar con uno mismo sin sentirse solo." },
  { t: "Bion describió la función contenedora: alguien que recibe una emoción confusa, la piensa y la devuelve en una forma comprensible.", r: "b", e: "Pensó que la mente se forma cuando alguien contiene lo que no podemos procesar solos. Hoy también podemos ser nuestro propio contenedor." },
  { t: "Kohut puso la empatía en un lugar secundario del trabajo terapéutico.", r: "a", e: "La puso en el centro: sentirse comprendido por otro permite crecer por dentro." },
  { t: "Si la asociación libre te desborda, podés cortar la práctica y apoyarte en la respiración.", r: "b", e: "Puede traer recuerdos o emociones intensas. Si se repite, conviene pedir acompañamiento." },
  ]);
})();
