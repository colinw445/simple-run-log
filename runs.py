# runs.py
# This file handles saving and loading runs, plus the weekly total.

import csv
from datetime import datetime, date
from pathlib import Path

FILE_NAME = "runs.csv"


def get_runs():
    # If the file isn't there yet, return an empty list so the rest still works.
    runs = []
    # print("loading", FILE_NAME)
    path = Path(FILE_NAME)
    if not path.exists():
        return runs

    with open(path, "r", newline="") as file:
        reader = csv.reader(file)
        first_row = True
        for row in reader:
            # the very first row is the header, so skip it
            if first_row:
                first_row = False
                continue
            # skip anything that doesn't look like a full run row
            if len(row) == 4:
                runs.append(row)
    return runs


def save_run(day, distance, minutes, pace):
    # The header only goes in once, when the file is brand new.
    path = Path(FILE_NAME)
    brand_new = not path.exists()

    with open(path, "a", newline="") as file:
        writer = csv.writer(file)
        if brand_new:
            writer.writerow(["date", "distance", "minutes", "pace"])
        # round the numbers so the file stays easy to read
        writer.writerow([day, round(distance, 2), round(minutes, 2), round(pace, 3)])


def weekly_total():
    # Add up the miles run in the last 7 days.
    today = date.today()
    total = 0.0

    for row in get_runs():
        try:
            the_date = datetime.strptime(row[0], "%Y-%m-%d").date()
        except ValueError:
            # bad date in the file, just leave this row out
            continue
        # how many days ago was this run?
        days_ago = (today - the_date).days
        if 0 <= days_ago < 7:
            total = total + float(row[1])

    return total