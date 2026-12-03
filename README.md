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

## Original academic project results (resume-reported)

Source: Mansi Bhosle's AI/Data Engineer resume, provided by the project owner. These are historical claims from the original academic work, not measurements produced by the current GitHub demo. They have not been independently reproduced or verified.

| Metric | Original resume-reported result |
|---|---:|
| Forecasting accuracy improvement | 18% |

The original project combined weather, event and demand data using XGBoost, clustered candidate locations with K-Means, ran A/B simulations and presented results in Streamlit. The resume does not specify the accuracy metric, baseline, test split, or whether the gain is relative or absolute; these details remain unverified.

### Metric calculation guide

The historical 18% improvement requires the original baseline score, model score, metric definition, evaluation split and direction of improvement. If it was a relative reduction in a lower-is-better error metric, compute (baseline error − model error) / baseline error × 100. If it was a relative increase in a higher-is-better metric, compute (model score − baseline score) / baseline score × 100. Neither interpretation is confirmed for the original project.

The current demo reports MAE = mean(abs(actual sales − predicted sales)) on its synthetic holdout. Run python run.py and python -m unittest test_demo to create data/results.csv and assets/dashboard-preview.png. The demo is not evidence of the historical 18% improvement or original A/B simulations.

**Evidence needed:** original data, baseline and model predictions on the same holdout, metric definition and A/B simulation records.
