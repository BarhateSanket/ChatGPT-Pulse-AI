import re,datetime as d,csv,json,pathlib,collections
import sys
p=pathlib.Path(sys.argv[1]); s=p.read_text(); lines=s.splitlines(); dt=re.compile(r'^\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}$'); indexes=[i for i,l in enumerate(lines) if dt.fullmatch(l.strip())]; print('date markers',len(indexes)); rows=[]; seen=set(); counts=collections.Counter();
for n,i in enumerate(indexes):
 end=indexes[n+1]-1 if n+1<len(indexes) else len(lines); text=[]; helpful=''; date=d.datetime.strptime(lines[i].strip(),'%d %B %Y').date();
 for l in lines[i+1:end]:
  if 'Did you find this helpful?' in l: break
  if re.fullmatch(r'[\d,]+ (?:people|person) found this review helpful',l.strip()): helpful=l.split()[0].replace(',','');break
  if l.strip():text.append(l.strip())
 t='\n'.join(text);key=' '.join(t.casefold().split());
 if not t:counts['empty']+=1;continue
 if not d.date(2026,9,8)<=date<=d.date(2026,12,1):counts['old']+=1;continue
 if key in seen:counts['duplicate']+=1;continue
 seen.add(key);rows.append(dict(review_id=f'C{len(rows)+1:03}',date=str(date),rating='',review_text=t,context_summary='',source_url='https://play.google.com/store/apps/details?id=com.openai.chatgpt',source_type='Google Play (user supplied)',text_status='as supplied; may be truncated',helpful_votes=helpful,source_line=i+2))

# Exclude a copied image-generation instruction, not a product review.
rows=[r for r in rows if not r['review_text'].startswith('Create a high-quality “Makeup Analysis Guide” infographic')]
with open(sys.argv[2] if len(sys.argv)>2 else 'data/reviews.csv','w',encoding='utf8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('Eligible:',len(rows),'exclusions:',counts,'standalone prompt excluded if present')
