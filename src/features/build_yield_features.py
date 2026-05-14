from src.utils.io_helpers import load_csv, save_csv
from src.utils.common import get_config
from src.utils.logger import setup_logger
import os

logger = setup_logger("build_yield_features")

def build_yield_features():
    paths = get_config("paths")
    interim_yield_path = os.path.join("data", "interim", "cleaned_yield.csv")

    logger.info(f"Loading interim yield data from {interim_yield_path}")
    df_yield = load_csv(interim_yield_path)

    if df_yield.empty:
        logger.warning("Interim yield data is empty. Skipping feature building.")
        return

    # Placeholder for feature engineering logic
    # df_features = perform_feature_engineering(df_yield)
    df_features = df_yield

    train_path = paths['processed']['yield_train']
    logger.info(f"Saving processed training data to {train_path}")
    save_csv(df_features, train_path)

    return df_features

if __name__ == "__main__":
    build_yield_features()
