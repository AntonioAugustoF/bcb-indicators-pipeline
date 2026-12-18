from datetime import date, timedelta

import requests


def fetch_series(series_code: int, start: date, end: date) -> list[dict]:
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{series_code}/dados"
    response = requests.get(
        url,
        params={
            "formato": "json",
            "dataInicial": start.strftime("%d/%m/%Y"),
            "dataFinal": end.strftime("%d/%m/%Y"),
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def split_windows(start: date, end: date) -> list[tuple[date, date]]:
    windows = []
    current = start

    while current <= end:
        normal_end = current.replace(year=current.year + 10) - timedelta(days=1)
        window_end = min(normal_end, end)
        windows.append((current, window_end))
        current = normal_end + timedelta(days=1)

    return windows


def fetch_full_series(series_code: int, start: date, end: date) -> list[dict]:
    rows = []
    for window_start, window_end in split_windows(start, end):
        rows.extend(fetch_series(series_code, window_start, window_end))

    return rows
