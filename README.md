# API Smoke Runner

Pequeño runner de pruebas de API con pytest y CLI.

## Requisitos
- Python 3.10+

## Instalar
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

## Ejecutar
api-smoke run

## Configuracion
Variables de entorno:
- API_SMOKE_BASE_URL
- API_SMOKE_TIMEOUT
- API_SMOKE_REPORT_PATH

## Estructura
- api_smoke/: cliente, checks, cli
- tests/: pruebas unitarias
