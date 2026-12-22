import json,re,collections,random,sys,math,hashlib,os
sys.path.insert(0,'.')
from load import load
from align import align,kat,GROUPS
from corpus import build,PREF
from lines import DROP
D=load()
exec(open('/home/claude/places/gen.py').read().split('def rom(')[0].split("PC={}")[0].replace("os.chdir('/home/claude/places')",""))
src=open('/home/claude/places/gen.py').read();exec("import re\nT={}\n"+src[src.index("for r,ks in"):src.index("HY={")])

SV={'うぇ':'we','うぃ':'wi','うぉ':'wo','てぃ':'ti','でぃ':'di','でゅ':'dyu','ふぁ':'fa','ふぃ':'fi','ふぇ':'fe','ふぉ':'fo','しぇ':'she','じぇ':'je','ちぇ':'che','つぁ':'tsa','どぅ':'du','とぅ':'tu','ゔぁ':'va','ゔぃ':'vi','ゔぇ':'ve','ゔぉ':'vo','くぁ':'kwa','ぐぁ':'gwa','いぇ':'ye'}
def rom(parts):
    s='|'.join(parts);o='';i=0
    while i<len(s):
        c=s[i]
        if s[i:i+2] in SV: o+=SV[s[i:i+2]];i+=2;continue
        if c=='|': o+='|'
        elif c=='っ': o+='Q'
        elif c=='ー': o+='~'
        elif c=='ゔ': o+='vu'
        elif c in 'ぁぃぅぇぉ': o+=dict(zip('ぁぃぅぇぉ','aiueo'))[c]
        elif c in 'ゃゅょ': o+={'ゃ':'ya','ゅ':'yu','ょ':'yo'}[c]
        elif i+1<len(s) and s[i+1] in 'ゃゅょ' and c in 'きぎしじちぢにひびぴみり':
            b=T[c][:-1];y={'ゃ':'ya','ゅ':'yu','ょ':'yo'}[s[i+1]];o+=b+(y[1:] if b in('sh','ch','j') else y);i+=2;continue
        elif c=='ん':
            j=s[i+1:].lstrip('|')[:1];o+="n'" if j and j in 'あいうえおやゆよ' else 'n'
        else: o+=T.get(c,'')
        i+=1
    o=re.sub(r'Q(\|?)(ch)',r't\1\2',o);o=re.sub(r'Q(\|?)([a-z])',r'\2\1\2',o).replace('Q','')
    o=re.sub('oo|ou','ō',re.sub('uu','ū',o))
    for a,b in zip('aiueo','āīūēō'): o=o.replace(a+'~',b)
    return o.replace('~','')
COMP={}
for l in open('comp.txt'):
    a,b=l.strip().split(' ',1);COMP[a]=b
NOTES=[l.rstrip('\n').split('|') for l in open('notes.txt')];ND=dict(NOTES)
FREQ=dict(json.load(open('kanji.json')))
SC={}
for e in open('scenes.txt').read().strip().split('|'):
    a=e.split(' ');SC.setdefault(a[0],a[1:])
kan=lambda s:[c for c in s if '\u4e00'<=c<='\u9fff' or c=='々']
W2F={'ゲートウェイ':'portail','センター':'centre','ニュータウン':'ville nouvelle','ターミナル':'terminal','ドーム':'dôme','スタジアム':'stade','スタジアム前':'devant le stade','タウン':'ville','ランド':'parc','シティ':'ville','ポート':'port','パーク':'parc','スキー':'ski','ケーブル':'funiculaire','テクノ':'techno','ビーチ':'plage','みどり':'vert','さくら':'cerisier','みなと':'port','ひばり':'alouette','つつじ':'azalée','あざみ':'chardon','たま':'rivière Tama','つくば':'Tsukuba','ふれあい':'rencontre','あけぼの':'aube','けやき':'zelkova','もみじ':'érable','ひかり':'lumière','あすなろ':'thuya','はまなす':'rose des plages','くぬぎ':'chêne','さつき':'mois de mai','かもめ':'mouette','みらい':'futur','みなとみらい':'port du futur','ゆめ':'rêve','うぐいす':'rossignol japonais','すずかけ':'platane','いちょう':'ginkgo','すみれ':'violette','ふるさと':'pays natal','なかよし':'bons amis'}
PART={'の':'(« de »)','が':'(« de »)','つ':'(« de »)','ヶ':'(« de »)','ケ':'(« de »)','ノ':'(« de »)','お':'(préfixe poli)','ツ':'(son « tsu »)','ッ':'(« de »)'}
def pieces(n,k):
    a,c=align(n,k)
    if a is None or c>=20.5 or (a and any(not re.fullmatch('[ぁ-んー]+',x[1]) for x in a)): return None,c
    # runs of kana become one piece, except single particles
    out=[]
    for ch,kn in a:
        isk=(1 if re.fullmatch('[ぁ-ん]',ch) else 2 if re.fullmatch('[ァ-ヶー]',ch) and ch not in 'ヶ' else 0)
        if isk and out and out[-1][2]==isk : out[-1][0]+=ch;out[-1][1]+=kn;continue
        out.append([ch,kn,isk])
    # compounds, longest first
    i=0;res=[]
    names=[x[0] for x in out]
    while i<len(out):
        hit=None
        for j in range(len(out),i+1,-1):
            w=''.join(names[i:j])
            if w in COMP and not any(out[q][2] for q in range(i,j) if len(out[q][0])>2):
                r=''.join(x[1] for x in out[i:j])
                if w in GROUPS and r not in GROUPS[w].split() : continue
                hit=(w,r,j);break
        if hit: res.append([hit[0],hit[1]]);i=hit[2]
        else: res.append(out[i][:2]);i+=1
    return res,c
