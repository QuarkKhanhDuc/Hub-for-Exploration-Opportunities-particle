from pathlib import Path
import json, requests, time, gzip, tempfile, concurrent.futures as cf
cache=Path(tempfile.gettempdir())/'atlasOA_capture_v1'
cache.mkdir(exist_ok=True)
filters=dict(astro='primary_topic.subfield.id:3103',earth='primary_topic.field.id:19',
 rs='primary_topic.id:T10111|T10689|T11164|T11312|T11061|T13890|T10801|T11038|T12983',
 sat='primary_topic.id:T12042|T11701|T11082|T12449|T13200|T13436')
def fetch(job):
 f,y,page=job
 p=cache/f'{f}{y}_{page}.gz'
 if p.exists():return
 for retry in range(4):
  try:
   r=requests.get('https://api.openalex.org/works',params={'filter':f'publication_year:{y},type:article,'+filters[f],'sample':4000,'seed':y+729,'page':page,'per_page':200,'select':'id,authorships'},timeout=50)
   if r.status_code in (400,403,429):print(r.status_code,r.text[:200]);return
   r.raise_for_status()
   data=r.json()
   items=[[a['id'],[[b['author']['id'],b['author']['display_name'],[[c['id'],c['country_code'],c['display_name']] for c in b['institutions']]] for b in a['authorships']]] for a in data['results']]
   if not items:print('empty',job);return
   p.write_bytes(gzip.compress(json.dumps(items,ensure_ascii=False).encode()))
   if page in (1,20):print(job,data['meta']['count'],len(items),flush=True)
   return
  except Exception as e:
   if retry==3:raise
   time.sleep(2+retry)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as pool:
  list(pool.map(fetch,[(f,y,p) for p in range(1,21) for f in filters for y in (2024,2025)]))
