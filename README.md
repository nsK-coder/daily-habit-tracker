# Daily Habit Tracker

A small Python tracker for my daily core habits and my two weekly habits.
One quick check-in a day, and the tracker tells me my score, my streaks,
and whether I am about to break the one rule that matters.

## The 5 daily core habits

1. Meditation: 5-10 min
2. Move your body: 10-20 min
3. Reflection: 10 min
4. Read 10 pages
5. Deep work / study: 1 hr

## The 2 weekly habits

6. Skills practice — target 3 days a week. Start at 30 min, grow to 1 hr,
   then 1 hr 45 min.
7. Sahasranama — target 2 days a week. Weekends, or 2-3 days a week.

## The rules

**The small version counts as done. Tick it and move on.** A 5-minute
meditation counts. A 10-minute walk counts. Do the small version, tick it,
move on.

**Never skip a daily core habit two days in a row.** Missing one day is a
warning. Missing the same core habit two days in a row means the rule is
broken — and the tracker says so plainly. This rule does NOT apply to the
weekly habits: they only need their weekly target.

## How to use it

You need Python 3. No extra libraries — only the standard library
(`csv`, `datetime`, `json`).

```bash
python track.py checkin   # answer y/n for all 7 habits today
python track.py today     # today's core score (out of 5) + weekly progress + warnings
python track.py week      # last 7 days for core habits, this week for weekly habits
```

Your answers are saved in `tracker.csv`. The habits live in `habits.json`,
so you can change the list there.

## Worked example

Check in for today:

```text
$ python track.py checkin
Check-in for 2026-12-05 — answer y or n for each habit.
Remember: the small version counts as done.

Meditation: 5-10 min (y/n): y
Move your body: 10-20 min (y/n): y
Reflection: 10 min (y/n): y
Read 10 pages (y/n): y
Deep work / study: 1 hr (y/n): y
Skills practice (y/n): n
Sahasranama (y/n): y

Saved. Today: 5/5 core done.
Weekly today: Sahasranama
```

See today — with the warnings (from a week of sample data):

```text
$ python track.py today
Today (2026-12-05): 5/5 core done
Done: Meditation: 5-10 min, Move your body: 10-20 min, Reflection: 10 min,
Read 10 pages, Deep work / study: 1 hr
This week:
  Skills practice: 2/3
  Sahasranama: 1/2
WARNING: Reflection: 10 min — missed yesterday. Do it today, or the rule breaks.
RULE BROKEN: Read 10 pages — missed two days in a row.
```

Notice the weekly habits never trigger warnings — Skills practice missed two
days in a row in this sample and still got no warning, because it only needs
its 2/3 for the week.

See the week:

```text
$ python track.py week
Last 7 days: 2026-11-29 to 2026-12-05
Meditation: 5-10 min: 5/7  (streak 2)
Move your body: 10-20 min: 6/7  (streak 6)
Reflection: 10 min: 5/7  (streak 1)
Read 10 pages: 4/7  (streak 1)
Deep work / study: 1 hr: 6/7  (streak 6)
Core score: 26/35
This week (2026-11-30 to 2026-12-05):
  Skills practice: 2/3
  Sahasranama: 1/2
```

## Files

- `track.py` — the tracker (three commands: `checkin`, `today`, `week`)
- `habits.json` — the 7 habits (5 daily core, 2 weekly with targets)
- `tracker.csv` — your daily answers (`date,habit,done`)
- `LICENSE` — MIT