def gloss(p,prev=None):
    if p in COMP:
        return COMP[p],' '.join(D[c][0] for c in kan(p) if c in D and D[c][0])
    if p in D: return D[p][1],D[p][0]
    if p=='々': return 'répétition du kanji',(D.get(prev,[''])[0] if prev else '')
    if p in W2F: return W2F[p],''
    if p in PART: return PART[p],''
    if re.fullmatch('[ァ-ヶー]+',p): return '(mot en katakana)',''
    if re.fullmatch('[ぁ-んァ-ヶー]+',p) and not re.fullmatch('[ぁ-んー]+',p): return '(écrit en kana)',''
    if re.fullmatch('[ぁ-んー]+',p): return '(écrit en hiragana)',''
    return None,None
CAP=lambda s:s[:1].upper()+s[1:]
_r={}
def romaji(n,k):
    if (n,k) in _r: return _r[n,k]
    ps,_=pieces(n,k);r=CAP(''.join(rom([p[1] for p in ps]).split('|')) if ps else rom([kat(k)]));_r[n,k]=r;return r
def h(s): return int(hashlib.md5(s.encode()).hexdigest()[:8],16)
def scene(n,ps,kind,cls=''):
    best=[]
    for p in ps:
        if p[0] in SC: best.append((0 if len(p[0])>1 and p[0] not in ('本町','元町','新町') else 1,FREQ.get(p[0],1) if len(p[0])==1 else 9999 if p[0] in ('本町','元町','新町') else 0,p[0]))
        elif len(p[0])>1:
            for c in kan(p[0]):
                if c in SC: best.append((1,FREQ.get(c,1),c))
    if best:
        best.sort();k=best[0][2];o=SC[k];return o[h(n)%len(o)]
    F={'s':['train','station','rails','steamtrain','bullet','subway','signal','ticket'],'w':['lantern','house','crossroads','shop','bricks','roof','noren','map'],'c':['town','map','valley','harbor','house','countryside','bigcity'],'n':['mount','hilly','river','island','sunny','cloudy'],'t':['temple']}[kind]
    if cls: F={'Mountain':['mount','hilly','cliff','hike'],'River':['river','valley'],'Island':['island','shore'],'Cape':['light','cliff'],'Lake':['lake','pond'],'Pass':['hike','road'],'Sea Area':['sea','wavey','sailboat'],'Extensive natural feature':['highland','valley','hilly','mount']}[cls]
    return F[h(n)%len(F)]
POS=set('北南東西上下中新今古大小前後口内外一二三四五六七八九十')
NSK={'島','山','川','湖','海','浜','平野','半島','崎','岬','峠','津','浦','岳','灘','磯','沼','池','滝','原','野','井','谷'}
def keynote(n,ps,pref,nat=False):
    if pref==1 and re.search('[別内幌尻牛萌似忍寒更布]',n) :
        return "Un nom aïnou, écrit avec des kanji choisis pour le son."+(" 別 et 内 y cachent une rivière." if re.search('[別内]',n) else '')
    segs={p[0] for p in ps} if ps else set()
    c=[]
    for k,t in NOTES:
        if k in n:
            if nat and k in NSK: continue
            if len(k)>1:
                if k in GROUPS and k not in segs: continue
                c.append((-len(k),0,t,k))
            else: c.append((-1 if k not in POS else 0,FREQ.get(k,0),t,k))
    if not c: return ''
    c.sort();t=c[0][2];k=c[0][3]
    if COMP.get(k,'').startswith('province'): t='Comme la vieille province. '+t
    return t
