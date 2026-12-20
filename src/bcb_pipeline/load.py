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


def connect() -> duckdb.DuckDBPyConnection:
    return duckdb.connect(DB_PATH)


def create_raw_table(con: duckdb.DuckDBPyConnection) -> None:
    con.execute(CREATE_RAW_TABLE)