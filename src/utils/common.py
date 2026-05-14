import yaml
import os

def load_yaml(filepath):
    """Loads a YAML file from a given path."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"YAML file not found at: {filepath}")
    with open(filepath, "r") as f:
        return yaml.safe_load(f)

def get_config(config_type="paths"):
    """
    Convenience function to load configs.
    config_type can be 'paths' or 'model_params'.
    """
    config_path = f"config/{config_type}.yaml"
    return load_yaml(config_path)