OP=re.compile(r'^(東京メトロ|都営地下鉄|都営|大阪メトロ|Osaka ?Metro|OsakaMetro|大阪市営地下鉄|JR|京都市営地下鉄|名古屋市営地下鉄|札幌市営地下鉄|福岡市営地下鉄|福岡市地下鉄|神戸市営地下鉄|横浜市営地下鉄|仙台市地下鉄)')
def linename(x):
    y=OP.sub('',x);y=re.sub(r'[\(（].*','',y);return y if y and len(y)>1 else x
vis=lambda s:len(s)+sum(ord(c)>0x2e80 for c in s)*.95
def fit(kn,opts,cap=121):
    for o in opts:
        s=(kn+' '+o).strip()
        if vis(s)<=cap: return s
    return kn or opts[-1]
POP={k[:5]:int(v) for k,v in re.findall(r"'(\d{6})': (\d+)",open('/home/claude/raw/lg/package/dist/population/data/'+[f for f in os.listdir('/home/claude/raw/lg/package/dist/population/data') if '2020' in f and f.endswith('.js')][0]).read())}
def fr(v):
    v=round(v,-3) if v>=10000 else round(v,-2)
    return f'{v:,}'.replace(',','\u00a0')
if __name__=='__main__':
    o,mun,lines=build()
    BG=collections.Counter(x['n'][i:i+2] for x in o for i in range(len(x['n'])-1))
    old=json.load(open('/home/claude/places/all.json'))
    st={}
    for f in('story_s.txt',):
        for l in open(f):
            q=l.rstrip('\n').split('|')
            if len(q)==5: st[q[0],q[1],int(q[2])]=q[3:]
    sn={}
    for l in open('story_n.txt'):
        q=l.rstrip('\n').split('|');sn[q[0]]=q[1:]
    cities={}
    for (p,m),(k,la,lo,_c) in mun.items():
        if la: cities.setdefault((int(p),m),(k,la,lo))
    near_l=[(la,lo,p,m,k) for (p,m),(k,la,lo) in cities.items()]
    def near(la,lo):
        return min(near_l,key=lambda q:(q[0]-la)**2+((q[1]-lo)*.82)**2)
    def rcity(m,k):   # 台東区 -> Taitō-ku
        g=re.match(r'(?:.+郡)?(.+?市)?(.+)([市区町村])$',m)
        return ''
    out=[];have=set();stats=collections.Counter()
    PI={v:i for i,v in enumerate(PREF) if v}
    KT={'Japon':0}
    for x in old:
        ps=[[a,b] for a,b in x['ps']]
        r=dict(n=x['n'],k=x['k'],r=x['r'],kind=x['kind'],lab=x['lab'],reg=x['reg'],f=x['fl'],note=x['note'],sc=x['sc'],tier=0,ps=ps,rs=[z.rstrip("'") for z in x['rs']],gl=[[p[3],p[2]] for p in x['p']])
        out.append(r);have.add((x['kind'],x['n'],PI.get(x['reg'],-1)));have.add((x['kind'],x['n']))
    def add(n,k,kind,lab,reg,note,sc,tier,f='',cls=''):
        k=kat(k);ps,c=pieces(n,k)
        if ps is None:
            if kind=='w' : stats['drop '+kind]+=1;return
            ps=[[ch,''] for ch in n if ch in D or ch in COMP];
            ps=[]
            for ch in n:
                if ps and re.fullmatch('[ぁ-んァ-ンー]',ch) and re.fullmatch('[ぁ-んァ-ンー]+',ps[-1][0]): ps[-1][0]+=ch
                else: ps.append([ch,''])
            f='o' if not f else f;rs=['']*len(ps);r=CAP(rom([k]));irr=True
        else:
            irr=False
            rr=rom([p[1] for p in ps]).split('|');r=''
            for i,x in enumerate(rr):
                tail=kind=='t' and i and (ps[i][0] in('寺','神宮','宮','神社','大社','院','城') )
                r+=('-' if tail else '')+x
            r=CAP(r).replace("n'-",'n-');rs=[z.rstrip("'") for z in rr]
        if len(r)>18 and len(rs)>1 and ' ' not in r and '-' not in r:
            best=min(range(1,len(rs)),key=lambda i:abs(len(''.join(rs[:i]))-len(r)/2)+2.2*math.log(1+BG[ps[i-1][0][-1]+ps[i][0][0]])-(4 if ps[i][0][0] in '東西南北上下中新本' else 0)) if not irr else 0
            if best: r=r[:len(''.join(rom([p[1] for p in ps]).split('|')[:best]))]+' '+r[len(''.join(rom([p[1] for p in ps]).split('|')[:best])):]
        gl=[]
        for i,p in enumerate(ps):
            g=gloss(p[0],ps[i-1][0][-1] if i else None)
            if g[0] is None:
                sub=[gloss(ch) for ch in p[0]]
                if any(s[0] is None for s in sub): stats['nogloss '+p[0]]+=1;return
                g=(' et '.join(s[0].split(',')[0] for s in sub),' '.join(s[1] for s in sub if s[1]))
            gl.append(list(g))
        if note.startswith('Un nom aïnou'): f='a'
        r={'Takanawagētowei':'Takanawa Gateway'}.get(r,r)
        out.append(dict(n=n,k=k,r=r,kind=kind,lab=lab,reg=reg,f='i' if irr else f,note=note,sc=sc or scene(n,ps,kind,cls),tier=tier,ps=ps,rs=rs,gl=gl))
        stats[kind,tier]+=1
        return True
    OKN=re.compile('^[\u4e00-\u9fff々ぁ-んァ-ヶー]+$')
    BIGC=('札幌市','仙台市','横浜市','川崎市','名古屋市','神戸市','広島市','福岡市')
    CR={'東京':'Tokyo','札幌':'Sapporo','仙台':'Sendai','横浜':'Yokohama','川崎':'Kawasaki','名古屋':'Nagoya','京都':'Kyoto','大阪':'Osaka','堺':'Sakai','神戸':'Kobe','広島':'Hiroshima','福岡':'Fukuoka'}
    nm={}
    for x in o:
        if x['kind']=='s': nm[x['n']]=x['k']
    def clean(n,k):
        k=kat(k)
        if n.startswith('JR'): n=n[2:];k=re.sub('^じぇいあーる','',k)
        n2=re.sub(r'[\(（].*','',n);k2=re.sub(r'[\(（].*','',k)
        return n2,k2
    for x in o:
        n=x['n'];kind=x['kind']
        if kind=='s':
            n,k=clean(n,x['k'])
            if ('s',n,x['pref']) in have or not OKN.match(n) or len(n)>8 or (not kan(n) and len(n)>8): 
                if not OKN.match(n) or len(n)>8: stats['skip s '+('len' if len(n)>8 else 'char')]+=1
                continue
            have.add(('s',n,x['pref']))
            S=st.pop(('s',n,x['pref']),None);P=PREF[x['pref']]
            tier=0 if S else 1 if x['pref'] in(13,27,26) or any(b in x['adr'] for b in BIGC) else 2
            nl=len({q[0] for q in x['nb'] if q[0] not in DROP});y=min([q[5][:4] for q in x['nb'] if q[5]] or [''])
            z=mun.get((f"{x['pref']:02d}",x['city'])) or next((v for (p,m),v in mun.items() if int(p)==x['pref'] and x['city'] and (m.endswith('郡'+x['city']) )),None)
            ci=''
            if z and x['city'][-1] in '市区町村' and len(x['city'])>1:
                g=re.match(r'(.+市)(.+区)$',x['city']);nn=(g[2] if g else re.sub('^.+郡','',x['city']))[:-1];kk=re.sub(r'^.*?し(?=.{2,}く$)','',z[0]) if g else re.sub('^.+?ぐん','',z[0]) if '郡' in x['city'] or 'ぐん' in z[0] else z[0]
                kk=re.sub('(ちょう|まち|むら|そん|し|く)$','',kk);ci=f"À {nn} ({romaji(nn,kk)})" if nn!=n else ''
            g=f"{nl} lignes" if nl>1 else ''
            opts=[f"{ci} : {g}, gare ouverte en {y}." if ci and g and y else f"{ci} : gare ouverte en {y}." if ci and y else f"{ci} : {g} s'y croisent." if ci and g else f"{ci}." if ci else '', f"{g.capitalize()}, gare ouverte en {y}." if g and y else f"Gare ouverte en {y}." if y else f"{g} s'y croisent." if g else '',f"Une gare de {P}."]
            opts=[o for o in opts if o]
            kn=''
            if not S: ps0,_=pieces(n,k);kn=keynote(n,ps0,x['pref'])
            add(n,k,'s',['駅','gare'],P,S[1] if S else fit(kn,opts),S[0] if S else None,tier)
        elif kind=='w':
            if x.get('ward'):
                S=st.pop(('w',n,x['pref']),None) 
                if ('w',n,x['pref']) in have: continue
                have.add(('w',n,x['pref']));C=CR.get(x['city'].replace('市',''),romaji(x['city'][:-1],x['fk'].split('し')[0]) if '市' in x['city'] else PREF[x['pref']])
                ps0,_=pieces(n,kat(x['k']));add(n,x['k'],'w',['区','arrondissement'],C,S[1] if S else fit(keynote(n,ps0,0),[f"Un arrondissement de {x['city']}, {PREF[x['pref']]}.",f"À {x['city']}."]),S[0] if S else None,0 if S else 1)
            else:
                c=x['city'].split('市')[0] if '市' in x['city'] else '東京'
                k=x['kana'].most_common(1)[0][0]
                m=re.match(r'(.+?)[一二三四五六七八九十]+丁$',n)
                if m: n=m[1]
                if ('w',n,x['pref']) in have or ('q',n,c) in have or not OKN.match(n) or not kan(n) or len(n)>6: continue
                have.add(('q',n,c));S=st.pop(('w',n,x['pref']),None);C=CR[c]
                ps0,cost=pieces(n,k)
                if ps0 is None or cost>=(10 if c not in('東京','大阪','京都') else 13): stats['drop w']+=1;continue
                w=x['cities'][0].split('市')[-1] or x['cities'][0];more=len(x['cities'])-1
                loc=[f"Un quartier de {w}, à {C}"+(f", et aussi de {more} autre{'s' if more>1 else ''} arrondissement{'s' if more>1 else ''}." if more else '.'),f"Un quartier de {w}, à {C}.",f"À {w}, {C}."]
                add(n,k,'w',['街','quartier'],C,S[1] if S else fit(keynote(n,ps0,x['pref']),loc),S[0] if S else None,0 if S else 1 if c in('東京','大阪') else 2)
        elif kind=='c':
            fk=x['fk'];k=re.sub(r'^.*?ぐん','',fk) if '郡' in x['full'] and 'ぐん' in fk else fk
            suf={'市':['し'],'町':['ちょう','まち'],'村':['むら','そん']}[x['suf']]
            for q in suf:
                if k.endswith(q): k=k[:-len(q)];break
            if ('c',n,x['pref']) in have or not OKN.match(n) or len(n)>8: continue
            have.add(('c',n,x['pref']));S=st.pop(('c',n,x['pref']),None);P=PREF[x['pref']]
            ps0,_=pieces(n,k);x['_k']=k
            po=POP.get(x['code'],0)
            T3={'市':'Une ville','町':'Une petite ville','村':'Un village'}[x['suf']]
            add(n,k,'c',[x['suf'],{'市':'ville','町':'petite ville','村':'village'}[x['suf']]],P,S[1] if S else fit(keynote(n,ps0,x['pref']),([f"{T3} de {P}, {fr(po)} habitants."] if po else [])+[f"{T3} de {P}."]),S[0] if S else None,0 if S else 1 if x['suf']=='市' else 2)
        elif kind=='n':
            S=sn.pop(n,None)
            if ('n',n) in have or not OKN.match(n) or len(n)>8: continue
            have.add(('n',n));q=near(x['lat'],x['lng']);P=PREF[q[2]];m=re.sub('^.+郡','',q[3])
            lab={'Mountain':['山','montagne'],'River':['川','rivière'],'Island':['島','île'],'Cape':['岬','cap'],'Lake':['湖','lac'],'Pass':['峠','col'],'Sea Area':['海','mer'],'Extensive natural feature':['地形','relief']}[x['cls']]
            if x['cls']=='Extensive natural feature':
                for a,b,c2 in(('半島','半島','péninsule'),('山脈','山脈','montagnes'),('山地','山地','montagnes'),('高地','高地','hautes terres'),('平野','平野','plaine'),('盆地','盆地','bassin'),('諸島','諸島','archipel'),('群島','群島','archipel'),('列島','列島','archipel'),('高原','高原','plateau')):
                    if n.endswith(a): lab=[b,c2]
            ps0,_=pieces(n,kat(x['k']))
            if n in('大山',) : x['k']='だいせん'
            add(n,x['k'],'n',lab,P,S[1] if S else fit(keynote(n,ps0,q[2],True),[f"Près de {m} ({P}).",f"Près de {m}."]),S[0] if S else None,0 if S else 1,cls=x['cls'])
    for l in open('story_t.txt'):
        q=l.rstrip('\n').split('|')
        if ('t',q[0]) in have: continue
        add(q[0],q[1],'t',['名所','lieu célèbre'],PREF[int(q[2])],q[4],q[3],0)
    print('unused stories',list(st),list(sn))
    print(len(out),collections.Counter((x['kind'],x['tier']) for x in out));print([ (k,v) for k,v in stats.items() if not isinstance(k,tuple)][:60])
    json.dump(out,open('out.json','w'),ensure_ascii=False)
