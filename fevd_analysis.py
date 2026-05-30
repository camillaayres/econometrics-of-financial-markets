"""
fevd_analysis.py
----------------
Forecast Error Variance Decomposition (FEVD) for the VAR(5) model estimated in Q1.

Inputs
------
market_data_2000_2025_CLOSE.csv : CSV file with columns:
    sp500_logret, corp_oas_pct, brent_logret, ust10y_dy, gbpusd_logret
    (daily data, 2000-2025, pre-transformed to stationary series)

Outputs
-------
One Excel file per variable in the Cholesky ordering, saved to the working directory.
Files: FEVD_sp500_logret.xlsx, FEVD_corp_oas_pct.xlsx, FEVD_brent_logret.xlsx,
       FEVD_ust10y_dy.xlsx, FEVD_gbpusd_logret.xlsx

Notes
-----
Cholesky ordering: sp500_logret -> corp_oas_pct -> brent_logret -> ust10y_dy -> gbpusd_logret
This ordering assumes equity markets respond fastest to new information.
The VAR(5) lag length was selected by AIC and Hannan-Quinn criteria.

Requirements: statsmodels, pandas, openpyxl
"""

from statsmodels.tsa.api import VAR
import pandas as pd

# Load data -- update path to match your local file location
df = pd.read_csv('market_data_2000_2025_CLOSE.csv')

# Select variables in Cholesky ordering (must match report)
cholesky_order = ['sp500_logret', 'corp_oas_pct', 'brent_logret',
                  'ust10y_dy', 'gbpusd_logret']
data = df[cholesky_order].dropna()

print(f"Sample size: {len(data)} observations")

# Estimate VAR(5)
model = VAR(data)
results = model.fit(5)
print(results.summary())

# Compute FEVD over 20 periods
fevd = results.fevd(20)
print(fevd.summary())

# Print key horizons: 1, 5, 10, 20
horizons = [0, 4, 9, 19]
for i, var_name in enumerate(data.columns):
    print(f"\nFEVD for {var_name} at horizons 1, 5, 10, 20:")
    print(pd.DataFrame(fevd.decomp[i, :, :],
          columns=data.columns).iloc[horizons].round(4))

# Export each variable's FEVD to Excel
for i, var_name in enumerate(data.columns):
    table = pd.DataFrame(
        fevd.decomp[i, :, :],
        columns=data.columns,
        index=range(1, 21)
    )
    output_path = f'FEVD_{var_name}.xlsx'
    table.to_excel(output_path)
    print(f"Saved: {output_path}")

print("\nAll FEVD files saved.")
