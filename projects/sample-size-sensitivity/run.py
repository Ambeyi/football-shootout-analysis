import argparse
import csv
import sqlite3
from pathlib import Path
from rates import compare, read_teams

HERE = Path(__file__).resolve().parent


def summarise(rows):
    with sqlite3.connect(':memory:') as db:
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE estimates (strength INTEGER, appearances INTEGER, shift_pp REAL)')
        db.executemany('INSERT INTO estimates VALUES (:strength,:appearances,:shift_pp)', rows)
        return [dict(row) for row in db.execute((HERE/'sensitivity.sql').read_text())]


def export(path, rows):
    with path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Compare shootout estimates by sample size')
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, default=HERE/'results')
    args = parser.parse_args()
    with args.source.open(encoding='utf-8-sig', newline='') as stream:
        rows = list(compare(read_teams(stream)))
    args.output.mkdir(parents=True, exist_ok=True)
    export(args.output/'estimates.csv', rows)
    export(args.output/'sensitivity.csv', summarise(rows))
