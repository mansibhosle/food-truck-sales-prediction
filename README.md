# Smart Food Truck Sales & Location Prediction

> Reconstructed portfolio demonstration using synthetic data; not the original implementation or a reproduction of resume benchmarks.

## Business problem
Predict sales from weather, event and foot-traffic signals; cluster candidate locations.

## Technology
Python, XGBoost, scikit-learn, pandas, Streamlit, Matplotlib.

## Architecture
```mermaid
flowchart LR
 A[Synthetic inputs] --> B[XGBoost forecasting]
 A --> C[K-Means location clustering]
 B --> D[Holdout results]
 C --> D
 D --> E[Streamlit dashboard]
```

## Run locally
```bash
python -m pip install -r requirements.txt
python run.py
streamlit run app.py
```

## Evaluation
The pipeline reports mean absolute error on a held-out synthetic dataset. Original reported accuracy gains are not independently reproduced.

## Limitations
This is a simplified local demonstration, not a live weather API integration or original benchmark. Location clusters are not evidence of optimal locations.

## Verification and dashboard
[![CI](https://github.com/mansibhosle/food-truck-sales-prediction/actions/workflows/demo.yml/badge.svg)](https://github.com/mansibhosle/food-truck-sales-prediction/actions/workflows/demo.yml)

The Streamlit app initializes synthetic outputs on first launch. For a clean local run, use `python run.py` and `python -m unittest test_demo`. Generated outputs are demonstration results, not original project evidence.
