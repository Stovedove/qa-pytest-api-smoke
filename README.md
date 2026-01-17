# API Smoke Runner

Runner simple de smoke tests HTTP con salida en JSON.

## Requisitos
- Python 3.10+

## Instalar
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

## Uso rapido
api-smoke run

## Configuracion
Variables de entorno:
- API_SMOKE_BASE_URL
- API_SMOKE_TIMEOUT
- API_SMOKE_REPORT_PATH

Ejemplo:
copy .env.example .env

## Reporte
Se guarda en `reports/latest.json` con conteo de pasados y fallidos.

## Estructura
- api_smoke/: cliente, checks, cli, reporte
- reports/: salida JSON
- tests/: pruebas unitarias
