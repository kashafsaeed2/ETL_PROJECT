import pandas as pd
from pydantic import BaseModel, Field, ValidationError
from datetime import datetime

class AirQualityRecord(BaseModel):
    time: datetime
    pm10: float = Field(ge=0)
    pm2_5: float = Field(ge=0)
    carbon_monoxide: float = Field(ge=0)
    nitrogen_dioxide: float = Field(ge=0)
    sulphur_dioxide: float = Field(ge=0)
    ozone: float = Field(ge=0)

if __name__ == "__main__":
    df = pd.read_csv("data/air_quality_cleaned.csv")
    valid, rejected = [], []

    for record in df.to_dict(orient="records"):
        try:
            valid.append(AirQualityRecord(**record).model_dump())
        except ValidationError as error:
            rejected.append({**record, "reason": str(error)})

    pd.DataFrame(valid).to_csv("data/air_quality_validated.csv", index=False)
    pd.DataFrame(rejected).to_csv("data/air_quality_rejected.csv", index=False)

    print("Total:", len(df), "Valid:", len(valid), "Rejected:", len(rejected))