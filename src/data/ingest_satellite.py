import os
from src.utils.io_helpers import load_csv
from src.utils.common import get_config
from src.utils.logger import setup_logger

logger = setup_logger("ingest_satellite")

def ingest_satellite_data():
    paths = get_config("paths")
    ndvi_dir = paths['data'].get('ndvi_tiles', 'data/raw/satellite/ndvi_tiles')
    boundaries_path = paths['data']['field_boundaries']

    logger.info(f"Checking satellite data in {ndvi_dir}")
    if os.path.exists(ndvi_dir):
        tiles = os.listdir(ndvi_dir)
        logger.info(f"Found {len(tiles)} NDVI tiles")
    else:
        logger.warning(f"NDVI tile directory {ndvi_dir} not found")

    return ndvi_dir, boundaries_path

if __name__ == "__main__":
    ingest_satellite_data()
