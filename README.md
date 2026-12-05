# 🏠 Real Estate Price Predictor

A Flask web app that estimates a house's **price per unit area** from its location and neighbourhood features, using a Random Forest regression model.

## Features

- Web form for six property features
- Instant price estimate from a trained **Random Forest Regressor**
- Clear error messages for missing or non-numeric input

## Dataset

The model is trained on the **Real Estate Valuation** dataset (UCI Machine Learning Repository), which records house sales in Sindian District, New Taipei City, Taiwan. The data file is included: `Real_Estate_app/Real estate valuation data set.xlsx`.

| Input | Meaning |
|---|---|
| Transaction date | Date of sale as a decimal year, e.g. `2013.25` |
| House age | Age of the house in years |
| Distance to MRT | Distance to the nearest MRT (metro) station, in metres |
| Convenience stores | Number of convenience stores within walking distance |
| Latitude, Longitude | Location of the house |

**Output:** house price per unit area. In the source data this is in units of 10,000 New Taiwan Dollars per ping (1 ping ≈ 3.3 m²).

## Tech stack

Python · Flask · scikit-learn · NumPy · HTML/CSS

## Project structure

```
Real_Estate_app/
├── app.py                              Flask app and /predict route
├── real_estate_model.pkl               trained Random Forest model
├── Real estate valuation data set.xlsx training data
└── templates/
    └── index.html                      input form and result
```

## Getting started

```bash
git clone https://github.com/JinxWycman/Real-Estate-Prediction-Model.git
cd Real-Estate-Prediction-Model/Real_Estate_app

python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install flask numpy scikit-learn==1.2.2

python app.py
```

Open http://127.0.0.1:5000 and fill in the form.

**Example input:** date `2013.5`, age `13.3`, MRT distance `561.98`, stores `5`, latitude `24.98746`, longitude `121.54391`.

> The model was saved with scikit-learn 1.2.2. Installing the same version avoids unpickling errors.

## Author

[JinxWycman](https://github.com/JinxWycman)
