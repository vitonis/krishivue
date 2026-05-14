import pandas as pd
import pickle
import torch
import os

def load_csv(filepath):
    """Loads a CSV file into a pandas DataFrame."""
    if not os.path.exists(filepath):
        print(f"Warning: File not found at {filepath}")
        return pd.DataFrame()
    return pd.read_csv(filepath)

def save_csv(df, filepath):
    """Saves a pandas DataFrame to a CSV file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)

def save_pickle(obj, filepath):
    """Saves a Python object as a pickle file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'wb') as f:
        pickle.dump(obj, f)

def load_pickle(filepath):
    """Loads a pickle file."""
    with open(filepath, 'rb') as f:
        return pickle.load(f)

def save_torch_model(model, filepath):
    """Saves a PyTorch model state dict."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    torch.save(model.state_dict(), filepath)

def load_torch_model(model, filepath):
    """Loads a PyTorch model state dict."""
    model.load_state_dict(torch.load(filepath))
    return model
