import json
for i in (0,1):
    b,a=[json.load(open(f'd-{t}{i}.json')) for t in 'ba']
    new=[k for k,(p,q) in enumerate(zip(b,a)) if not p and q]; gone=sum(1 for p,q in zip(b,a) if p and not q)
    print(['openingCine 1','assuranceCine 0'][i],'covered before',sum(map(bool,b)),'after',sum(map(bool,a)),'newly',len(new),'freed',gone,'of',len(b),[(k%80,k//80) for k in new][:30])
