# Bicing data check

Bicing is the bike sharing service of Barcelona. The app says how many bikes there are at each station, and I wanted to know if that number is always right.

I used the open data of November 2026: 4.6 million readings from 547 stations.

## Results

- Only 0.3% of the readings look wrong, so the data is quite good
- 10 stations have 40% of the wrong readings
- At 9 in the morning, on weekdays, almost 18% of the stations are empty
- I thought I would find a lot of broken bikes that nobody takes, but there are very few

![Worst stations](img/worst_stations.png)

![Empty stations](img/empty_by_hour.png)

A reading is wrong if the station is in service but it has not sent data for more than 1 hour, or if it has 0 bikes and 0 docks.

## Files

- `clean.py`: reads the CSV and creates the database
- `checks.py`: looks for strange data
- `plots.py`: draws the charts

## Run

Download a month from [Open Data BCN](https://opendata-ajuntament.barcelona.cat/data/es/dataset/estat-estacions-bicing) and unzip it in a folder called `data`. Then:

```
pip install -r requirements.txt
python clean.py data/2026_11_Novembre_BicingNou_ESTACIONS.csv
python checks.py
python plots.py
```

Data from Ajuntament de Barcelona (CC BY 4.0)
