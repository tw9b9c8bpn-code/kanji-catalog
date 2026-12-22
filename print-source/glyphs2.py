import json
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
f=TTFont('../print/font/ShipporiMincho-Bold.ttf');gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm;N=240
class P(BasePen):
    def __init__(s,g): super().__init__(g); s.c=[]
    def q(s,p): return (round(p[0]/U*N),round((0.88-p[1]/U)*N))
    def _moveTo(s,p): s.c.append([('M',s.q(p))])
    def _lineTo(s,p): s.c[-1].append(('L',s.q(p)))
    def _qCurveToOne(s,a,b): s.c[-1].append(('Q',s.q(a),s.q(b)))
    def _curveToOne(s,a,b,c): s.c[-1].append(('C',s.q(a),s.q(b),s.q(c)))
    def _closePath(s): pass
def bb(c):
    p=[q for x in c for q in x[1:]];return min(a for a,_ in p),min(b for _,b in p),max(a for a,_ in p),max(b for _,b in p)
def area(c):
    p=[x[-1] for x in c if len(x)>1];return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
def s(c): return ''.join(x[0]+' '.join(f"{a} {b}" for a,b in x[1:]) for x in c)
out={}
for ch in open('chars.txt').read():
    p=P(gs); gs[cm[ord(ch)]].draw(p); cs=p.c
    big=max(cs,key=lambda c:abs(area(c))); sign=area(big)>0
    outer=[[c] for c in cs if (area(c)>0)==sign]
    for h in [c for c in cs if (area(c)>0)!=sign]:
        b=bb(h); cand=[g for g in outer if (lambda o:o[0]<=b[0] and o[1]<=b[1] and o[2]>=b[2] and o[3]>=b[3])(bb(g[0]))]
        min(cand or outer,key=lambda g:abs(area(g[0]))).append(h)
    # an outer inside another's group overlaps: keep separate paths, joined while under 190 steps
    ps=[];n=0
    for g in outer:
        k=sum(len(c) for c in g); t=''.join(s(c) for c in g)
        d=2
        while k>195:  # too many steps for 1 path: drop the shortest ones
            for q in g:
                keep=[q[0]]
                for x in q[1:]:
                    a,b=keep[-1][-1],x[-1]
                    if (a[0]-b[0])**2+(a[1]-b[1])**2>=d*d: keep.append(x)
                q[:]=keep
            k=sum(len(c) for c in g);t=''.join(s(c) for c in g);d+=1
        if d>2: print('simplified',ch,d)
        if ps and n+k<=190: ps[-1]+=t;n+=k
        else: ps.append(t);n=k
    out[ch]=ps
json.dump(out,open('glyphs.json','w'),ensure_ascii=False)
