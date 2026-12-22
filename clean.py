# Reads the Bicing CSV and saves it in a SQLite database
# python clean.py data/2026_11_Novembre_BicingNou_ESTACIONS.csv

import sqlite3
import sys
import pandas as pd

file = sys.argv[1]

columns = ["station_id", "last_updated", "last_reported", "status", "num_bikes_available",
           "num_bikes_available_types.mechanical", "num_bikes_available_types.ebike",
           "num_docks_available"]

data = pd.read_csv(file, usecols=columns)

data = data.rename(columns={
    "num_bikes_available": "bikes",
    "num_bikes_available_types.mechanical": "mechanical",
    "num_bikes_available_types.ebike": "electric",
    "num_docks_available": "docks"
})

data = data.drop_duplicates()

# last_updated is in seconds and in UTC
date = pd.to_datetime(data["last_updated"], unit="s", utc=True)
date = date.dt.tz_convert("Europe/Madrid")
data["day"] = date.dt.strftime("%Y-%m-%d")
data["hour"] = date.dt.hour

data = data.sort_values(["station_id", "last_updated"])

db = sqlite3.connect("bicing.db")
data.to_sql("readings", db, if_exists="replace", index=False)
db.close()

print("Readings:", len(data))
print("Stations:", data["station_id"].nunique())
