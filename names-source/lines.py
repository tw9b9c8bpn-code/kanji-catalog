# The lines: official colour, letter, stops in true track order (forks and loops taken apart), for the subway map strip.
import sys,json,re,collections,os
sys.path.insert(0,'/home/claude/line');sys.path.insert(0,'/home/claude/mega')
from graph import load
# Colours: the station database, mended with the operators' map colours (Tokyo Metro, Toei, JR companies, Kintetsu, Meitetsu, Hankyu, trams...)
C={28001:'FF9500',28002:'F62E36',28003:'B5B5AC',28004:'009BBF',28005:'00BB85',28006:'C1A470',28008:'8F76D6',28009:'00AC9B',28010:'9C5E31',
99301:'CE045B',99302:'EC6E65',99303:'006AB8',99304:'B0BF1E',99305:'EE86A7',11302:'9ACD32',11306:'80C342',
11103:'F7931D',11105:'0072BC',11108:'8CC63E',11109:'0072BC',11216:'EE7B28',11311:'007AC0',11327:'339966',11322:'A8A39D',11341:'E8B400',11339:'3333FF',
11402:'6F2D98',11413:'75A2DB',11414:'75A2DB',11416:'9C1618',11505:'40743C',11506:'83502F',11510:'58595B',11512:'58595B',11513:'58595B',1002:'084DA1',1003:'093190',1010:'0E3985',1005:'008000',1009:'008000',
11415:'0072BC',11422:None,11609:'AED244',11610:'FF8D3A',11631:'FF6067',11709:'75D5D1',11710:'1480C7',11613:'968F7F',11617:'E25C83',11625:'E25C83',11623:'E73042',11624:'003C88',11626:'FF8E1F',
11801:'E25885',11807:'FF9900',11808:'339966',
11902:'EE3D49',11903:'EE3D49',11904:'EE3D49',11905:'FAAF18',11906:'0095D9',11907:'0095D9',11908:'FAAF18',11909:'8F3E97',11910:'0095D9',11911:'FAAF18',11912:'36B558',11913:'36B558',11914:'B96F30',11915:'8F3E97',11916:'0095D9',11917:'0095D9',11918:'36B558',11920:'8F3E97',11921:'0095D9',11923:'B96F30',11927:'36B558',11928:'FAAF18',11929:'36B558',11930:'FAAF18',
21002:'FF0000',21003:'FFA600',21008:'FFA600',21009:'FFA600',21004:'40B3E5',22010:'1EAD4C',22009:'1EAD4C',22011:'F7AF0E',
30001:'D12027',30002:'D12027',30003:'654E9E',30004:'654E9E',30005:'654E9E',30006:'9EB03A',30007:'1065AB',30008:'1065AB',30009:'2A9DD8',30010:'2A9DD8',30011:'727171',30012:'7C2982',30013:'E85624',30014:'E85624',30015:'018B44',30016:'018B44',30017:'018B44',30018:'DA5290',30020:'D7A629',30021:'D7A629',
31001:'D21644',31020:'D21644',31016:'D21644',31025:'FAB202',31002:'FAB202',31011:'FAB202',31017:'FAB202',31005:'4694D1',31021:'4694D1',31027:'153F97',31008:'153F97',31019:'153F97',31003:'028E46',31007:'028E46',31012:'028E46',31022:'028E46',31018:'028E46',31009:'00B3C1',31010:'00B3C1',31015:'00B3C1',31024:'DD9966',31026:'DD9966',31023:'32CD32',
34001:'007AC4',34004:'007AC4',34005:'007AC4',34006:'007AC4',34002:'F26627',34007:'F26627',34003:'31B781',34008:'31B781',34009:'31B781',33007:'AACE24',33006:'70C8E0',33005:'66CC33',
35001:'0B69B5',35002:'0B69B5',35003:'0B69B5',99710:'FF4500',99422:'0033FF',99922:'FF0000',99923:'0000FF',99314:'0000FF',99502:'0000FF',99206:'33CBF4',99601:'F01008',99314:'0000FF'}
SYM={28002:'M',30005:'MU',30014:'BS',99305:'SA'}
DROP={99654,99655,31028,31029,99234,11328,11343}   # renamed or closed lines, and train names that skip most stops
S=lambda names,a,b:names[names.index(a):names.index(b)+1]
def cut(n,*x): return [q for q in n if q not in x]
def fork(code,n):
    """n: names in list order -> [(suffix, name or None, kana, colour, symbol, loop, stops)]"""
    s=S;one=lambda st,suf='',nm=None,kn=None,c=None,y=None,o=0:(suf,nm,kn,c,y,o,st)
    B='（支線）'
    if code in(99808,99809,99734,11623,99514,11302,99104,99345): return [one(n,o=1)]
    if code==11231: return [one(cut(n,'新利府','利府')),one(['岩切','新利府','利府'],'b')]
    if code==11909: return [one(cut(n,'博多','山本'))]
    if code==23001: return [one(cut(n,'東成田')),one(['京成成田','東成田'],'b')]
    if code==11807: return [one(s(n,'松山','新谷')+s(n,'伊予大洲','宇和島')),one(['向井原']+s(n,'高野川','五郎')+['伊予大洲'],'b','予讃線','よさんせん','98A9D6','S')]
    if code==11338: return [one(s(n,'水戸','上菅谷')+s(n,'常陸鴻巣','郡山')),one(['上菅谷']+s(n,'南酒出','常陸太田'),'b')]
    if code==11311: return [one(s(n,'東京','岡谷')+['みどり湖','塩尻']),one(['岡谷']+s(n,'川岸','塩尻'),'b')]
    if code==30018: return [one(cut(n,'岩倉'))]
    if code==11101: return [one(s(n,'函館','駒ヶ岳')+s(n,'森','長万部')),one(['大沼']+s(n,'鹿部','東森')+['森'],'b')]
    if code==11303: return [one(s(n,'川崎','立川')),one(['尻手']+s(n,'八丁畷','浜川崎'),'b')]
    if code==21012: return [one(s(n,'館林','西小泉')),one(['太田','竜舞','東小泉'],'b')]
    if code==99301: return [one(s(n,'都庁前','新宿')+['都庁前']+s(n,'西新宿五丁目','光が丘'))]
    if code==99648: i=n.index('南公園');return [one(n[:i]),one(['市民広場']+n[i:]+['中公園'],'b')]
    if code==11723: return [one(s(n,n[0],'小野田')),one(['雀田']+s(n,'浜河内','長門本山'),'b')]
    if code==11104: return [one(s(n,'長万部','本輪西')+s(n,'東室蘭','苫小牧')),one(['室蘭','母恋','御崎','輪西','東室蘭'],'b')]
    if code==30005: return [one(['知立','重原','刈谷','刈谷市']+s(n,'碧南','小垣江')[::-1]),one(s(n,'知立','猿投'),'b',None,None,'9FAF2C','MY')]
    if code==11109: return [one(cut(n,'新千歳空港')),one(['南千歳','新千歳空港'],'b',None,None,'00B2EB','AP')]
    if code==11327: return [one(['佐倉','酒々井','成田']+s(n,'久住','銚子')),one(s(n,'成田','成田空港（成田第１ターミナル）'),'b',None,None,None,'JO'),one(s(n,'我孫子','下総松崎')+['成田'],'c',None,None,None,'JJ')]
    if code==11304: return [one(s(n,'鶴見','浅野')+['安善']+s(n,'武蔵白石','扇町')),one(['浅野','新芝浦','海芝浦'],'b'),one(['安善','大川'],'c')]
    if code==28002: return [one(s(n,'池袋','荻窪')),one(['中野坂上']+s(n,'中野新橋','方南町'),'b',None,None,None,'Mb')]
    if code==11503: return [one(cut(n,'荒尾','美濃赤坂')),one(['大垣','荒尾','美濃赤坂'],'b')]
    if code==11312: return [one(cut(n,'北府中'))]
    if code==26001: return [one(cut(n,'高島町','桜木町'))]
    if code==26004: return [one(n)]
    if code==99521: return [one(cut(n,'運動公園前'))]
    if code==99421: return [one(cut(n,'福井駅')),one(['福井城址大名町','福井駅'],'b')]
    if code==11702: return [one(cut(n,'仙崎')),one(['長門市','仙崎'],'b')]
    if code==11902: return [one(cut(n,'下関')),one(['下関','門司'],'b','山陽本線','さんようほんせん')]
    if code==11906: return [one(n)]
    if code==11905: return [one(s(n,'鳥栖','現川')+['浦上','長崎']),one(['喜々津']+s(n,'東園','浦上'),'b')]
    if code==21002: a=cut(n,'押上（スカイツリー前）');return [one(s(a,'東武動物公園','伊勢崎'),y='TI'),one(s(a,'浅草','東武動物公園'),'b','東武スカイツリーライン','とうぶすかいつりーらいん','0F6CC3','TS'),one(['押上（スカイツリー前）','曳舟'],'c','東武スカイツリーライン','とうぶすかいつりーらいん','0F6CC3','TS')]
    if code==99313: return [one(n+['公園'])]
    if code==11611: i=n.index('広島');return [one(n[:i+1],c='4DA33F',y='G'),one(n[i:],'b',None,None,'D7003A','R')]
    return [one(n)]
