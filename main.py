# main.py
# The run tracker. This is the file you run.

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
    distance = float(input("Distance in miles: "))
    minutes = float(input("Time in minutes: "))

    # minutes divided by miles gives pace, so a smaller pace is faster
    pace = minutes / distance
    runs.save_run(day, distance, minutes, pace)

    pace_minutes, pace_seconds = split_pace(pace)
    if pace_seconds == 1:
        print("Saved. Your pace was", pace_minutes, "minutes and 1 second per mile.")
    else:
        print("Saved. Your pace was", pace_minutes, "minutes and", pace_seconds, "seconds per mile.")


def main():
    print("Welcome to the run tracker!")

    while True:
        print()
        print("1. Log a run")
        print("2. Quit")

        choice = input("Pick an option: ").strip()

        if choice == "1":
            log_run()
        elif choice == "2":
            break
        else:
            print("pick 1 or 2")


if __name__ == "__main__":
    main()
