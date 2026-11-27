CREATE TABLE IF NOT EXISTS telemetry_events (
    event_id UUID NOT NULL,
    source_system VARCHAR(64) NOT NULL,
    event_timestamp TIMESTAMPTZ NOT NULL,
    latency_ms DOUBLE PRECISION NOT NULL CHECK (latency_ms >= 0),
    status_code INTEGER NOT NULL,
    payload JSONB DEFAULT '{}'::jsonb,
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (event_id, event_timestamp)
) PARTITION BY RANGE (event_timestamp);

CREATE TABLE IF NOT EXISTS telemetry_events_default
    PARTITION OF telemetry_events DEFAULT;

CREATE INDEX IF NOT EXISTS idx_telemetry_source_ts
    ON telemetry_events (source_system, event_timestamp DESC);
