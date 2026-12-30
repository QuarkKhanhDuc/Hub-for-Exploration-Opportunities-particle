"""Run capture_fetch.py, capture_alias.py then this script. Dependencies: requests pycountry Unidecode rapidfuzz."""
from capture_alias import *
from collections import defaultdict,Counter
from urllib.parse import urlparse
from unidecode import unidecode
from rapidfuzz.fuzz import token_set_ratio
from functools import lru_cache
import re,csv,math
out=root/'source/coverage'
aliases=json.loads((cache/'alias.json').read_bytes())
def norm(s):
 return ' '.join(re.findall('[a-z0-9]+',unidecode(s or '').lower()))
def canonical(t):
 t=re.sub(r'\b(universitat|universita|university|universite|universidade|universidad|universiteit)\b','univ',norm(t))
 return ' '.join(x for x in t.split() if x not in ('the','of','de','di','du'))
def domain(s):
 return (urlparse(s or '').hostname or '').removeprefix('www.')
def code(c):
 return 'CN' if c in ('HK','MO') else c
def calc(a,b):
 x=len(a); y=len(b); m=len(a&b)
 if not m:raise ValueError('zero overlap')
 return [x,y,m,x+y-m,(x+1)*(y+1)/(m+1)-1, (x+1)*(y+1)*(x-m)*(y-m)/((m+1)**2*(m+2))]
def summary(a,b):
 d=calc(a,b)
 return [*d[:4],round(d[4]),round(d[5]**.5)]
def run(f):
 org=defaultdict(list); people=set(); visible=set(); names={}; authors=defaultdict(set)
 for p in sorted((root/'data/fields'/f).glob('*.json')):
  c='XK' if p.stem=='KOS' else pycountry.countries.get(alpha_3=p.stem).alpha_2
  for city in json.loads(p.read_bytes())['cities']:
   for i in city['institutions']:
    org[c].append((canonical(i['name']),{domain(z.get('url')) for z in [i]+i['units']},city.get('coordinates')))
    for u in i['units']:
     for k in ['people','external']:
      for person in u.get('researchers',{}).get(k,[]):
       n=norm(person.get('name'))
       if n:
        people.add(n)
        if person.get('k') not in ('student','tech'):visible.add(n)
 @lru_cache(None)
 def match(i,c,n):
  r=aliases.get(i,{})
  alts={canonical(t) for t in [n]+(r.get('display_name_alternatives') or []) if len(norm(t))>=7}
  ac={norm(t) for t in r.get('display_name_acronyms',[]) if len(norm(t))>=3}
  dom=domain(r.get('homepage_url'))
  g=r.get('geo') or {}
  nearby=False
  if c=='US' and n=='Massachusetts Institute of Technology':ac.add('mit')
  if c=='DE' and n=='Heidelberg University':alts.add('univ heidelberg')
  for t,urls,loc in org[c]:
   if dom and any(url and (('.'+url).endswith('.'+dom) or ('.'+dom).endswith('.'+url)) for url in urls):return 'domain'
   if any(' '+a+' ' in ' '+t+' ' for a in (alts|ac)-{'and','for','the','new','uni','univ','usa','lab','art','air','sea','sun','ice','can','int','geo','esa1','map','one'}):return 'name'
   if any(token_set_ratio(a,t)>=92 for a in alts):return 'similar'
   if loc and g.get('latitude') is not None and g.get('longitude') is not None:
    if math.hypot((loc[0]-g['longitude'])*math.cos(math.radians(loc[1])),loc[1]-g['latitude'])<.25:nearby=True
  if not r or g.get('latitude') is None:return 'unknown'
  return 'near' if nearby else 'far'
 info=defaultdict(list); inst={}; documents=[]
 for y in (2024,2025):
  w=list(papers(f,y))
  documents.append(len(w))
  for wid,aa in w:
   if len(aa)>30:continue
   for a,n,ii in aa:
    if not a or not n or a.endswith('/A9999999999'):continue
    for i,c,orgname in ii:
     if not i or c not in countries or not orgname:continue
     c=code(c)
     flag=match(i,c,orgname)
     inst[i]=(c,orgname,flag)
     info[a].append((y,i,norm(n),c))
     authors[i].add(a)
 assert documents==[4000,4000],documents
 stats=Counter(); sets=defaultdict(lambda:[set(),set()]); groups={}
 for a,entries in info.items():
  flags={inst[i][2] for y,i,n,c in entries}
  listed=any(n in people for y,i,n,c in entries)
  hit=any(n in visible for y,i,n,c in entries)
  group=Counter(c for y,i,n,c in entries).most_common(1)[0][0]
  groups[a]='CN' if group=='CN' else 'other'
  present=bool(flags-{'far','near','unknown'})
  if present and listed:stats['visible' if hit else 'hidden']+=1
  for y,i,n,c in entries:
   if present:sets['inside'][y-2024].add(a)
   if not present and not listed:
    sets['all'][y-2024].add(a)
    if flags=={'far'}:sets['far'][y-2024].add(a)
 print(f,documents,len(info),stats,Counter(t[2] for t in inst.values()),flush=True)
 for k in ['all','far','inside']:
  a,b=sets[k]
  total=0;var=0
  for g in ['CN','other']:
   aa={u for u in a if groups[u]==g}
   bb={u for u in b if groups[u]==g}
   d=calc(aa,bb)
   total+=d[4];var+=d[5]
   results.append([f,k,g,*summary(aa,bb)])
  results.append([f,k,'pooled',*summary(a,b)])
  print(k,summary(a,b),'strat',round(total),round(var**.5),flush=True)
  results.append([f,k,'stratified',*summary(a,b)[:4],round(total),round(var**.5)])
 for i,(c,n,flag) in sorted(inst.items(),key=lambda t:-len(authors[t[0]])):
  if flag in ('near','far','unknown'):
   candidates.append([f,i,c,n,flag,len(authors[i]),len(authors[i] & (sets['all'][0]|sets['all'][1]))])
results=[];candidates=[]
for f in filters:run(f)
for filename,head,rows in [('capture-results','field scope group n2024 n2025 both distinct chapman se',results),('capture-candidates','field id country institution proximity authors unmatched_authors',candidates)]:
 with (out/(filename+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(head.split());wr.writerows(rows)
