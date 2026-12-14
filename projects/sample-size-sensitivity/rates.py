"""Compare observed shootout rates with symmetric prior means."""
import csv


def read_teams(stream):
    teams = {}
    for row in csv.DictReader(stream):
        name = row['team'].strip()
        n, w, lost = (int(row[k]) for k in ('appearances', 'wins', 'losses'))
        if not name or name in teams or n <= 0 or min(w, lost) < 0 or w + lost != n:
            raise ValueError(f'Invalid or duplicate team: {name}')
        teams[name] = (w, n)
    if not teams:
        raise ValueError('Empty table')
    return teams


def estimate(w, n, strength):
    if any(type(x) != int for x in (w, n, strength)) or not 0 <= w <= n or n < 1 or strength < 0:
        raise ValueError('Expected valid counts and nonnegative integer strength')
    return (w + strength / 2) / (n + strength)


def compare(teams, strengths=(0, 2, 10, 20)):
    for s in strengths:
        for team, (w, n) in sorted(teams.items()):
            rate = estimate(w, n, s)
            yield dict(team=team, appearances=n, wins=w, strength=s,
                       observed=w/n, adjusted=rate, shift_pp=100*(rate-w/n))
