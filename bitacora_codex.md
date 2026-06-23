# Bitacora de iteraciones con Codex

## Iteracion 1

**Prompt enviado:**

> Crea un agente reflex en Python 3.11 que tenga una clase SimpleAgent. El agente debe recibir preguntas del usuario, normalizar la entrada, clasificar la intencion con reglas if/elif/else y responder frases predeterminadas. Debe reconocer saludo, consulta de hora, despedida y tener un caso por defecto.

**Que devolvio Codex:**

Codex propuso una clase con metodos para recibir texto, clasificarlo y responder. Tambien incluyo un bucle de consola sencillo para interactuar con el usuario.

**Que conserve, cambie o descarte:**

Conserve la idea de separar el agente en metodos diferentes. Cambie la normalizacion para eliminar acentos y espacios extra, porque una entrada como "¿QUE HORA ES?" o "qué hora es" deberia funcionar igual. Descarte una version donde toda la logica estaba dentro del bucle, porque era mas dificil de explicar y probar.

**Justificacion:**

Separar percibir, decidir y actuar hace que el codigo sea mas claro y permite relacionarlo directamente con el ciclo PRAR revisado en clase.

## Iteracion 2

**Prompt enviado:**

> Mejora el agente para que tenga docstrings, comentarios claros, pruebas con pytest y una mejor estructura para explicar las etapas percibir, decidir y actuar en un reporte academico.

**Que devolvio Codex:**

Codex agrego docstrings, una funcion principal y ejemplos de pruebas para verificar saludo, hora, despedida y entrada desconocida.

**Que conserve, cambie o descarte:**

Conserve las pruebas basicas con pytest. Cambie algunos nombres para que fueran mas claros en espanol, como `percepcion` e `intencion`. Descarte pruebas que dependian de una hora exacta, porque la hora cambia cada vez que se ejecuta el programa.

**Justificacion:**

Las pruebas no deben depender de datos cambiantes. Por eso se valida que la intencion de hora se detecte correctamente, sin exigir una hora fija.

## Error, omision o mejora detectada

Una mejora detectada fue que la primera version no eliminaba acentos. Por eso, si el usuario escribia "qué hora es", el programa podia fallar si la regla esperaba "que hora es". La version mejorada normaliza acentos con `unicodedata`.

Otra omision fue que la respuesta inicial de Codex no incluia pruebas. Se agrego `test_agente.py` porque la actividad pide al menos una prueba ejecutable con pytest.
