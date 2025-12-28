import logging
from config import BASE_DATA_PATH, SYMBOLS, INTERVAL, TODAY
from client import fetch_klines
from utils import save_raw_json

logging.basicConfig(level=logging.INFO, format="%(asctime)s: %(message)s")

def run():
    print(f"--- Starting Data Collection for {TODAY} ---")
    for symbol in SYMBOLS:
        try:
            # 1. Fetch the data
            logging.info(f"Ingesting {symbol}")
            data = fetch_klines(symbol, INTERVAL)
            
            # B.Setup the folder and filename
            folder = f"{BASE_DATA_PATH}/date={TODAY}"
            name = f"{symbol}.json"

            save_raw_json(data, folder, name)

            logging.info(f"Saved {symbol} successfully")

        except Exception as e:
            logging.error(f"Failed for {symbol}: {e}")
    print("---All tasks finished! ---")
if __name__ == "__main__":
    run()
