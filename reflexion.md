# Reflexion sobre el grado de autonomia

El agente desarrollado tiene un grado de autonomia bajo. Puede recibir una entrada del usuario, procesarla y responder sin que una persona seleccione manualmente la respuesta. Sin embargo, su comportamiento depende totalmente de reglas fijas escritas en el codigo.

El agente no tiene memoria entre turnos. Esto significa que no recuerda lo que el usuario dijo antes. Si el usuario escribe "y ahora?" despues de preguntar la hora, el agente no puede relacionar esa nueva entrada con la conversacion anterior. Tampoco tiene contexto sobre el usuario, sobre el objetivo de la conversacion ni sobre situaciones pasadas.

Ademas, el agente no planea. Solo clasifica una entrada y responde. No divide problemas en pasos, no compara varias soluciones y no puede decidir usar una herramienta externa. Tampoco reflexiona sobre sus errores, porque no revisa si su respuesta fue correcta ni aprende de las entradas que no entendio.

Por estas razones, el agente se encuentra en el extremo bajo del espectro de autonomia. Es mas autonomo que un script completamente fijo, porque decide entre varias respuestas posibles segun la entrada. Pero sigue siendo determinista, sin memoria y sin aprendizaje.

Para aumentar su autonomia se podria agregar memoria de conversacion, herramientas externas como una API de clima o calendario, reglas mas amplias o incluso un modelo de lenguaje. Tambien se podria incluir una etapa de reflexion para revisar respuestas y mejorar cuando una entrada no sea reconocida. Aun asi, mientras dependa solo de reglas if/elif/else, su autonomia seguira siendo limitada.
