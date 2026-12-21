#!/usr/bin/env python3
"""Require matching filenames/frontmatter, one article per day, ordered by Day."""
import datetime as dt
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'Blog' / '_posts'
errors, posts, days, dates = [], [], set(), set()
for path in sorted(root.glob('*.md')):
    match = re.fullmatch(r'(\d{4}-\d{2}-\d{2})-day-(\d+)\.md', path.name)
    if not match:
        errors.append(f'{path.name}: expected YYYY-MM-DD-day-N.md')
        continue
    filename_date, day = match[1], int(match[2])
    parts = path.read_text().split('---', 2)
    date = re.search(r'^date:\s*(\d{4}-\d{2}-\d{2})(?:\s+\d{2}:\d{2}:\d{2}\s+[+-]\d{4})?\s*$', parts[1] if len(parts) == 3 else '', re.M)
    try:
        dt.date.fromisoformat(filename_date)
    except ValueError:
        errors.append(f'{path.name}: invalid date')
    if not date or date[1] != filename_date:
        errors.append(f'{path.name}: filename and frontmatter date differ')
    if day in days:
        errors.append(f'{path.name}: duplicate Day {day}')
    if filename_date in dates:
        errors.append(f'{path.name}: more than one article on {filename_date}')
    days.add(day)
    dates.add(filename_date)
    posts.append((day, filename_date))
for previous, current in zip(sorted(posts), sorted(posts)[1:]):
    if previous[1] >= current[1]:
        errors.append(f'Day {current[0]} must be dated after Day {previous[0]}')
if not posts:
    errors.append('No blog posts found')
if errors:
    sys.exit('\n'.join(errors))
print(f'OK: {len(posts)} posts, unique dates, increasing Day order, matching filenames')
