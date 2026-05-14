from sklearn.ensemble import RandomForestClassifier
from src.utils.io_helpers import load_csv, save_pickle
from src.utils.common import get_config
from src.utils.logger import setup_logger

logger = setup_logger("train_rf_reco")

def train_reco_model():
    paths = get_config("paths")
    params = get_config("model_params")["random_forest_reco"]

    logger.info("Loading processed training data for recommendation")
    df_train = load_csv(paths['processed']['reco_train'])

    if df_train.empty:
        logger.error("Training data is empty. Cannot train model.")
        return

    X = df_train.drop(columns=['recommendation'])
    y = df_train['recommendation']

    logger.info("Initializing Random Forest Classifier")
    model = RandomForestClassifier(**params)

    logger.info("Fitting model")
    model.fit(X, y)

    logger.info(f"Saving model to {paths['models']['randomforest_model']}")
    save_pickle(model, paths['models']['randomforest_model'])

if __name__ == "__main__":
    train_reco_model()
