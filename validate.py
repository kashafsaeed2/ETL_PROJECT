import pandas as pd
from pydantic import BaseModel, Field, ValidationError
from datetime import datetime

class WeatherRecord(BaseModel):
    time: datetime
    temperature_2m: float = Field(ge=-10, le=55)
    relative_humidity_2m: float = Field(ge=0, le=100)
    precipitation: float = Field(ge=0)
    wind_speed_10m: float = Field(ge=0)

if __name__ == "__main__":
    df = pd.read_csv("data/weather_cleaned.csv")
    valid, rejected = [], []

    for record in df.to_dict(orient="records"):
        try:
            valid.append(WeatherRecord(**record).model_dump())
        except ValidationError as error:
            rejected.append({**record, "reason": str(error)})

    pd.DataFrame(valid).to_csv("data/weather_validated.csv", index=False)
    pd.DataFrame(rejected).to_csv("data/weather_rejected.csv", index=False)

    print("Total:", len(df), "Valid:", len(valid), "Rejected:", len(rejected))