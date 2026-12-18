from datetime import date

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
