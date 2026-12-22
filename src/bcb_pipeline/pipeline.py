from datetime import date

import duckdb

from bcb_pipeline.extract import fetch_full_series
from bcb_pipeline.load import compute_start, get_watermark, upsert_raw


def run_series(con: duckdb.DuckDBPyConnection, series_code: int) -> int:
    watermark = get_watermark(con, series_code)
    start = compute_start(watermark)
    end = date.today()
    rows = fetch_full_series(series_code, start, end)
    return upsert_raw(con, series_code, rows)
