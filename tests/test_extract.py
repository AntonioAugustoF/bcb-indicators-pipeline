from datetime import date

from bcb_pipeline.extract import split_windows


def test_short_period_returns_one_window():
    windows = split_windows(date(2020, 1, 1), date(2024, 12, 31))
    assert windows == [(date(2020, 1, 1), date(2024, 12, 31))]


def test_long_period_is_split_into_10_year_windows():
    windows = split_windows(date(1995, 1, 1), date(2024, 12, 31))
    assert windows == [
        (date(1995, 1, 1), date(2004, 12, 31)),
        (date(2005, 1, 1), date(2014, 12, 31)),
        (date(2015, 1, 1), date(2024, 12, 31)),
    ]


def test_start_on_february_29():  # leap day
    windows = split_windows(date(2016, 2, 29), date(2024, 12, 31))
    assert windows == [(date(2016, 2, 29), date(2024, 12, 31))]
