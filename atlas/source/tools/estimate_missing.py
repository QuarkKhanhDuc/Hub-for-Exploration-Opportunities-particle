"""Run with Python 3.11+, numpy. Inputs are built Atlas data, not CSV snapshots."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json, collections, unicodedata, re, csv, io, subprocess, tarfile
import numpy as np
root=Path(__file__).resolve().parents[2]
out=root/'source/coverage'
idx=json.loads((root/'data/search-index.json').read_bytes())
fields=idx['f']
def norm(s):
    return ' '.join(unicodedata.normalize('NFC',s).casefold().split())
def records(f,code,data):
    for city in data['cities']:
        for i in city['institutions']:
            people=[p for u in i['units'] for k in ['people','external'] for p in u.get('researchers',{}).get(k,[]) if p.get('name')]
            visible=[p['name'] for p in people if p.get('k') not in ('student','tech')]
            yield (f,code,city['id'],i['name']),i,visible,{norm(p['name']) for p in people}
rows=[]
seen=collections.Counter()
names={f:set() for f in fields}
raw={f:set() for f in fields}
for f in fields:
    for path in sorted((root/'data/fields'/f).glob('*.json')):
        for key,i,v,a in records(f,path.stem,json.loads(path.read_bytes())):
            seen.update((key,n) for n in v)
            s=set(map(norm,v))
            names[f].update(s)
            raw[f].update(a)
            rows.append((key,i,len(s)))
def searchkey(p):
    f,c,y,n=idx['i'][p[0]][:4]
    return (fields[f],idx['c'][c],y,n),p[1]
assert seen==collections.Counter(map(searchkey,idx['p']))
sample=[r for r in rows if r[1].get('instKind')!='registry_bucket']
# Historical check. A status change counts once, using the same institution key.
old={}
if (root.parent/'.git').exists():
    buf=subprocess.check_output(['git','archive','228722d','atlas/data/fields'],cwd=root.parent)
    with tarfile.open(fileobj=io.BytesIO(buf)) as archive:
        for p in archive:
            if p.name.endswith('.json'):
                for key,i,v,a in records(Path(p.name).parent.name,Path(p.name).stem,json.load(archive.extractfile(p))):
                    old[key]=(i.get('coverage'),len(set(map(norm,v))))
def features(key,i):
    f,c,_,name=key
    ty='uni' if i.get('type')=='university' else 'other'
    status=i['coverage']
    u=np.log(max(1,len(i['units'])))
    x={'f'+f:1,'country'+c:1,'type'+ty:1,'type'+ty+f:1,'units':u,'units'+f:u}
    for j,pat in enumerate([r'group|team|équipe|nhóm|laboratory|lab\b',r'depart|school|faculty|khoa\b',r'centr|center|institute|institut|observat']):
        if re.search(pat,name.casefold()): x['scale'+str(j)]=1
    if status!='full':
        z='partial' if status=='partial' else 'sparse'
        x['gap'+z]=1
        x['gap'+z+f]=1
        if status=='limited': x['gaplimited']=1
    return x
xs=[features(k,i) for k,i,n in sample]
cols=sorted(set().union(*xs))
X=np.array([[x.get(c,0.) for c in cols] for x in xs])
gap=np.array([c.startswith('gap') for c in cols])
pen=np.array([0.001 if c in ['f'+f for f in fields] else 4 if c.startswith('country') else 2 if c.endswith(tuple(fields)) else .25 for c in cols])
Y=np.array([n for k,i,n in sample])
F=np.array([k[0] for k,i,n in sample])
C=np.unique([k[1] for k,i,n in sample],return_inverse=True)[1]
part=np.array([i['coverage']=='partial' for k,i,n in sample])
# Penalized NB2 log-link IRLS. Gamma shape via stabilized Pearson moments.
def fit(weights):
    b=np.zeros(len(cols))
    for f in fields:b[cols.index('f'+f)]=3.
    alpha=1.
    for _ in range(60):
        eta=X@b
        mu=np.exp(eta)
        w=weights*mu/(1+alpha*mu)
        z=eta+(Y-mu)/mu
        new=np.linalg.solve((X.T*w)@X+np.diag(pen),X.T@(w*z))
        delta=new-b
        b+=delta/max(1,np.max(abs(delta)))
        alpha=.8*alpha+.2*np.clip(np.average(((Y-mu)**2-mu)/mu**2,weights=weights),.1,8)
        if max(abs(delta))<1e-6:break
    return np.exp(X@b),np.exp(-X[:,gap]@b[gap]),1/alpha
def estimate(w):
    mu,ratio,k=fit(w)
    # E[latent observed intensity | count]; scale to unseen affiliations.
    base=(Y+k)/(1+k/mu)
    return np.array([[sum((base*np.maximum(0,ratio*s-1))[F==f])*dedup[f] for f in fields] for s in [.5,.75,1.]]),ratio
dedup={f:len(names[f])/sum(n for k,i,n in rows if k[0]==f) for f in fields}
point,ratio=estimate(np.ones(len(Y)))
rng=np.random.default_rng(1411)
def weights():
    w=rng.exponential(size=C.max()+1)[C]
    return w/w.mean()
boot=np.array([estimate(weights())[0] for _ in range(500)])
with (out/'missing-by-field.csv').open('w',encoding='utf8',newline='') as fp:
    writer=csv.writer(fp)
    writer.writerow('field visible hidden_only full partial sparse excluded_buckets half_size three_quarters equal_size equal_p05 equal_p95 partial_ratio hist_n hist_before hist_after'.split())
    for j,f in enumerate(fields):
        hist=[(old[key][1],n) for key,i,n in sample if key[0]==f and key in old and old[key][0]=='partial' and i['coverage']=='full']
        r=[f,len(names[f]),len(raw[f]-names[f]),*[sum(i['coverage'] in g for key,i,n in sample if key[0]==f) for g in [('full',),('partial',),('leaders','limited')]],sum(k[0]==f and i.get('instKind')=='registry_bucket' for k,i,n in rows),*np.rint(point[:,j]).astype(int),*np.rint(np.quantile(boot[:,2,j],[.05,.95])).astype(int),round(ratio[(F==f)&part][0],3),len(hist),sum(a for a,b in hist),sum(b for a,b in hist)]
        print(r)
        writer.writerow(r)

# The number of recorded teams may itself depend on collection effort.
X[:,[c.startswith('units') for c in cols]]=0
print('Without unit count, equal size:',fields,estimate(np.ones(len(Y)))[0][2].round())
