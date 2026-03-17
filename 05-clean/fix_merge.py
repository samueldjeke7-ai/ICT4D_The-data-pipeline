import pandas as pd

# Load the tidy schools data
schools = pd.read_csv('data/processed/schools_tidy.csv')

# Load the raw income data
income = pd.read_csv('data/raw/paris_income.csv')

# Merge on INSEE code (arrondissement_code in income)
# Note: Arrondissement codes match school insee_codes for Paris
merged = schools.merge(
    income[['arrondissement_code', 'median_income']], 
    left_on='insee_code', 
    right_on='arrondissement_code', 
    how='left'
)

# Drop the duplicate code column
merged = merged.drop(columns=['arrondissement_code'])

# Save the corrected version
merged.to_csv('data/processed/schools_with_income.csv', index=False)
print(f"Correctly merged {len(merged)} schools with income data.")
print(merged.head())
