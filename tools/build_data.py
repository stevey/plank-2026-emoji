"""Merge the Slack custom-emoji export with emoji.json and rebuild emoji-data.js.

Usage: python3 tools/build_data.py /path/to/custom-list.txt

The export is Slack's copy/paste of the custom emoji admin page:
    name / :name: / "Month Dth[, YYYY]" / uploader, separated by blank lines.
A date with no year is in the current year.

This adds `by` (uploader) to every 2026 emoji in emoji.json and writes a
small all-time summary (per-year counts, per-person first upload) to
emoji-data.js as window.EMOJI_HISTORY. The raw export is not committed.
"""
import json, re, sys
from collections import Counter, defaultdict
from datetime import date

YEAR = 2026
MON = {m: i + 1 for i, m in enumerate('January February March April May June July August September October November December'.split())}
DATE = re.compile(r'^([A-Z][a-z]+) (\d{1,2})(?:st|nd|rd|th)(?:, (\d{4}))?$')

def parse(path):
    rows = [l.strip() for l in open(path, encoding='utf-8') if l.strip()]
    recs, i = [], 0
    while i < len(rows):
        n = rows[i]
        if i + 3 < len(rows) and rows[i + 1] == f':{n}:' and DATE.match(rows[i + 2]):
            m = DATE.match(rows[i + 2])
            d = date(int(m.group(3) or YEAR), MON[m.group(1)], int(m.group(2)))
            recs.append({'name': n, 'date': d.isoformat(), 'by': rows[i + 3]})
            i += 4
        else:
            raise SystemExit(f'Could not parse record at "{n}"')
    return recs

def main(path):
    recs = parse(path)
    byname = {r['name']: r for r in recs}
    data = json.load(open('emoji.json'))
    missing = [e['name'] for e in data if e['file'] and e['name'] not in byname]
    if missing:
        print('warning: on page but not in export:', missing)
    for e in data:
        e['by'] = byname.get(e['name'], {}).get('by')
    ours = {e['name'] for e in data}
    extra = [r['name'] for r in recs if r['date'].startswith(str(YEAR)) and r['name'] not in ours]
    if extra:
        print('warning: in export for', YEAR, 'but not in emoji.json (add them first):', extra)

    first = {}
    for r in sorted(recs, key=lambda r: r['date']):
        first.setdefault(r['by'], r['date'])
    history = {
        'total': len(recs),
        'byYear': dict(sorted(Counter(r['date'][:4] for r in recs).items())),
        'firstUpload': first,
        'allTimeBy': dict(Counter(r['by'] for r in recs).most_common()),
        'asOf': max(r['date'] for r in recs),
    }
    json.dump(data, open('emoji.json', 'w'), indent=1)
    with open('emoji-data.js', 'w') as f:
        f.write('window.EMOJI = ' + json.dumps(data) + ';\n')
        f.write('window.EMOJI_HISTORY = ' + json.dumps(history) + ';\n')
    print(f"{len(recs)} emoji all-time, {history['byYear'].get(str(YEAR))} in {YEAR}, as of {history['asOf']}")

if __name__ == '__main__':
    main(sys.argv[1])
