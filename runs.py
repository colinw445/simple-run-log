# runs.py
# This file handles saving and loading runs, plus the weekly total and goal.

import csv
from datetime import datetime, date
from pathlib import Path

FILE_NAME = "runs.csv"
GOAL_FILE = "goal.txt"
HEADER = ["date", "distance", "minutes", "pace"]


def get_runs():
    # If the file isn't there yet, return an empty list so the rest still works.
    runs = []
    path = Path(FILE_NAME)
    if not path.exists():
        return runs

    with open(path, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            # skip the header, and anything else that isn't a full run row
            if row == HEADER:
                continue
            # also skip rows someone typed into the file by hand with a bad number
            if len(row) == 4 and all_numbers(row):
                runs.append(row)
    return runs


def all_numbers(row):
    # distance, minutes and pace all have to be numbers we can work with
    try:
        float(row[1])
        float(row[2])
        float(row[3])
    except ValueError:
        return False
    return True


def save_run(day, distance, minutes, pace):
    # A missing file needs the header, and so does one that got made but is
    # still empty, otherwise the first run ends up sitting where the header goes.
    path = Path(FILE_NAME)
    needs_header = not path.exists() or path.stat().st_size == 0

    with open(path, "a", newline="") as file:
        writer = csv.writer(file)
        if needs_header:
            writer.writerow(HEADER)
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


def get_goal():
    # The weekly goal is just a number saved in a text file.
    path = Path(GOAL_FILE)
    if not path.exists():
        return 0.0
    text = path.read_text().strip()
    if text == "":
        return 0.0
    # if someone typed into goal.txt by hand it might not be a number
    try:
        return float(text)
    except ValueError:
        return 0.0


def save_goal(miles):
    Path(GOAL_FILE).write_text(str(miles))