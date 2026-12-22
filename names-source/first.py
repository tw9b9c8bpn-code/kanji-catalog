import json
D='/home/claude/kanji-catalog/names/';a=json.load(open(D+'s/0.json'));x=a['c'][0];x['g']=[a['g'][c] for c in x['n']['w']];x.update(json.load(open(D+'art/'+x['a']+'.json')));
l=json.load(open(D+'l/'+x['u'][0][0]+'.json'));i=x['u'][0][1];N=len(l['s']);w=[]
for d in range(-2,3):   # stop 10 of 39: far from both ends
    j=(i+d)%N if l['o'] else i+d
    w.append(dict(d=d,id=l['s'][j][0],n=l['s'][j][1],r=l['s'][j][2],o=','.join(l['s'][j][4]),at=j))
x['m']=dict(l=x['u'][0][0],n=l['n'],r=l['r'],c=l['c'],y=l['y'],k=l['s'][i][3],o=l['o'],i=i,N=N,a=l['s'][0][1],z=l['s'][-1][1],w=w)
json.dump(x,open('/home/claude/mega/first.json','w'),ensure_ascii=False,separators=(',',':'))
