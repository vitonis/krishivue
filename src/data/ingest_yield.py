from src.utils.io_helpers import load_csv, save_csv
from src.utils.common import get_config
from src.utils.logger import setup_logger
import os

logger = setup_logger("ingest_yield")

def ingest_yield_data():
    paths = get_config("paths")
    yield_path = paths['data']['yield_csv']
    weather_path = paths['data']['weather_csv']

    logger.info(f"Loading yield data from {yield_path}")
    df_yield = load_csv(yield_path)

    logger.info(f"Loading weather data from {weather_path}")
    df_weather = load_csv(weather_path)

    if not df_yield.empty:
        interim_yield_path = os.path.join("data", "interim", "cleaned_yield.csv")
        logger.info(f"Saving cleaned yield data to {interim_yield_path}")
        save_csv(df_yield, interim_yield_path)

    return df_yield, df_weather

if __name__ == "__main__":
    ingest_yield_data()
