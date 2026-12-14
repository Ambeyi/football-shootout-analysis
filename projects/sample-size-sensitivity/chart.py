"""Draw paired bars for the two appearance groups."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent / 'results'
with (root/'sensitivity.csv').open() as stream:
    rows = list(csv.DictReader(stream))
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 380">',
       '<title>Mean absolute change by prior strength, percentage points</title>',
       '<rect width="720" height="380" fill="#f7fafc"/>',
       '<g font-family="sans-serif" font-size="15" fill="#143247">',
       '<text x="28" y="35" font-size="21">Mean absolute change in percentage points</text>',
       '<text x="28" y="66" fill="#00675e">1–5 appearances</text>',
       '<text x="210" y="66" fill="#884117">6+ appearances</text>']
for i, row in enumerate(rows):
    y = 100 + 70*i
    svg.append(f'<text x="28" y="{y+19}">Strength {int(row["strength"])}</text>')
    for j, (key, colour) in enumerate([('small_shift_pp', '#00675e'), ('larger_shift_pp', '#a55320')]):
        if not row[key]:
            continue
        value = float(row[key])
        width = value * 10
        top = y + 24*j - 10
        svg.append(f'<rect x="145" y="{top}" width="{width}" height="18" fill="{colour}"/>')
        svg.append(f'<text x="{153+width}" y="{top+15}">{value:.2f}</text>')
svg.append('</g></svg>')
(root/'shift.svg').write_text(chr(10).join(svg), encoding='utf-8')
