# Draws the two charts of the README

import sqlite3
import matplotlib.pyplot as plt

db = sqlite3.connect("bicing.db")

# % of stations without bikes, by hour
weekdays = [0] * 24
weekends = [0] * 24

rows = db.execute("""
    SELECT hour, strftime('%w', day) IN ('0', '6') AS weekend, 100.0 * SUM(bikes = 0) / COUNT(*)
    FROM readings
    WHERE status = 'IN_SERVICE'
    GROUP BY hour, weekend
""")
for hour, weekend, empty in rows:
    if weekend:
        weekends[hour] = empty
    else:
        weekdays[hour] = empty

plt.figure(figsize=(8, 4))
plt.plot(range(24), weekdays, label="Weekdays")
plt.plot(range(24), weekends, label="Weekends")
plt.title("Stations with no bikes")
plt.xlabel("Hour")
plt.ylabel("% of stations")
plt.ylim(bottom=0)
plt.xticks(range(0, 24, 2))
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.savefig("img/empty_by_hour.png", dpi=130, bbox_inches="tight")

# stations with more hours of wrong data (there is a reading every 5 minutes)
stations = []
hours = []

rows = db.execute("""
    SELECT station_id, COUNT(*) * 5 / 60.0 AS hours
    FROM readings
    WHERE status = 'IN_SERVICE'
      AND (last_updated - last_reported > 3600 OR (bikes = 0 AND docks = 0))
    GROUP BY station_id
    ORDER BY hours DESC
    LIMIT 10
""")
for station, total in rows:
    stations.append(str(station))
    hours.append(total)

plt.figure(figsize=(8, 4))
plt.bar(stations, hours)
plt.title("Stations with more wrong data in November")
plt.xlabel("Station")
plt.ylabel("Hours")
plt.savefig("img/worst_stations.png", dpi=130, bbox_inches="tight")

db.close()
