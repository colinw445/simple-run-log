# main.py
# The run tracker. This is the file you run.
# It shows a menu and calls the functions in runs.py to do the real work.

from datetime import datetime
import math

import runs


def split_pace(pace):
    # turn a pace like 8.8 into 8 minutes and 48 seconds
    minutes = int(pace)
    seconds = round((pace - minutes) * 60)
    # rounding can push it to 60, so carry it into the minutes
    if seconds == 60:
        minutes = minutes + 1
        seconds = 0
    return minutes, seconds


def show_number(text):
    # 31.0 should print as 31, but 30.5 has to stay 30.5
    value = float(text)
    if value == int(value):
        return str(int(value))
    return str(round(value, 2))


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

    # nan and inf are floats, so they get past the check above
    if not math.isfinite(distance) or not math.isfinite(minutes):
        print("bad number, try again")
        return

    if distance <= 0:
        print("distance must be more than 0")
        return

    if minutes <= 0:
        print("time must be more than 0")
        return

    # minutes divided by miles gives pace, so a smaller pace is faster
    pace = minutes / distance
    runs.save_run(day, distance, minutes, pace)

    pace_minutes, pace_seconds = split_pace(pace)
    if pace_seconds == 1:
        print("Saved. Your pace was", pace_minutes, "minutes and 1 second per mile.")
    else:
        print(
            "Saved. Your pace was", pace_minutes, "minutes and",
            pace_seconds, "seconds per mile.",
        )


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
        print(row[0], "  ", show_number(row[1]), "mi   ",
              show_number(row[2]), "min   ", str(pace_minutes) + ":" + seconds_text)


def show_weekly():
    total = runs.weekly_total()
    goal = runs.get_goal()

    print("Miles in the last 7 days:", show_number(str(round(total, 2))))

    if goal > 0:
        print("Your weekly goal is", show_number(str(goal)), "miles.")
        if total >= goal:
            print("Nice, you hit your goal!")
        else:
            print("You still need", show_number(str(round(goal - total, 2))), "miles.")
    else:
        print("You haven't set a weekly goal yet.")


def set_goal():
    try:
        miles = float(input("Weekly goal in miles: "))
    except ValueError:
        print("not a number")
        return
    if not math.isfinite(miles):
        print("bad number")
        return
    if miles <= 0:
        print("the goal has to be more than 0")
        return
    runs.save_goal(miles)
    print("Goal saved.")


def main():
    print("Welcome to the run tracker!")

    while True:
        try:
            print()
            print("1. Log a run")
            print("2. Show past runs")
            print("3. Weekly total and goal")
            print("4. Set weekly goal")
            print("5. Quit")

            choice = input("Pick an option: ").strip()

            if choice == "1":
                log_run()
            elif choice == "2":
                show_runs()
            elif choice == "3":
                show_weekly()
            elif choice == "4":
                set_goal()
            elif choice == "5":
                break
            else:
                print("pick 1 to 5")
        # ctrl+d and ctrl+c should exit instead of dumping a traceback
        except (EOFError, KeyboardInterrupt):
            print()
            break


if __name__ == "__main__":
    main()
