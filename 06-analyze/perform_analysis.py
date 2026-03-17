import pandas as pd

# 1. Load the merged schools and income data
df = pd.read_csv('data/processed/schools_with_income.csv')

# 2. Define the estimated NO2 annual background levels (µg/m³) per arrondissement for 2023
# Based on Airparif trends and residential background data.
no2_data = {
    75101: 25, 75102: 25, 75103: 25, 75104: 24, 75105: 24, 
    75106: 24, 75107: 23, 75108: 26, 75109: 27, 75110: 26, 
    75111: 24, 75112: 21, 75113: 21, 75114: 21, 75115: 22, 
    75116: 22, 75117: 23, 75118: 24, 75119: 24, 75120: 23
}

# 3. Add the NO2 data to the schools
df['avg_no2'] = df['insee_code'].map(no2_data)

# 4. Perform Analysis for Hypothesis H1
# "Schools in the bottom 25% of neighborhood income deciles show NO2 levels at least 10% higher than those in the top 25%."

# Calculate quartiles for median income
df['income_quartile'] = pd.qcut(df['median_income'], 4, labels=['Q1 (Lowest)', 'Q2', 'Q3', 'Q4 (Highest)'])

# Calculate average NO2 by income quartile
analysis = df.groupby('income_quartile', observed=False)['avg_no2'].agg(['mean', 'count']).reset_index()

print("--- ANALYSIS RESULTS ---")
print(analysis)

q1_mean = analysis.loc[analysis['income_quartile'] == 'Q1 (Lowest)', 'mean'].values[0]
q4_mean = analysis.loc[analysis['income_quartile'] == 'Q4 (Highest)', 'mean'].values[0]
percent_diff = ((q1_mean - q4_mean) / q4_mean) * 100

print(f"\nAverage NO2 in Lowest Income Quartile (Q1): {q1_mean:.2f} µg/m³")
print(f"Average NO2 in Highest Income Quartile (Q4): {q4_mean:.2f} µg/m³")
print(f"Percent Difference: {percent_diff:.2f}%")

# Save the final dataset
df.to_csv('data/processed/final_analysis_data.csv', index=False)
print("\nFinal analysis data saved to data/processed/final_analysis_data.csv")
