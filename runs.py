# runs.py
# This file handles saving and loading runs.

import csv

FILE_NAME = "runs.csv"


def get_runs():
    runs = []
    # print("loading", FILE_NAME)
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            runs.append(row)
    return runs


def save_run(day, distance, minutes, pace):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([day, round(distance, 2), round(minutes, 2), round(pace, 3)])