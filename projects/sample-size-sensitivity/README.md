# How much does sample size affect shootout win rates?

Of 222 teams in the [shootout table](../../results/team_summary.csv), 142 appeared five times or fewer. This Python and SQLite analysis shows how much each team's observed win rate moves when a calculation gives some weight to a 50% starting point.

![Average change by sample size and strength](results/shift.svg)

At strength 10, the average absolute change was **27.24 percentage points** for teams with one to five appearances and **6.80 points** for teams with six or more.

Kenya won 10 of 15 shootouts. Giving equal weight to five additional hypothetical wins and five losses makes the calculation 15/25, or **60%**, compared with **66.67%** observed. The recorded match results stay the same.

## Reproduce the analysis

From this directory, run with Python 3.10+ and its standard library:

    python run.py ../../results/team_summary.csv
    python chart.py
    python -m unittest
    python verify.py ../../results/team_summary.csv

The first command writes [team estimates](results/estimates.csv) and [group summaries](results/sensitivity.csv). The chart and verification scripts use the default results folder. Verification checks all four scenarios against exact fractional weights and independently recomputes the group means.

See the [method and assumptions](METHODS.md) and [SQL aggregation](sensitivity.sql). The four settings illustrate sensitivity to sample size, not predictions of future shootouts.
