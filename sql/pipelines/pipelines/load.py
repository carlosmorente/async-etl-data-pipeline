import json
import psycopg
from pipelines.transform import TelemetryRecord


def bulk_copy_records(dsn: str, records: list[TelemetryRecord]) -> int:
    """Streams validated records into PostgreSQL using binary/text COPY protocol."""
    if not records:
        return 0

    columns = ("event_id", "source_system", "event_timestamp", "latency_ms", "status_code", "payload")
    copy_sql = f"COPY telemetry_events ({', '.join(columns)}) FROM STDIN"

    with psycopg.connect(dsn) as conn:
        with conn.cursor() as cur:
            with cur.copy(copy_sql) as copy:
                for rec in records:
                    copy.write_row((
                        str(rec.event_id),
                        rec.source_system,
                        rec.event_timestamp,
                        rec.latency_ms,
                        rec.status_code,
                        json.dumps(rec.payload),
                    ))
        conn.commit()

    return len(records)
