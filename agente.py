"""Agente reflex simple para la Actividad Clase 5.

El agente recibe mensajes del usuario, normaliza la entrada, clasifica la
intencion mediante reglas fijas y responde con frases predeterminadas.
"""

from __future__ import annotations

from datetime import datetime
import re
import unicodedata


class SimpleAgent:
    """Agente reflex determinista, simple y sin memoria.

    El agente no aprende ni recuerda conversaciones anteriores. Solo aplica
    reglas if/elif/else sobre el texto normalizado del usuario.
    """

    def percibir(self, entrada_usuario: str) -> str:
        """Normaliza la entrada del usuario.

        Convierte el texto a minusculas, elimina acentos, quita espacios extra
        y deja la frase lista para que el metodo decidir pueda evaluarla con
        reglas simples.
        """
        if not isinstance(entrada_usuario, str):
            raise TypeError("La entrada debe ser una cadena de texto.")

        texto = entrada_usuario.strip().lower()
        texto = unicodedata.normalize("NFD", texto)
        texto = "".join(caracter for caracter in texto if unicodedata.category(caracter) != "Mn")
        texto = re.sub(r"\s+", " ", texto)
        return texto

    def decidir(self, percepcion: str) -> str:
        """Clasifica la intencion del usuario usando reglas if/elif/else."""
        if not percepcion:
            return "desconocida"

        if any(palabra in percepcion for palabra in ["hola", "buenos dias", "buenas tardes", "buenas noches", "hey"]):
            return "saludo"
        elif any(frase in percepcion for frase in ["hora", "que hora es", "dime la hora", "hora actual"]):
            return "consulta_hora"
        elif any(palabra in percepcion for palabra in ["adios", "hasta luego", "nos vemos", "salir", "bye"]):
            return "despedida"
        else:
            return "desconocida"

    def actuar(self, intencion: str) -> str:
        """Genera la respuesta correspondiente a la intencion detectada."""
        if intencion == "saludo":
            return "Hola, soy un agente reflex simple. Puedes saludarme, pedirme la hora o despedirte."
        elif intencion == "consulta_hora":
            hora_actual = datetime.now().strftime("%H:%M")
            return f"La hora actual del sistema es {hora_actual}."
        elif intencion == "despedida":
            return "Hasta luego. Gracias por usar el agente reflex."
        else:
            return "No reconozco esa intencion. Intenta con un saludo, una consulta de hora o una despedida."

    def responder(self, entrada_usuario: str) -> str:
        """Ejecuta el ciclo percibir, decidir y actuar para una entrada."""
        percepcion = self.percibir(entrada_usuario)
        intencion = self.decidir(percepcion)
        return self.actuar(intencion)


def main() -> None:
    """Ejecuta un bucle de consola para interactuar con el agente."""
    agente = SimpleAgent()
    print("Agente reflex iniciado. Escribe 'salir' para terminar.")

    while True:
        entrada = input("Usuario: ")
        percepcion = agente.percibir(entrada)
        intencion = agente.decidir(percepcion)
        respuesta = agente.actuar(intencion)
        print(f"Agente: {respuesta}")

        if intencion == "despedida":
            break


if __name__ == "__main__":
    main()
