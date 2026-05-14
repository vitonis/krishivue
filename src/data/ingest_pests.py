import os
from src.utils.common import get_config
from src.utils.logger import setup_logger

logger = setup_logger("ingest_pests")

def ingest_pest_images():
    paths = get_config("paths")
    img_dir = paths['data']['pest_images_dir']
    labels_path = paths['data']['pest_labels_csv']

    logger.info(f"Checking images in {img_dir}")
    if os.path.exists(img_dir):
        images = os.listdir(img_dir)
        logger.info(f"Found {len(images)} images")
    else:
        logger.warning(f"Image directory {img_dir} not found")

    return img_dir, labels_path

if __name__ == "__main__":
    ingest_pest_images()
