import requests
import time

BASE_URL = "https://api.binance.com/api/v3/klines"

def fetch_klines(symbol, interval, limit=500):
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }

    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()

    return response.json()
