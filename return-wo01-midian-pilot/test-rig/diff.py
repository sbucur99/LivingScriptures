import json,os
for m in ['flock','films','stages','regions']:
    try: a,b=[json.load(open(f'sm-{t}/smoke-{m}.json')) for t in 'ba']
    except Exception as e: print(m,e); continue
    def walk(p,x,y):
        if isinstance(x,dict) and isinstance(y,dict):
            for k in x: walk(p+'/'+k,x[k],y.get(k))
        else:
            s=str(x)==str(y); print('SAME' if s else 'DIFF',p,('%d items'%len(x) if isinstance(x,list) else str(x)[:260]),'' if s else '=> '+str(y)[:260])
    walk(m,a,b)
