import pytest
from src.utils.common import get_config

def test_load_config():
    paths = get_config("paths")
    assert "data" in paths
    assert "models" in paths

def test_model_params():
    params = get_config("model_params")
    assert "xgboost_yield" in params
    assert "efficientnet_pest" in params
