from bcb_pipeline.load import connect, create_raw_table
from bcb_pipeline.pipeline import run_series

SERIES = [1, 432, 433]


def main() -> int:
    con = connect()
    create_raw_table(con)

    for series_code in SERIES:
        loaded = run_series(con, series_code)
        print(f"{series_code}: {loaded} rows")

    con.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
