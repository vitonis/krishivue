import xgboost as xgb
from src.utils.io_helpers import load_csv, save_pickle
from src.utils.common import get_config
from src.utils.logger import setup_logger

logger = setup_logger("train_xgboost")

def train_yield_model():
    paths = get_config("paths")
    params = get_config("model_params")["xgboost_yield"]

    logger.info("Loading processed training data")
    df_train = load_csv(paths['processed']['yield_train'])

    if df_train.empty:
        logger.error("Training data is empty. Cannot train model.")
        return

    # Assuming 'target' is the column name for yield
    X = df_train.drop(columns=['target'])
    y = df_train['target']

    logger.info("Initializing XGBoost Regressor")
    model = xgb.XGBRegressor(**params)

    logger.info("Fitting model")
    model.fit(X, y)

    logger.info(f"Saving model to {paths['models']['xgboost_model']}")
    save_pickle(model, paths['models']['xgboost_model'])

if __name__ == "__main__":
    train_yield_model()