PRE=[('東京メトロ','とうきょうめとろ'),('都営都電','とえいとでん'),('都営','とえい'),('OsakaMetro','おおさかめとろ'),('JR','じぇいあーる'),('札幌市営地下鉄','さっぽろしえいちかてつ'),('仙台市営地下鉄','せんだいしえいちかてつ'),('横浜市営地下鉄','よこはましえいちかてつ'),('名古屋市営地下鉄','なごやしえいちかてつ'),('京都市営地下鉄','きょうとしえいちかてつ'),('神戸市営地下鉄','こうべしえいちかてつ'),('福岡市地下鉄','ふくおかしちかてつ')]
par=lambda s:re.sub(r'[\(（].*','',s)
def names(l):
    n,k=l['name'],l['name_kana']
    for a,b in PRE:
        if n.startswith(a):
            m=n[len(a):];k=re.sub('^('+b+'|おーさかめとろ|おおさかめとろ|ふくおかしえいちかてつ|おおさかしえいちかてつ)','',k);n=m
    m=re.search(r'[\(（](学研都市線|大和路線|ゆめ咲線|嵯峨野線|宇都宮線|きのくに線|福北ゆたか線|花咲線|瀬戸大橋線|宝塚線|京都線|神戸線|琵琶湖線)',n);q=re.findall(r'[\(（](.*?せん)[\)）]',k)
    if m and q: return m[1],q[0]
    return par(n),par(k)
