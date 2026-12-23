from datetime import date

import duckdb
import pytest

from bcb_pipeline.load import compute_start, create_raw_table, get_watermark, upsert_raw


@pytest.fixture
def con():
    connection = duckdb.connect(":memory:")
    create_raw_table(connection)
    yield connection
    connection.close()


def test_compute_start_without_watermark_returns_backfill_start():
    assert compute_start(None) == date(1995, 1, 1)


def test_compute_start_with_watermark_goes_back_90_days():
    assert compute_start(date(2024, 12, 1)) == date(2024, 9, 2)


def test_upsert_twice_does_not_duplicate(con):
    rows = [{"data": "01/01/2024", "valor": "0.42"}]
    upsert_raw(con, 433, rows)
    upsert_raw(con, 433, rows)
    count = con.execute("select count(*) from raw_observations").fetchone()[0]
    assert count == 1


def test_upsert_updates_revised_value(con):
    upsert_raw(con, 433, [{"data": "01/01/2024", "valor": "0.42"}])
    upsert_raw(con, 433, [{"data": "01/01/2024", "valor": "0.50"}])
    valor = con.execute("select valor from raw_observations").fetchone()[0]
    assert valor == "0.50"


def test_get_watermark_returns_none_when_series_has_no_rows(con):
    assert get_watermark(con, 433) is None


def test_get_watermark_returns_latest_date(con):
    upsert_raw(
        con, 433, [{"data": "01/03/2024", "valor": "0.42"}, {"data": "01/01/2024", "valor": "0.50"}]
    )
    assert get_watermark(con, 433) == date(2024, 3, 1)
