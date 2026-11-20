# main.py
# The run tracker. This is the file you run.

from datetime import datetime

import runs


def split_pace(pace):
    # turn a pace like 8.86 into 8 minutes and 51 seconds
    minutes = int(pace)
    seconds = round((pace - minutes) * 60)
    # rounding can push it to 60, so carry it into the minutes
    if seconds == 60:
        minutes = minutes + 1
        seconds = 0
    return minutes, seconds


def log_run():
    day = input("Date of the run (YYYY-MM-DD): ")

    # check the date is in the right shape before saving it
    try:
        datetime.strptime(day, "%Y-%m-%d")
    except ValueError:
        print("bad date, use YYYY-MM-DD")
        return

    try:
        distance = float(input("Distance in miles: "))
        minutes = float(input("Time in minutes: "))
    except ValueError:
        print("not a number, try again")
        return

    if distance <= 0:
        print("distance must be more than 0")
        return

    # minutes divided by miles gives pace, so a smaller pace is faster
    pace = minutes / distance
    runs.save_run(day, distance, minutes, pace)

    pace_minutes, pace_seconds = split_pace(pace)
    if pace_seconds == 1:
        print("Saved. Your pace was", pace_minutes, "minutes and 1 second per mile.")
    else:
        print("Saved. Your pace was", pace_minutes, "minutes and", pace_seconds, "seconds per mile.")


def show_runs():
    all_runs = runs.get_runs()
    if len(all_runs) == 0:
        print("No runs saved yet.")
        return

    print("Date         Distance   Minutes   Pace")
    for row in all_runs:
        pace_minutes, pace_seconds = split_pace(float(row[3]))
        # keep the seconds two digits so the column lines up
        seconds_text = str(pace_seconds)
        if pace_seconds < 10:
            seconds_text = "0" + seconds_text
        print(row[0], "  ", row[1], "mi   ", row[2], "min   ", str(pace_minutes) + ":" + seconds_text)


def show_weekly():
    total = runs.weekly_total()
    print("Miles in the last 7 days:", round(total, 2))


def main():
    print("Welcome to the run tracker!")

    while True:
        print()
        print("1. Log a run")
        print("2. Show past runs")
        print("3. Weekly total")
        print("4. Quit")

        choice = input("Pick an option: ").strip()

        if choice == "1":
            log_run()
        elif choice == "2":
            show_runs()
        elif choice == "3":
            show_weekly()
        elif choice == "4":
            break
        else:
            print("pick 1 to 4")


if __name__ == "__main__":
    main()