def nice(kana,rom):   # ぎんざせん -> Ginza
    kana={'はなせきせん':'はなさきせん'}.get(kana,kana)
    if kana.startswith('まるのうち'): return 'Marunouchi'
    if 'ぶるーらいん' in kana: return 'Blue Line'
    if 'ぐりーんらいん' in kana: return 'Green Line'
    if 'すかいつりー' in kana: return 'Tōbu Skytree Line'
    if kana.endswith('しんかんせん'): return (rom(kana[:-6])+' Shinkansen').strip()
    r=re.sub(r'(ほん)?せん$','',kana);r=r if len(r)>1 else kana
    m=re.match(r'^(.{2,}?(?:てつどう|でんてつ|でんしゃ|でんき|でんき|きゅうこう|でんきどう|こうつう|しでん|ものれーる)|とうぶ|せいぶ|けいせい|けいおう|おだきゅう|とうきゅう|けいきゅう|そうてつ|めいてつ|きんてつ|なんかい|けいはん|はんきゅう|はんしん|にしてつ|しんてつ|さんよう(?=でん)|ひろでん|おおさか(?=かんじょう)|こうべしんこうつう|こうべこうそく|とやまちてつ)(.{2,})$',r)
    if m: return rom(m[1])+' '+rom(m[2])
    return rom(r)
def build(cards,clean,romaji,rom):
    """cards {(name, pref): id, romaji}. -> lines {id: file}, use {card id: [[line, at]...]}"""
    F=load();cols={};L={};use=collections.defaultdict(list);W={}
    parts=[]
    for code,l in F.items():
        if code in DROP: continue
        by={s['original_name']:s for s in l['st']};n=[s['original_name'] for s in l['st']]
        assert len(by)==len(n) or code in(),(code,[q for q,c in collections.Counter(n).items() if c>1])
        c0=C.get(code,(l.get('color') or '#').strip('#') or None);w,k=names(l)
        for suf,nm,kn,c,y,o,st in fork(code,n):
            col=c or c0;parts.append((str(code)+suf,l,by,st,nm or w,kn or k,'#'+col if col else None,y or SYM.get(code) or l.get('symbol') or '',o))
    at=collections.defaultdict(dict)
    for i,l,by,st,nm,kn,col,y,o in parts:
        for q in st:
            s=by[q];n=clean(s['original_name'],s['name_kana'])[0]
            at[n,s['prefecture']].setdefault(col or '#5D6B78',i)
    for i,l,by,st,nm,kn,col,y,o in parts:
        ss=[]
        if not y:   # the letter that most of its stops carry
            z=collections.Counter(m[1] for q in st for x in by[q].get('numbering') or [] for m in [re.match(r'^([A-Za-z]+)[ -]?(\d+)$',x)] if m).most_common(1)
            if z and z[0][1]>=len(st)*.6: y=z[0][0]
        for j,q in enumerate(st):
            s=by[q];n,k=clean(s['original_name'],s['name_kana']);c=cards.get((n,s['prefecture']))
            num='';hit=[re.match(r'^([A-Za-z]*)[ -]?(\d+)$',x) for x in s.get('numbering') or []]
            for m in hit:
                if m and m[1] in(y,''): num=m[2];break
            oth=[a for a in at[n,s['prefecture']] if a!=(col or '#5D6B78')][:4]
            ss.append([c[0] if c else '',n,c[1] if c else romaji(n,k),num,oth])
            if c and not(j and st.index(q)<j and i=='99313'): use[c[0]].append([i,j])
        L[i]=dict(n=nm,r=nice(kn,rom),c=col or '',y=y,o=o,s=ss);W[i]=l
    for k,u in use.items():
        best={}
        for i,j in u: best[i]=j                 # a stop that the line passes twice counts at its second place
        def rank(i):
            l=W[i];n=l['name'];return ((0 if re.search('東京メトロ|OsakaMetro|都営(?!都電)|地下鉄',n) else 1 if L[i]['c'] and L[i]['y'] and '新幹線' not in n else 2 if L[i]['c'] and '新幹線' not in n else 3 if '新幹線' not in n else 4),-len(L[i]['s']))
        use[k]=[[i,best[i],L[i]['c'],L[i]['y'],L[i]['n']] for i in sorted(best,key=rank)]
    for (a,b,p) in (('市ヶ谷','市ケ谷',13),('河原町','京都河原町',26)):
        A,Z=cards.get((a,p)),cards.get((b,p))
        if A and Z and Z[0] in use and not use.get(A[0]): use[A[0]]=use[Z[0]]
    return L,use
