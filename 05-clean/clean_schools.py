import pandas as pd

# Load the raw data
raw_schools = pd.read_csv('data/raw/paris_schools.csv', sep=';')

# 1. Tidying: Filter for the most recent year (2022-2023)
# Note: Some rows have empty 'Année scolaire' but indicate it in the first column
cleaned = raw_schools[raw_schools['Année scolaire'] == '2022-2023'].copy()

# 2. Tidying: Split geo_point_2d into Latitude and Longitude
cleaned[['latitude', 'longitude']] = cleaned['geo_point_2d'].str.split(',', expand=True).astype(float)

# 3. Tidying: Select and rename columns for our Horizon Table
cleaned = cleaned[[
    'Libellé établissement', 
    'Code INSEE', 
    'latitude', 
    'longitude'
]].rename(columns={
    'Libellé établissement': 'school_name',
    'Code INSEE': 'insee_code'
})

# Save the tidy version
cleaned.to_csv('data/processed/schools_tidy.csv', index=False)
print(f"Tidied {len(cleaned)} schools. Saved to data/processed/schools_tidy.csv")
