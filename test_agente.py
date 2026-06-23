"""Pruebas para el agente reflex de la Actividad Clase 5."""

from agente import SimpleAgent


def test_percibir_normaliza_texto() -> None:
    agente = SimpleAgent()
    assert agente.percibir("  HOLA   ¿QUÉ TAL?  ") == "hola ¿que tal?"


def test_decidir_saludo() -> None:
    agente = SimpleAgent()
    percepcion = agente.percibir("Buenos dias")
    assert agente.decidir(percepcion) == "saludo"


def test_decidir_consulta_hora() -> None:
    agente = SimpleAgent()
    percepcion = agente.percibir("Me puedes decir la hora actual")
    assert agente.decidir(percepcion) == "consulta_hora"


def test_decidir_despedida() -> None:
    agente = SimpleAgent()
    percepcion = agente.percibir("nos vemos")
    assert agente.decidir(percepcion) == "despedida"


def test_responder_caso_desconocido() -> None:
    agente = SimpleAgent()
    respuesta = agente.responder("quiero calcular una integral")
    assert "No reconozco" in respuesta
