# Step 2: Find

## Data Sources Identified

| Dataset | Provider | Format | URL |
|---------|----------|--------|-----|
| Primary Schools | Ville de Paris | CSV/JSON | [Link](https://opendata.paris.fr/explore/dataset/etablissements-scolaires-ecoles-elementaires/) |
| NO2 Air Quality | Airparif | API/CSV | [Link](https://data-airparif-asso.opendata.arcgis.com/) |
| Median Income (IRIS) | INSEE | Excel/CSV | [Link](https://www.insee.fr/fr/statistiques/8202119) |
| IRIS Boundaries | IGN | Shapefile/GeoJSON | [Link](https://geoservices.ign.fr/adminexpress) |

## Retrieval Strategy
1. **Schools**: Direct download of CSV.
2. **Income**: Download Excel, filter for Paris (Dept 75).
3. **Air Quality**: Use Python to fetch the last 12 months of daily NO2 averages from the Airparif ArcGIS portal.
4. **Geo**: Download IRIS GeoJSON to perform a spatial join between schools and income/pollution zones.
