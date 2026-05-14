from src.utils.io_helpers import load_pickle
from src.utils.common import get_config
import pandas as pd

def predict_yield(input_data):
    """
    input_data: pd.DataFrame or dict with features
    """
    paths = get_config("paths")
    model_path = paths['models']['xgboost_model']

    model = load_pickle(model_path)

    if isinstance(input_data, dict):
        input_data = pd.DataFrame([input_data])

    prediction = model.predict(input_data)
    return prediction

if __name__ == "__main__":
    # Example usage:
    # result = predict_yield({'feature1': 1.0, 'feature2': 0.5})
    # print(result)
    pass
