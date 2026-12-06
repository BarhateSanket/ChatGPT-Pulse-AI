"""Expand the Groww assignment dataset using public Google Play reviews.

Preserves the original sample; writes a separate candidate CSV. No synthetic
reviews, inferred ratings, author names, or developer replies are added.
Requires an internet-enabled machine and google-play-scraper.
"""
import argparse
import csv
import datetime as dt
import json
import re
import time
from collections import defaultdict, Counter
from pathlib import Path
from google_play_scraper import reviews, Sort

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--end', default='2026-12-01')
p.add_argument('--weeks', type=int, choices=(8, 10, 12), default=12)
p.add_argument('--max', type=int, default=20000, help='Maximum reviews to scan')
p.add_argument('--target', type=int, choices=range(1, 501), default=500, metavar='1..500')
p.add_argument('--base', default='data/reviews.csv')
p.add_argument('--out', default='data/groww_full_reviews.csv')
a = p.parse_args()
end = dt.date.fromisoformat(a.end)
start = end - dt.timedelta(weeks=a.weeks)
app = 'com.nextbillion.groww'
base_url = 'https://play.google.com/store/apps/details?id=' + app
fields = ['review_id','date','rating','review_text','context_summary','source_url','source_type','helpful_votes','source_batch']
def norm(text):
    return ' '.join(text.casefold().split())
def bucket(row):
    date = dt.date.fromisoformat(row['date'])
    return (date - dt.timedelta(days=date.weekday())).isoformat()
base = []
seen = set()
ids = set()
with open(a.base, encoding='utf-8-sig', newline='') as f:
    for row in csv.DictReader(f):
        try:
            d = dt.date.fromisoformat(row['date'])
        except (ValueError, KeyError):
            continue
        text = row.get('review_text','').strip()
        rid = row.get('review_id','')
        if not start <= d <= end or not text or not rid or rid in ids or norm(text) in seen:
            continue
        if app not in row.get('source_url',''):
            raise ValueError('Non-Groww row in original CSV')
        seen.add(norm(text))
        ids.add(rid)
        base.append(row)
if len(base) > a.target:
    raise ValueError('Target must be at least the number of eligible original reviews')
pool = defaultdict(list)
scanned = 0
token = None
error = None
if len(base) < a.target:
    while scanned < a.max:
        try:
            batch, token = reviews(app, lang='en', country='in', sort=Sort.NEWEST,
                                   count=min(200, a.max-scanned), continuation_token=token)
        except Exception as exc:
            error = type(exc).__name__
            break
        if not batch:
            break
        scanned += len(batch)
        dates = []
        for raw in batch:
            d = raw['at'].date()
            dates.append(d)
            text = str(raw.get('content') or '').strip()
            rid = str(raw.get('reviewId') or '')
            if not (start <= d <= end) or not text or not rid or rid in ids or norm(text) in seen:
                continue
            # Do not republish rows with apparent email addresses or phone numbers.
            if re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|\b(?:\+91[- ]?)?[6-9]\d{9}\b', text):
                continue
            score = raw.get('score')
            row = {'review_id':rid,'date':d.isoformat(),
                   'rating':str(score) if isinstance(score,int) and 1<=score<=5 else '',
                   'review_text':text,'context_summary':'',
                   'source_url':base_url+'&reviewId='+rid,
                   'source_type':'Google Play (collected via public review listing)',
                   'helpful_votes':str(raw.get('thumbsUpCount','')),'source_batch':'public-collection'}
            seen.add(norm(text))
            ids.add(rid)
            pool[bucket(row)].append(row)
        if not token or (dates and max(dates) < start):
            break
        time.sleep(0.4)
# Prioritize underrepresented weeks without making a population representativeness claim.
counts = Counter(bucket(row) for row in base)
extra = []
for week in pool:
    pool[week].sort(key=lambda row:(row['date'],row['review_id']))
while len(base)+len(extra)<a.target:
    weeks = [week for week in pool if pool[week]]
    if not weeks:
        break
    week = min(weeks,key=lambda w:(counts[w],w))
    extra.append(pool[week].pop(0))
    counts[week] += 1
if not extra and len(base)<a.target:
    raise SystemExit('No additional eligible reviews obtained. Original sample unchanged. Collector status: '+str(error or 'no new records'))
combined = base + extra
output = Path(a.out)
output.parent.mkdir(parents=True, exist_ok=True)
if output.resolve() == Path(a.base).resolve():
    raise SystemExit('Choose a separate output; never overwrite the original sample')
with output.open('w', encoding='utf-8', newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore')
    writer.writeheader()
    writer.writerows(combined)
report = {'window_start':start.isoformat(),'window_end':end.isoformat(),
          'target':a.target,'original_eligible':len(base),'new_reviews':len(extra),
          'total':len(combined),'scanned':scanned,'collection_error':error,
          'rated':sum(str(row.get('rating','')) in ('1','2','3','4','5') for row in combined),
          'weekly_counts':dict(sorted(counts.items())),
          'representative':False,'source':base_url}
output.with_suffix('.collection.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
