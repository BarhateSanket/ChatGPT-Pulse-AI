"""Collect dated, original public Google Play reviews. Run on a network-enabled computer."""
import argparse, csv, datetime as dt
from google_play_scraper import reviews, Sort
p=argparse.ArgumentParser();p.add_argument('--end',default='2026-12-01');p.add_argument('--weeks',type=int,choices=(8,10,12),default=12);p.add_argument('--max',type=int,default=5000);p.add_argument('--target',type=int,default=300);p.add_argument('--out',default='data/groww_full_reviews.csv');a=p.parse_args()
end=dt.date.fromisoformat(a.end);start=end-dt.timedelta(weeks=a.weeks);token=None;seen=set();rows=[];scanned=0
while scanned<a.max:
    batch,token=reviews('com.nextbillion.groww',lang='en',country='in',sort=Sort.NEWEST,count=min(200,a.max-scanned),continuation_token=token)
    if not batch: break
    scanned+=len(batch)
    for r in batch:
        d=r['at'].date();text=r['content'].strip();rid=r['reviewId']
        if start<=d<=end and text and rid not in seen:
            seen.add(rid);rows.append([rid,d.isoformat(),r['score'],text,'','https://play.google.com/store/apps/details?id=com.nextbillion.groww&reviewId='+rid,'Google Play'])
    if not token or min(r['at'].date() for r in batch)<start:break
# Evenly sample across dates; do not imply population representativeness.
rows.sort(key=lambda r:r[1])
if len(rows)>a.target: rows=[rows[int(i*(len(rows)-1)/max(1,a.target-1))] for i in range(a.target)]
with open(a.out,'w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['review_id','date','rating','review_text','context_summary','source_url','source_type']);w.writerows(rows)
print(f'{len(rows)} reviews saved to {a.out}; {scanned} scanned. Actual sample may not cover entire window if scan cap reached.')
