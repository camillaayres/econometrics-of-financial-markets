# econometrics-of-financial-markets

**MSc Quantitative Finance — SMM271 Econometrics of Financial Markets**
Bayes Business School, City St George's, University of London
Submitted: March 2026 


---

## Overview

This project applies a suite of multivariate time series and volatility models to daily and high-frequency financial data spanning 2000–2025. The four questions each tackle a distinct econometric problem relevant to quantitative finance and risk management.

The full write-up is in [`main/SMM271_Group1_report.pdf`](main/SMM271_Group1_report.pdf).

---

## Data

Daily data (2000–2025) sourced from Bloomberg Terminal:
- S&P 500 index (log returns and close prices)
- GBP/USD spot rate (log returns and close prices)
- Brent crude oil (log returns and close prices)
- 10-year US Treasury yield (levels and first differences)
- US investment-grade corporate bond OAS spread (percentage points)

High-frequency data (Q4): GBP/USD tick data aggregated to 1, 5, 10, 15, 20, and 30-minute intervals over January–October 2025. Initial data cleaning and aggregation across sampling frequencies was done in Excel; RV, BV, and HAR-RV analysis was then carried out in Python and OxMetrics.

Raw data is not included in this repository due to Bloomberg licence restrictions.

---

## Questions

### Q1 — VAR Modelling and Multivariate Dynamics

A VAR(5) model is estimated on five stationary financial series. Key findings:

- Lag length selected by AIC/HQ (lag 5) over BIC (lag 2), given the large sample (T = 6,531)
- Granger causality tests show oil prices predict equity returns (p = 0.039), equity returns strongly lead GBP/USD (p < 0.001), and Treasury yield changes drive credit spreads (p < 0.001)
- Orthogonalised IRFs (Cholesky ordering: S&P 500, OAS, Brent, 10Y yield, GBP/USD) show a positive equity shock compresses credit spreads persistently and appreciates sterling modestly
- At a 20-step horizon, S&P 500 variance is 99.4% self-driven; OAS spread variance has a 34.6% equity contribution, indicating equity sentiment dominates credit dynamics

**Software:** OxMetrics 9.30 (VAR estimation, IRF, FEVD); Python/statsmodels (FEVD export)

**Outputs:** IRF plots and FEVD results 

---

### Q2 — VECM and Multivariate Cointegration

Johansen cointegration analysis on log S&P 500, 10Y Treasury yield, and corporate OAS (2019–2025).

- ADF tests confirm four I(1) series; OAS is I(0) but retained for long-run modelling given its persistence
- Johansen trace test identifies rank r = 1 (trace statistic 37.64 vs critical value 35.07 at 5%)
- Cointegrating vector normalised on OAS: corporate spreads are the main error-correcting variable (loading coefficient −0.016, t = −5.3)
- ECT peaked at 1.92 on 23 March 2020 (COVID), then mean-reverted as financial conditions normalised
- Out-of-sample forecast comparison: VAR in differences slightly outperforms VECM on RMSE/MAE at 1-step and 20-day horizons; VECM adds value through the interpretable long-run equilibrium

**Software:** OxMetrics 9.30 (Johansen tests, VECM estimation, forecast evaluation)

---

### Q3 — Multivariate Volatility: DCC-GARCH

DCC-GARCH(1,1) estimated for five asset classes: equity (S&P 500), FX (GBP/USD), commodity (Brent), government yield (10Y UST), and corporate spread (OAS).

- Volatility persistence is high across all series (α + β between 0.98 and 0.999)
- DCC persistence a + b = 0.9964, indicating highly persistent time-varying correlations
- Equity–credit spread correlation intensifies during stress: −0.319 full sample, −0.339 GFC, −0.397 COVID
- CCC and DCC produce near-identical average correlations but DCC captures crisis-driven shifts that CCC misses
- Portfolio VaR (equal weights, 95% and 99%) spikes sharply in 2008–09 and 2020; CCC occasionally over- or underestimates VaR when correlations shift rapidly

**Software:** OxMetrics G@RCH 9.0

**Outputs:** Correlation plots and VaR comparison charts 

---

### Q4 — High-Frequency Data and Realised Measures

GBP/USD 5-minute realised variance analysis over January–October 2025 (202 trading days), with HAR-RV vs GARCH(1,1)-t forecast comparison. Tick data was cleaned and aggregated across six sampling frequencies in Excel before being passed to Python and OxMetrics for modelling.

- Volatility signature plot confirms 5-minute sampling is in the stable region (10% mean RV rise from 30-min to 1-min reflects microstructure noise)
- Mean annualised RV: 7.46%; bipower variation (BV) is 11.5% below RV on average, with an average daily jump share of 8.4%
- Largest jumps correspond to NFP releases, US inauguration (20 Jan), and tariff announcement (2 Apr)
- HAR-RV (Corsi 2009) achieves 33% lower MSE and 30% lower MAE than GARCH(1,1)-t over a 40-day hold-out, with stable coefficients confirmed by a Chow test
- Daily beta is the only significant predictor under HAC standard errors (t = 2.08), consistent with short-sample behaviour

**Software:** Excel (data cleaning and aggregation); Python/statsmodels (RV, BV, HAR-RV); OxMetrics G@RCH (GARCH estimation)

---


## Requirements (Python)

```
pip install -r code/requirements.txt
```

The FEVD script (`main/fevd_analysis.py`) requires the processed daily data CSV as input. Q1–Q3 analysis was conducted in OxMetrics 9.30 and is not reproducible from this repo without the software licence. Q4 GARCH estimation was also done in OxMetrics G@RCH.

---

## Key References

- Andersen, Bollerslev, Diebold, Labys (2003). Modeling and forecasting realized volatility. *Econometrica*, 71(2).
- Barndorff-Nielsen, Shephard (2004). Power and bipower variation with stochastic volatility and jumps. *Journal of Financial Econometrics*, 2(1).
- Corsi (2009). A simple approximate long-memory model of realized volatility. *Journal of Financial Econometrics*, 7(2).
- Engle (2002). Dynamic conditional correlation. *Journal of Business and Economic Statistics*, 20(3).
- Hansen, Lunde (2006). Realized variance and market microstructure noise. *Journal of Business and Economic Statistics*, 24(2).
