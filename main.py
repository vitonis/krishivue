import argparse
from src.utils.logger import setup_logger

from src.data.ingest_yield import ingest_yield_data
from src.data.ingest_pests import ingest_pest_images
from src.data.ingest_satellite import ingest_satellite_data
from src.data.ingest_recommendation import ingest_recommendation_data

from src.training.train_xgboost_yield import train_yield_model
from src.training.train_efficientnet_pest import train_pest_model
from src.training.train_randomforest_reco import train_reco_model
from src.training.evaluate_all import evaluate_all_models

logger = setup_logger("main")

def main():
    parser = argparse.ArgumentParser(description="Krishivue AI Main Entry Point")
    parser.add_argument("--mode", type=str, choices=["ingest", "train", "evaluate"], help="Mode to run")
    parser.add_argument("--model", type=str, choices=["yield", "pest", "satellite", "reco", "all"], help="Model to operate on")

    args = parser.parse_args()

    if args.mode == "ingest":
        logger.info(f"Starting ingestion for {args.model}...")
        if args.model == "yield":
            ingest_yield_data()
        elif args.model == "pest":
            ingest_pest_images()
        elif args.model == "satellite":
            ingest_satellite_data()
        elif args.model == "reco":
            ingest_recommendation_data()
        else:
            logger.error("Invalid model for ingestion")

    elif args.mode == "train":
        logger.info(f"Starting training for {args.model}...")
        if args.model == "yield":
            train_yield_model()
        elif args.model == "pest":
            train_pest_model()
        elif args.model == "reco":
            train_reco_model()
        else:
            logger.error("Invalid model for training")

    elif args.mode == "evaluate":
        evaluate_all_models()

    else:
        logger.info("Welcome to Krishivue AI. Use --help for more info.")

if __name__ == "__main__":
    main()
