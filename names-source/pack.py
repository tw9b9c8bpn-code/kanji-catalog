import json,re,collections,random,os,shutil,subprocess,hashlib
random.seed(20261221)
O=json.load(open('out.json'))
for x in O:
    f=lambda s:s.replace('驒','騨').replace('屛','屏')
    x['n']=f(x['n']);x['ps']=[[f(a),b] for a,b in x['ps']]
for x in O:
    if x['n']=='箕面船場阪大前': x['note']="Le bateau : ici, l'eau était la route. Ouverte en 2024."
O=[x for x in O if not set(x['n'])&set('魹噶鷗')]
best={(x['n'],x['reg']):x for x in O if x['tier']==0 and x['kind'] in 'wct'};lent=0
for x in O:   # a station named like a quarter or city that has a story tells that story
    y=best.get((x['n'],x['reg']))
    if x['kind']=='s' and x['tier'] and y: x['note'],x['sc']=y['note'],y['sc'];lent+=1
print('stories lent',lent)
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
from build_all import romaji,rom,PREF,pieces
from lines import build,DROP
def clean(n,k):
    from corpus import kat
    k=kat(k)
    if n.startswith('JR'): n=n[2:];k=re.sub('^じぇいあーる','',k)
    return re.sub(r'[\(（].*','',n),re.sub(r'[\(（].*','',k)
PI={v:i for i,v in enumerate(PREF) if v}
NAMES={x['n'] for x in O if len(kan(x['n']))>1}|{'温泉','公園','大学','本町','新町','高原','空港','病院','学園','遊園','神社','神宮','銀座','三丁目','一丁目','二丁目','四丁目','五丁目','六丁目','センター前','センター','大橋','車庫前','市役所前','県庁前','ターミナル','ニュータウン','国際','中央','ゲートウェイ'}
def two(x):   # a long name in 2 words, at a seam that means something: 上野|御徒町
    r=x['r']
    if len(r)<11 or ' ' in r or '-' in r: return r
    P=[p[0] for p in x['ps']];R=x['rs'];flat=re.sub("['-]",'',r)
    if len(''.join(R))!=len(flat): return r
    best=None
    for i in range(1,len(P)):
        A,B=''.join(P[:i]),''.join(P[i:]);c=len(''.join(R[:i]))
        s=3-(1.2 if A in NAMES else 0)-(1.2 if B in NAMES else 0)-(.9 if P[-1] in '前口駅町通橋市館院' and i==len(P)-1 else 0)-(.9 if i==1 and P[0] in '東西南北新下上中本元小大奥内外' and len(P)>2 else 0)
        if s==3 and len(r)<17: continue
        s+=abs(c-len(flat)/2)/len(flat)*2
        if best is None or s<best[0]: best=(s,c)
    if not best: return r
    o='';n=0
    for ch in r:
        if n==best[1] and ' ' not in o and ch!="'": o=o.rstrip("'")+' '
        o+=ch;n+=ch not in "'-"
    return o
cards={(x['n'],PI[x['reg']]):(x['id'],two(x)) for x in O if x['kind']=='s' and x['reg'] in PI}
def rom2(n,k):
    p,_=pieces(n,k);r=romaji(n,k);return two({'r':r,'ps':p,'rs':[z.rstrip("'") for z in rom([q[1] for q in p]).split('|')]}) if p else r
LINES,USE=build(cards,clean,rom2,lambda k:(lambda s:s[:1].upper()+s[1:])(rom([k])))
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
            if k=='s': out[-1]['u']=USE.get(x['id'],[])[:8]
            ids.add(x['id'])
        gl={c:G[c] for x in L[b:b+8] for c in x['n']}
        j=json.dumps(dict(c=out,g=gl),ensure_ascii=False,separators=(',',':'));tot+=len(j.encode());mx=max(mx,len(j.encode()))
        open(f'{D}/{k}/{b//8}.json','w').write(j)
json.dump({'v':1,'num':num},open(f'{D}/index.json','w'),separators=(',',':'))
print('files',len(O)//8,'MB',tot/1e6,'max bundle',mx)


os.makedirs(f'{D}/l')
for i,l in LINES.items(): open(f'{D}/l/{i}.json','w').write(json.dumps(l,ensure_ascii=False,separators=(',',':')))
print('lines',len(LINES),'no colour',sum(not l['c'] for l in LINES.values()),'stations with no line',sum(1 for x in O if x['kind']=='s' and not USE.get(x['id'])),'stops with no card',sum(not s[0] for l in LINES.values() for s in l['s']),'of',sum(len(l['s']) for l in LINES.values()))
