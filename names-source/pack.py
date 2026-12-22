import json,re,collections,random,os,shutil,subprocess,hashlib
random.seed(20261221)
O=json.load(open('out.json'))
for x in O:
    f=lambda s:s.replace('驒','騨').replace('屛','屏')
    x['n']=f(x['n']);x['ps']=[[f(a),b] for a,b in x['ps']]
O=[x for x in O if not set(x['n'])&set('魹噶鷗')]
kan=lambda s:[c for c in s if '\u4e00'<=c<='\u9fff']
# order: by tier; inside a tier a fixed shuffle, with the first trip station first
K='spcwnt';by={k:[[x for x in O if x['kind']==k and x['tier']==t] for t in(0,1,2)] for k in K}
num={}
for k in K:
    for L in by[k]: random.shuffle(L)
    a=by[k][0];
    if k=='s': a.sort(key=lambda x:x['n']!='新御徒町')
    i=0;num[k]=[]
    for L in by[k]:
        for x in L: i+=1;x['id']=f'{k}{i}'
        num[k].append(i)
print(num)
KNOWN='東京 大阪 京都 新宿 上野 浅草 富士山 横浜 広島 長崎 銀座 新橋 日本橋 山口 北海道 福岡 神戸 川崎 青森 長野 仙台 千葉 金沢 松本 高山 宮島 福島 秋田 渋谷 秋葉原 大宮 九州 四国 本州 品川 目黒 原宿 浅草寺 金閣寺 清水寺 関西 関東 池袋 中野 吉祥寺 熊本 鹿児島 沖縄 名古屋 奈良 梅田 難波 天王寺 神田 赤坂 六本木 青山 鎌倉 箱根 熱海 日光 別府 小樽 函館 札幌 鳥取 島根 岡山 静岡 岐阜 三重 和歌山 高松 松山 高知 佐賀 大分 宮崎 琵琶湖 屋久島'.split()
rank={n:i for i,n in enumerate(KNOWN)}
use=collections.defaultdict(list);seenn=set()
for x in sorted(O,key=lambda x:(x['tier'],{'s':0,'p':0,'c':1,'w':2,'t':3,'n':3}[x['kind']])):
    if x['tier']==2 and x['kind']=='w': continue
    if x['n'] in seenn or len(x['n'])>5: continue
    seenn.add(x['n'])
    for c in set(kan(x['n'])): use[c].append(x['n'])
for c in use: use[c]=sorted(use[c],key=lambda n:(rank.get(n,999)))[:14]
cnt=collections.Counter()
def rel(n,p):
    c=[]
    for ch in kan(p): c+=[m for m in use[ch] if m!=n and m not in c and n not in m and m not in n]
    c=c[:10];ix={m:i for i,m in enumerate(c)};c.sort(key=lambda m:cnt[m]//40+ix[m]*.6)
    for m in c[:2]: cnt[m]+=1
    return c[:2]
kid=collections.defaultdict(lambda:collections.defaultdict(list))
for x in O:
    for c in set(kan(x['n'])): kid[c][x['kind']].append(x)
W=[.6,.3,.1]
def kin(x):
    r=[]
    ch=[c for c in kan(x['n']) if len(kid[c][x['kind']])>1]
    ch.sort(key=lambda c:len(kid[c][x['kind']]))
    for i in range(4):
        if not ch: break
        c=ch[min(len(ch)-1,int(random.random()**1.3*len(ch)))];L=kid[c][x['kind']]
        T=[y for y in L if y['tier']==0 and y is not x];U=[y for y in L if y['tier']==1 and y is not x]
        P=T if T and random.random()<.6 else U if U and random.random()<.75 else [y for y in L if y is not x]
        if P: r.append(random.choice(P)['id'])
    for i in range(3):
        a=kan(x['n'])
        if not a: break
        c=random.choice(a);oth=[y for k in K if k!=x['kind'] for y in kid[c][k] if y['tier']==0]
        if oth: r.append(random.choice(oth)['id'])
    return list(dict.fromkeys(r))
chars=''.join(sorted({c for x in O for c in x['n']}));open('chars.txt','w').write(chars)
subprocess.run(['python3','glyphs.py'],check=True)
G=json.load(open('glyphs.json'))
FL={'a':'kanji choisis pour le son','o':'origine discutée','i':'lecture spéciale','':''}
D='/home/claude/kanji-catalog/names';shutil.rmtree(D,ignore_errors=True)
tot=0;mx=0;ids=set()
for k in K:
    os.makedirs(f'{D}/{k}')
    L=[x for l in by[k] for x in l]
    for b in range(0,len(L),8):
        out=[]
        for x in L[b:b+8]:
            p=[[q[0],'' if g[0][0]=='(' and len(r)>8 else r,g[1],g[0],rel(x['n'],q[0])] for q,r,g in zip(x['ps'],x['rs'],x['gl'])]
            hv=' '.join(g[1] for g in x['gl'] if g[1])
            out.append(dict(id=x['id'],n=dict(w=x['n'],k=x['k'],r=x['r'],h=hv),k=x['kind'],l=dict(j=x['lab'][0],f=x['lab'][1],r=x['reg']),f=FL[x['f']],p=p,c=x['note'],a=x['sc'],q=kin(x)))
            ids.add(x['id'])
        gl={c:G[c] for x in L[b:b+8] for c in x['n']}
        j=json.dumps(dict(c=out,g=gl),ensure_ascii=False,separators=(',',':'));tot+=len(j.encode());mx=max(mx,len(j.encode()))
        open(f'{D}/{k}/{b//8}.json','w').write(j)
json.dump({'v':1,'num':num},open(f'{D}/index.json','w'),separators=(',',':'))
print('files',len(O)//8,'MB',tot/1e6,'max bundle',mx)

