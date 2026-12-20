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


def connect() -> duckdb.DuckDBPyConnection:
    return duckdb.connect(DB_PATH)


def create_raw_table(con: duckdb.DuckDBPyConnection) -> None:
    con.execute(CREATE_RAW_TABLE)


def upsert_raw(con: duckdb.DuckDBPyConnection, series_code: int, rows: list[dict]) -> int:
    params = [(series_code, row["data"], row["valor"]) for row in rows]
    con.executemany(UPSERT_RAW, params)
    return len(rows)
