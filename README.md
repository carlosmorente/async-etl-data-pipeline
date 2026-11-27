# Async ETL Data Pipeline

Pipeline de ingeniería de datos diseñado para la ingesta, validación estricta de esquemas y carga incremental de alto rendimiento sobre PostgreSQL.

## Estructura del proyecto

- `sql/schema.sql`: Definición de tablas particionadas por rango temporal e índices compuestos en PostgreSQL.
- `pipelines/transform.py`: Limpieza, deduplicación y validación de tipos en memoria mediante Pydantic v2.
- `pipelines/load.py`: Carga masiva de registros utilizando el protocolo `COPY FROM STDIN` de `psycopg3`.
- `.github/workflows/ci.yml`: Pipeline de CI con `ruff` y `pytest` en GitHub Actions.

## Características técnicas

- **Integridad de datos:** Filtrado y rechazo automático de registros corruptos o duplicados antes de tocar la base de datos.
- **Carga de alto rendimiento:** Uso de streaming `COPY` en PostgreSQL para minimizar latencia y sobrecarga de transacciones.
- **Particionado nativo:** Esquema preparado para retención y consultas analíticas rápidas por ventana temporal.

## Uso rápido

    pip install -r requirements.txt
    ruff check .
    pytest
