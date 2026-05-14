from src.utils.io_helpers import load_csv
from src.utils.common import get_config
from src.utils.logger import setup_logger

logger = setup_logger("ingest_recommendation")

def ingest_recommendation_data():
    paths = get_config("paths")
    reco_path = paths['data']['recommendation_csv']

    logger.info(f"Loading recommendation data from {reco_path}")
    df_reco = load_csv(reco_path)

    return df_reco

if __name__ == "__main__":
    ingest_recommendation_data()
