# Lahore Air Quality & Weather ETL + EDA Pipeline
Hourly weather and air quality data for Lahore from Open-Meteo APIs, cleaned with pandas, validated with Pydantic, saved to CSV and SQLite, and analysed with EDA charts. The Streamlit app shows live weather and air quality.

## How to run
```
pip install -r requirements.txt
python Extract.py
python extract_air_quality.py
python transform.py
python transform_air_quality.py
python validate.py
python validate_air_quality.py
python load.py
python ccombined_analysis.py
python analysis.py
python combined_graphs.py
python eda_pm25.py
python -m streamlit run app2.py
```