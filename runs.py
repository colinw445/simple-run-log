# runs.py
# This file handles saving runs to the csv file.

import csv

FILE_NAME = "runs.csv"


def save_run(day, distance, minutes, pace):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([day, round(distance, 2), round(minutes, 2), round(pace, 3)])