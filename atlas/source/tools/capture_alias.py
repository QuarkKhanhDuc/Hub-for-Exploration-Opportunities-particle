from capture_fetch import *
import pycountry
root=Path(__file__).resolve().parents[2]
countries={('XK' if x=='KOS' else pycountry.countries.get(alpha_3=x).alpha_2) for x in json.loads((root/'data/search-index.json').read_bytes())['c']}
countries|={'HK','MO'}
def papers(f,y):
 seen=set()
 for path in sorted(cache.glob(f'{f}{y}_*.gz')):
  for wid,authors in json.loads(gzip.decompress(path.read_bytes())):
   if wid in seen:continue
   seen.add(wid)
   yield wid,authors
def get_alias(ids):
 for retry in range(4):
  try:
   r=requests.get('https://api.openalex.org/institutions',params={'filter':'id:'+'|'.join(ids),'per_page':50,'select':'id,display_name,display_name_alternatives,display_name_acronyms,homepage_url,geo'},timeout=40)
   r.raise_for_status()
   return {i['id']:i for i in r.json()['results']}
  except Exception:
   if retry==3:raise
   time.sleep(3)
if __name__=='__main__':
 for t in range(12):
  ids={i for f in filters for y in (2024,2025) for _,aa in papers(f,y) if len(aa)<=30 for _,_,ii in aa for i,c,n in ii if c in countries and i}
  p=cache/'alias.json'
  aliases=json.loads(p.read_bytes()) if p.exists() else {}
  todo=sorted(i.split('/')[-1] for i in ids-aliases.keys())
  print(len(ids),len(todo),flush=True)
  with cf.ThreadPoolExecutor(4) as pool:
   for a in pool.map(get_alias,[todo[j:j+50] for j in range(0,len(todo),50)]):
    aliases.update(a)
  p.write_text(json.dumps(aliases),encoding='utf8')
  if len(list(cache.glob('*.gz')))==160 and not todo:break
  time.sleep(6)
