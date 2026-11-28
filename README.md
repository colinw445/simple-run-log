# Run Tracker

A command line program to log your runs and see your progress.

## The Problem

I like to go on runs, but I find it hard to keep track of them, and my progress, and I don't know how to install strava, so i'm making this command line program to keep track of them.

## How It Works

The program shows a menu and saves each run to a CSV file. It will:

- put in the date, distance, and time of a run
- work out your pace
- save the run to a csv
- list your old runs and this week's miles
- set a weekly goal so you know what you are aiming for
- not crash when you type something dumb

![System diagram](cs193.png)

The editable diagram source is in [cs193.drawio](cs193.drawio). The [Eisenhower matrix](eisenhower-matrix.pdf) shows which features are part of the first version.

## Tech Stack

- Python
- datetime, csv, and pathlib
- storing stuff in a csv
- using github as the source control

## Files

- `main.py` is the file you run, it shows the menu
- `runs.py` has the functions for the csv file, the weekly total, and the goal

## Setup

You only need Python 3. Nothing else has to be installed, it uses the standard library.

1. Install Python from [python.org/downloads](https://www.python.org/downloads/) if you don't have it. On Windows, tick "Add python.exe to PATH" in the installer. On mac, `python3` is usually already there.
2. Clone the repo and go into the folder:

```bash
git clone https://github.com/colinw445/simple-run-log
cd simple-run-log
```

3. Run it (see below). On the first run the program makes `runs.csv` and `goal.txt` by itself, so there is nothing to set up by hand.

## Usage

You're just gonna type this inside the directory with the program

```bash
python main.py
```

On Windows you may need `py main.py`, and on mac `python3 main.py`.

### Example run

Here's what it looks like when you set a weekly goal, log a run, and then check your week. The `5` at the end is quit.

```text
Welcome to the run tracker!

1. Log a run
2. Show past runs
3. Weekly total and goal
4. Set weekly goal
5. Quit
Pick an option: 4
Weekly goal in miles: 10
Goal saved.

1. Log a run
2. Show past runs
3. Weekly total and goal
4. Set weekly goal
5. Quit
Pick an option: 1
Date of the run (YYYY-MM-DD): 2026-12-02
Distance in miles: 3.5
Time in minutes: 31
Saved. Your pace was 8 minutes and 51 seconds per mile.

1. Log a run
2. Show past runs
3. Weekly total and goal
4. Set weekly goal
5. Quit
Pick an option: 3
Miles in the last 7 days: 3.5
Your weekly goal is 10 miles.
You still need 6.5 miles.

1. Log a run
2. Show past runs
3. Weekly total and goal
4. Set weekly goal
5. Quit
Pick an option: 5
```

The weekly numbers only count runs from the last 7 days, so a run dated further back than that won't show up in the total. Typing a bad date, a letter where a number goes, or `8` at the menu just prints a message and goes back to the menu.

## Roadmap

First version:

- [x] ask for a run, show the pace, and save it to a csv
- [x] show past runs and weekly totals
- [x] not crash when you type something dumb

Schedule feature (the extra one, on the `weekly-goal` branch before it was merged):

- [x] let the user set a weekly mileage goal

Later:

- [ ] add simple charts for distance and pace
- [ ] add commands to edit or delete an old run

## Author

Colin Wooldridge - [GitHub](https://github.com/colinw445)
