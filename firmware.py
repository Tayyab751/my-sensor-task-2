import csv
import time

with open("practice-data.csv") as f:
    states = {}

    for row in csv.DictReader(f):
        sensor = row["sensor"]

        try:
            state = "ALARM" if float(row["value"]) > float(row["threshold"]) else "NORMAL"
        except ValueError:
            state = "FAULT"

        old = states.get(sensor, "START")

        print(row["sample_id"], sensor, row["value"], old, "->", state)

        states[sensor] = state

        time.sleep(0.2)