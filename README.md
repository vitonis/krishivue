# Krishivue AI

Krishivue is an integrated agriculture AI system providing crop yield prediction, pest/disease detection, NDVI-based health monitoring, and water/fertilizer recommendations.

## Project Structure

- `data/`: Raw, interim, and processed datasets.
- `models/`: Trained model binaries and performance metrics.
- `config/`: Configuration files for paths and model parameters.
- `src/`: Source code for the ML pipeline.
    - `data/`: Ingestion scripts.
    - `features/`: Feature engineering and transformations.
    - `training/`: Model training scripts.
    - `inference/`: Prediction and detection scripts.
    - `utils/`: Common utilities and helpers.
- `app/`: Web app components (uploads and predictions).
- `tests/`: Unit tests for the system.

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure paths in `config/paths.yaml`.

3. Place your datasets in `data/raw/`.

4. Run the ingestion and training scripts via `main.py`.

## Usage

```bash
python main.py --mode train --model yield
```
