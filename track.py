#!/usr/bin/env python3
"""Daily Habit Tracker — 5 daily core habits + 2 weekly habits.

Commands (run from this folder):
    python track.py checkin   ask yes/no for each habit today and save it
    python track.py today     today's core score (out of 5) + weekly progress + warnings
    python track.py week      last 7 days for core habits, this week for weekly habits

The rules:
  - The small version counts as done. Tick it and move on.
  - Never skip a daily core habit two days in a row. This rule does NOT
    apply to weekly habits — they only need their weekly target.
"""

import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
HABITS_FILE = HERE / "habits.json"
DATA_FILE = HERE / "tracker.csv"


def load_habits():
    with open(HABITS_FILE, encoding="utf-8") as f:
        return json.load(f)["habits"]


def daily_habits(habits):
    return [h for h in habits if h.get("type", "daily") == "daily"]


def weekly_habits(habits):
    return [h for h in habits if h.get("type") == "weekly"]


def load_rows():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_rows(rows):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "habit", "done"])
        writer.writeheader()
        writer.writerows(rows)


def rows_for(rows, day):
    """All saved answers for one day, as {habit_key: 'yes'/'no'}."""
    day = day.isoformat()
    return {r["habit"]: r["done"] for r in rows if r["date"] == day}


def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return "yes"
        if answer in ("n", "no"):
            return "no"
        print("Please answer y or n.")


def streak(rows, habit_key, today):
    """Consecutive days done, ending today (or yesterday if today is not checked in yet)."""
    by_date = {}
    for r in rows:
        if r["habit"] == habit_key:
            by_date[r["date"]] = r["done"]
    day = today
    if by_date.get(day.isoformat()) is None:
        day = today - timedelta(days=1)
    count = 0
    while by_date.get(day.isoformat()) == "yes":
        count += 1
        day -= timedelta(days=1)
    return count


def week_start(today):
    """Monday of the current week."""
    return today - timedelta(days=today.weekday())


def days_in_week_so_far(today):
    """Monday to today, for counting weekly habits against their target."""
    start = week_start(today)
    return [start + timedelta(days=i) for i in range((today - start).days + 1)]


def weekly_count(rows, habit_key, today):
    return sum(
        1 for d in days_in_week_so_far(today)
        if rows_for(rows, d).get(habit_key) == "yes"
    )


def cmd_checkin():
    habits = load_habits()
    core = daily_habits(habits)
    weekly = weekly_habits(habits)
    today = date.today()
    rows = load_rows()
    if rows_for(rows, today):
        print(f"You already checked in for {today}.")
        if ask_yes_no("Redo today?") == "no":
            print("Keeping today's check-in as it is.")
            return
        rows = [r for r in rows if r["date"] != today.isoformat()]
    print(f"Check-in for {today} — answer y or n for each habit.")
    print("Remember: the small version counts as done.\n")
    for habit in habits:
        done = ask_yes_no(habit["name"])
        rows.append({"date": today.isoformat(), "habit": habit["key"], "done": done})
    save_rows(rows)
    done_core = sum(
        1 for r in rows if r["date"] == today.isoformat()
        and r["habit"] in {h["key"] for h in core} and r["done"] == "yes"
    )
    print(f"\nSaved. Today: {done_core}/{len(core)} core done.")
    done_weekly = [h for h in weekly if rows_for(rows, today).get(h["key"]) == "yes"]
    if done_weekly:
        print("Weekly today: " + ", ".join(h["name"] for h in done_weekly))


def cmd_today():
    habits = load_habits()
    core = daily_habits(habits)
    weekly = weekly_habits(habits)
    rows = load_rows()
    today = date.today()
    yesterday = today - timedelta(days=1)
    day_before = today - timedelta(days=2)
    t = rows_for(rows, today)
    y = rows_for(rows, yesterday)
    b = rows_for(rows, day_before)

    if not t:
        print(f"No check-in for today ({today}) yet.")
        print("Run: python track.py checkin")
    else:
        done = [h for h in core if t.get(h["key"]) == "yes"]
        missed = [h for h in core if t.get(h["key"]) == "no"]
        print(f"Today ({today}): {len(done)}/{len(core)} core done")
        if done:
            print("Done: " + ", ".join(h["name"] for h in done))
        if missed:
            print("Missed: " + ", ".join(h["name"] for h in missed))

    # This week's progress on the weekly habits (they don't affect the score).
    if weekly:
        print("This week:")
        for h in weekly:
            count = weekly_count(rows, h["key"], today)
            print(f"  {h['name']}: {count}/{h['target_per_week']}")

    # Warnings from yesterday — the never-twice rule, daily core habits only.
    for h in core:
        key = h["key"]
        if y.get(key) == "no" and b.get(key) == "no":
            print(f"RULE BROKEN: {h['name']} — missed two days in a row.")
        elif y.get(key) == "no":
            print(
                f"WARNING: {h['name']} — missed yesterday. "
                "Do it today, or the rule breaks."
            )


def cmd_week():
    habits = load_habits()
    core = daily_habits(habits)
    weekly = weekly_habits(habits)
    rows = load_rows()
    today = date.today()
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    print(f"Last 7 days: {days[0]} to {days[-1]}")
    total_yes = 0
    for h in core:
        count = sum(
            1 for d in days if rows_for(rows, d).get(h["key"]) == "yes"
        )
        total_yes += count
        s = streak(rows, h["key"], today)
        print(f"{h['name']}: {count}/7  (streak {s})")
    print(f"Core score: {total_yes}/{7 * len(core)}")
    if weekly:
        start = week_start(today)
        print(f"This week ({start} to {today}):")
        for h in weekly:
            count = weekly_count(rows, h["key"], today)
            print(f"  {h['name']}: {count}/{h['target_per_week']}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("checkin", "today", "week"):
        print("Usage: python track.py [checkin|today|week]")
        return
    {"checkin": cmd_checkin, "today": cmd_today, "week": cmd_week}[sys.argv[1]]()


if __name__ == "__main__":
    main()
