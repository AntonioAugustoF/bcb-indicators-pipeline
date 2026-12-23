from datetime import date, timedelta

import duckdb

CREATE_RAW_TABLE = """
create table if not exists raw_observations (
    series_code integer,
    data varchar,
    valor varchar,
    loaded_at timestamp default current_timestamp,
    primary key (series_code, data)
);
"""

DB_PATH = "data/bcb.duckdb"

UPSERT_RAW = """
insert into raw_observations (series_code, data, valor)
values (?, ?, ?)
on conflict (series_code, data) do update set
    valor = excluded.valor,
    loaded_at = now();
"""

GET_WATERMARK = """
select max(strptime(data, '%d/%m/%Y'))::date
from raw_observations
where series_code = ?
"""

BACKFILL_START = date(1995, 1, 1)
LOOKBACK_DAYS = 90


def connect() -> duckdb.DuckDBPyConnection:
    return duckdb.connect(DB_PATH)


def create_raw_table(con: duckdb.DuckDBPyConnection) -> None:
    con.execute(CREATE_RAW_TABLE)


def upsert_raw(con: duckdb.DuckDBPyConnection, series_code: int, rows: list[dict]) -> int:
    params = [(series_code, row["data"], row["valor"]) for row in rows]
    con.executemany(UPSERT_RAW, params)
    return len(rows)


def get_watermark(con: duckdb.DuckDBPyConnection, series_code: int) -> date | None:
    result = con.execute(GET_WATERMARK, [series_code]).fetchone()
    return result[0]


def compute_start(watermark: date | None) -> date:
    if watermark is None:
        return BACKFILL_START
    return watermark - timedelta(days=LOOKBACK_DAYS)
