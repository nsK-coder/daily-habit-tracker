# Daily Habit Tracker

A small Python tracker for my 8 daily non-negotiables. One quick check-in a
day, and the tracker tells me my score, my streaks, and whether I am about to
break the one rule that matters.

## The 8 habits

1. Move your body
2. Eat on time
3. Meditate 5 minutes
4. Read 10 pages
5. Complete deep work
6. Stop doom scrolling
7. Practise consistent skincare
8. Spend mindfully

## The rule

**Never skip two days in a row.** Missing one day is a warning. Missing the
same habit two days in a row means the rule is broken — and the tracker says
so plainly.

## How to use it

You need Python 3. No extra libraries — only the standard library
(`csv`, `datetime`, `json`).

```bash
python track.py checkin   # answer y/n for each habit today
python track.py today     # today's score + warnings
python track.py week      # last 7 days, streaks, week score
```

Your answers are saved in `tracker.csv`. The habits live in `habits.json`,
so you can change the list there.

## Worked example

Check in for today:

```text
$ python track.py checkin
Check-in for 2026-12-04 — answer y or n for each habit.

Move your body (y/n): y
Eat on time (y/n): y
Meditate 5 minutes (y/n): y
Read 10 pages (y/n): y
Complete deep work (y/n): y
Stop doom scrolling (y/n): y
Practise consistent skincare (y/n): n
Spend mindfully (y/n): n

Saved. Today: 6/8 done.
```

See today — with the warnings (from a week of sample data):

```text
$ python track.py today
Today (2026-12-04): 6/8 done
Done: Move your body, Eat on time, Meditate 5 minutes, Read 10 pages,
Complete deep work, Stop doom scrolling
Missed: Practise consistent skincare, Spend mindfully
WARNING: Practise consistent skincare — missed yesterday. Do it today,
or the rule breaks.
RULE BROKEN: Spend mindfully — missed two days in a row.
```

See the week:

```text
$ python track.py week
Last 7 days: 2026-11-28 to 2026-12-04
Move your body: 7/7  (streak 7)
Eat on time: 7/7  (streak 7)
Meditate 5 minutes: 6/7  (streak 3)
Read 10 pages: 5/7  (streak 5)
Complete deep work: 6/7  (streak 2)
Stop doom scrolling: 7/7  (streak 7)
Practise consistent skincare: 5/7  (streak 0)
Spend mindfully: 4/7  (streak 0)
Week score: 47/56
```

## Files

- `track.py` — the tracker (three commands: `checkin`, `today`, `week`)
- `habits.json` — the 8 habits
- `tracker.csv` — your daily answers (`date,habit,done`)
- `LICENSE` — MIT
