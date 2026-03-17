# Step 1: Define

## Theme
Air Quality and School Equity in Paris.

## Research Question
"Are primary schools located in lower-income areas of Paris exposed to higher levels of NO2 (Nitrogen Dioxide) pollution compared to those in wealthier areas?"

## Hypotheses
- **H1**: Schools in the bottom 25% of neighborhood income deciles show NO2 levels at least 10% higher than those in the top 25%.
- **H2**: There is a positive correlation between neighborhood median income and the distance to the nearest official air quality sensor.

## Horizon Table Design
The final dataset should look like this:

| School_Name | School_ID | Neighborhood (IRIS) | Median_Income (EUR) | Avg_NO2 (µg/m³) | Income_Quartile |
|-------------|-----------|--------------------|-------------------|---------------|-----------------|
| Text        | ID (Code) | Code/Name          | Number            | Number        | Categorical     |
