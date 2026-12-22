# Looks for strange data in the database

import sqlite3

db = sqlite3.connect("bicing.db")


def check_status():
    print("Readings of each status:")
    rows = db.execute("SELECT status, COUNT(*) FROM readings GROUP BY status")
    for status, total in rows:
        print("  ", status, total)


def check_total():
    print("Mechanical + electric is not the total:")
    rows = db.execute("""
        SELECT status, COUNT(*)
        FROM readings
        WHERE mechanical + electric <> bikes
        GROUP BY status
    """)
    for status, total in rows:
        print("  ", status, total)


# the station works but has not sent data for more than 1 hour
def check_old_data():
    row = db.execute("""
        SELECT COUNT(*), COUNT(DISTINCT station_id)
        FROM readings
        WHERE status = 'IN_SERVICE' AND last_updated - last_reported > 3600
    """).fetchone()
    print("Old data:", row[0], "readings in", row[1], "stations")


# the station works but says it has 0 bikes and 0 docks
def check_empty():
    row = db.execute("""
        SELECT COUNT(*), COUNT(DISTINCT station_id)
        FROM readings
        WHERE status = 'IN_SERVICE' AND bikes = 0 AND docks = 0
    """).fetchone()
    print("0 bikes and 0 docks:", row[0], "readings in", row[1], "stations")


# 1 or 2 bikes that don't move for 6 hours or more during the day
def check_stuck_bikes():
    rows = db.execute("""
        SELECT station_id, day, last_updated, bikes
        FROM readings
        WHERE status = 'IN_SERVICE' AND hour BETWEEN 7 AND 21
        ORDER BY station_id, last_updated
    """)

    stuck = {}  # station -> days with stuck bikes
    last_station = None
    last_day = None
    last_bikes = None
    start = 0

    for station, day, time, bikes in rows:
        if station != last_station or day != last_day or bikes != last_bikes:
            last_station = station
            last_day = day
            last_bikes = bikes
            start = time

        hours = (time - start) / 3600
        if (bikes == 1 or bikes == 2) and hours >= 6:
            if station not in stuck:
                stuck[station] = set()
            stuck[station].add(day)

    print("Stations with stuck bikes:", len(stuck))
    for station in stuck:
        if len(stuck[station]) > 1:
            print("   station", station, "->", len(stuck[station]), "days")


check_status()
check_total()
check_old_data()
check_empty()
check_stuck_bikes()

db.close()
