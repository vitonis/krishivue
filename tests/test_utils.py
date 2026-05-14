import pandas as pd
import os
from src.utils.io_helpers import save_csv, load_csv

def test_csv_io(tmp_path):
    d = tmp_path / "data"
    d.mkdir()
    file_path = d / "test.csv"
    df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
    save_csv(df, str(file_path))

    assert os.path.exists(file_path)

    df_loaded = load_csv(str(file_path))
    assert df_loaded.shape == (2, 2)
    assert list(df_loaded.columns) == ['a', 'b']
