# Forecasting & Model Evaluation Pipeline

This folder documents the comparative forecasting workflows and statistical evaluation methodologies implemented during the internship. It evaluates classical statistical methods against deep learning networks for wind speed prediction and validates results using rigorous statistical tests.

## Notebooks Overview

### 1. `arima_vs_lstm_forecasting.ipynb`
* **Objective**: Comparative analysis of ARIMA and LSTM neural networks for short-term wind speed forecasting.
* **Pipeline Steps**:
  1. **EDA**: Stationary checks, ACF/PACF analysis.
  2. **Train/Validation/Test Split**: Sequential splitting to preserve time-series dependency.
  3. **ARIMA Modeling**: Parameter identification and residuals checking.
  4. **LSTM Neural Network**: Architecture design, hyperparameter configuration, and network training.
  5. **Model Evaluation**: Calculation of standard metrics:
     - Mean Absolute Error (MAE)
     - Root Mean Squared Error (RMSE)
     - Mean Absolute Percentage Error (MAPE)
  6. **Statistical Inference**:
     - **Diebold-Mariano (DM) Test**: Evaluating whether the difference in prediction accuracy between ARIMA and LSTM is statistically significant.
     - **One-Way ANOVA Test**: Testing for statistically significant variance between the model residuals.

### 2. `dual_arima_pipeline.ipynb`
* **Objective**: Implementation of a dual ARIMA and Seasonal ARIMA (SARIMA) forecasting pipeline.
* **Pipeline Steps**:
  1. **Stationary Diagnostics**: Augmented Dickey-Fuller (ADF) tests.
  2. **Model Selection**: Comparative grid-search based on AIC/BIC scores.
  3. **Evaluation & Residual Analysis**: Ljung-Box test for residual independence.

---

## Key Methodologies

### 1. LSTM Architecture & Hyperparameters
- Layer structure: Input -> LSTM -> Dense -> Output.
- Configured with dropout regularization to prevent overfitting during historical simulations.

### 2. Diebold–Mariano (DM) Test
Used to compare the predictive accuracy of two forecast models. Given forecast errors $e_1, e_2$, we define the loss differential:
$$d_t = L(e_{1,t}) - L(e_{2,t})$$
The DM test checks if the mean of $d_t$ is significantly different from zero, confirming whether one model statistically outperforms the other.

### 3. One-Way ANOVA Test
Applied to compare the mean residual errors across model runs to determine if the variances in prediction errors across different modeling choices are statistically distinct.

## How to Run

Install requirements:
```bash
pip install -r requirements.txt
```

Launch the Jupyter environment to execute the forecasting pipelines:
```bash
jupyter notebook notebooks/arima_vs_lstm_forecasting.ipynb
jupyter notebook notebooks/dual_arima_pipeline.ipynb
```
