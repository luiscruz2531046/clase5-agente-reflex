# Actividad Clase 5 - Agente Reflex

Este repositorio contiene un agente reflex simple desarrollado en Python 3.11+.
El agente reconoce tres intenciones principales: saludo, consulta de hora y despedida.
Tambien incluye un caso por defecto para entradas no reconocidas.

## Archivos principales

- `agente.py`: implementacion de la clase `SimpleAgent` y bucle de consola.
- `test_agente.py`: pruebas ejecutables con `pytest`.
- `bitacora_codex.md`: bitacora de dos iteraciones con Codex.
- `reflexion.md`: reflexion sobre el grado de autonomia del agente.
- `Clase5_CruzGonzalezLuisDemetrio.tex`: documento LaTeX para generar el PDF.

## Ejecucion del agente

```bash
python agente.py
```

## Ejecucion de pruebas

```bash
pytest -q
```

## Requisitos

- Python 3.11 o superior
- pytest

Instalacion opcional de pytest:

```bash
pip install pytest
```
