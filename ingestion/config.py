from datetime import datetime

BASE_DATA_PATH = "data/raw/crypto/binance"

SYMBOLS = ["BTCUSDT", "ETHUSDT"]
INTERVAL = "1h"

REQUEST_TIMEOUT = 10
MAX_RETRIES = 3

TODAY = datetime.utcnow().strftime("%Y-%m-%d")
