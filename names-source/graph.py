import json,glob,collections,math
B='/home/claude/raw/st/json/'
def d(a,b): return math.hypot(a[0]-b[0],(a[1]-b[1])*.82)*111000
def seg(p,a,b):
    ax,ay=(a[0]-p[0])*111000,(a[1]-p[1])*91000;bx,by=(b[0]-p[0])*111000,(b[1]-p[1])*91000
    dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy;t=0 if L==0 else max(0,min(1,-(ax*dx+ay*dy)/L))
    return math.hypot(ax+t*dx,ay+t*dy),t
def load():
    F={}
    for f in glob.glob(B+'line/*.json'):
        l=json.load(open(f))
        if not l['closed']:
            l['st']=[s for s in l['station_list'] if not s['closed']];F[l['code']]=l
    return F
def edges(l):
    p=json.load(open(B+f"polyline/{l['code']}.json"));E=set();S=l['st'];name={s['original_name']:s['code'] for s in S};name.update({s['name']:s['code'] for s in S})
    J=collections.defaultdict(list) # junction points that are no station
    for f in p['features']:
        g=f['geometry']['coordinates']
        for c in ([g] if f['geometry']['type']=='LineString' else g):
            pts=[(y,x) for x,y,*_ in c];on=[]
            for s in S:
                q=(s['lat'],s['lng']);best=(9e9,0)
                for i in range(len(pts)-1):
                    m,t=seg(q,pts[i],pts[i+1])
                    if m<best[0]: best=(m,i+t)
                if best[0]<150: on.append((best[1],s['code']))
            on.sort()
            a,b=f['properties'].get('start'),f['properties'].get('end')
            seq=[x for _,x in on]
            for x,y in zip(seq,seq[1:]): E.add(frozenset((x,y)))
            if seq:
                if a not in name: J[a].append(seq[0])
                if b not in name: J[b].append(seq[-1])
    for k,v in J.items():
        v=list(dict.fromkeys(v))
        if len(v)==2: E.add(frozenset(v))
        elif len(v)>2:
            for q in v[1:]: E.add(frozenset((v[0],q)))
    return {e for e in E if len(e)==2}
if __name__=='__main__':
    F=load();bad=0
    for c,l in F.items():
        E=edges(l);n={s['code']:s['original_name'] for s in l['st']};L={frozenset((a['code'],b['code'])) for a,b in zip(l['st'],l['st'][1:])}
        x,y=E-L,L-E
        if x or y:
            bad+=1
            if len(x)+len(y)<40: print(l['name'],'| only map:',[ '–'.join(n[q] for q in e) for e in x][:7],'| only list:',['–'.join(n[q] for q in e) for e in y][:7])
    print(len(F),'lines, different',bad)
