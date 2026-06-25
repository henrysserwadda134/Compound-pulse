import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Ingest Data using your exact file names and FRED's 'observation_date' column
cpi_df = pd.read_csv('consumer price index.csv', parse_dates=['observation_date'])
treasury_df = pd.read_csv('U.S Treasury Securities.csv', parse_dates=['observation_date'])

# Standardize column headers for a clean merge mapping
cpi_df.columns = ['Date', 'Inflation_Rate']
treasury_df.columns = ['Date', 'Nominal_Yield']

# 2. Merge and Align Timestamps
merged_df = pd.merge(cpi_df, treasury_df, on='Date', how='inner')
merged_df = merged_df.dropna().reset_index(drop=True)

# 3. Execute Vectorized Math (The Fisher Equation)
merged_df['Nominal_Decimal'] = merged_df['Nominal_Yield'] / 100
merged_df['Inflation_Decimal'] = merged_df['Inflation_Rate'] / 100

merged_df['Net_Real_Return'] = ((1 + merged_df['Nominal_Decimal']) / (1 + merged_df['Inflation_Decimal'])) - 1
merged_df['Net_Real_Return_Pct'] = merged_df['Net_Real_Return'] * 100

# Print verification row for June 2021 to validate against Excel
print("--- Pipeline Verification ---")
print(merged_df[merged_df['Date'] == '2021-06-01'])

# 4. Data Visualization Pipeline
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 6))

# Plot Net Real Return
plt.plot(merged_df['Date'], merged_df['Net_Real_Return_Pct'], 
         label='Net Real Return (Purchasing Power)', color='red', linewidth=2)

# Baseline at 0% breakeven
plt.axhline(0, color='black', linestyle='--', linewidth=1.5, label='0% Purchasing Power Breakeven')

# Titles & Scale Formatting
plt.title('The Fixed Income Illusion: Net Real Return vs Inflation (2021-2026)', fontsize=14, fontweight='bold')
plt.xlabel('Timeline', fontsize=12)
plt.ylabel('Real Return (%)', fontsize=12)
plt.legend(loc='upper right')
plt.tight_layout()

# Save output to workspace
plt.savefig('purchasing_power_gap.png', dpi=300)
print("\nSuccess: Data pipeline processed. 'purchasing_power_gap.png' saved.")
