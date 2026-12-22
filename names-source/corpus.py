import json,glob,csv,collections,re,unicodedata,math
raw='/home/claude/raw/'
kat=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in unicodedata.normalize('NFKC',s))
PREF=[None]+'Hokkaidō Aomori Iwate Miyagi Akita Yamagata Fukushima Ibaraki Tochigi Gunma Saitama Chiba Tokyo Kanagawa Niigata Toyama Ishikawa Fukui Yamanashi Nagano Gifu Shizuoka Aichi Mie Shiga Kyoto Osaka Hyōgo Nara Wakayama Tottori Shimane Okayama Hiroshima Yamaguchi Tokushima Kagawa Ehime Kōchi Fukuoka Saga Nagasaki Kumamoto Ōita Miyazaki Kagoshima Okinawa'.split()
def build():
    out=[]
    S=json.load(open(raw+'st/json/station.json'));nb=collections.defaultdict(list)
    lines={}
    for f in glob.glob(raw+'st/json/line/*.json'):
        l=json.load(open(f))
        if l.get('closed') : continue
        ss=[s for s in l['station_list'] if not s['closed']]
        lines[l['code']]=l
        for i,s in enumerate(ss): nb[s['code']].append((l['code'],l['name'],l['name_kana'],ss[i-1] if i else None,ss[i+1] if i+1<len(ss) else None,s.get('open_date')))
    seen={}
    for s in S:
        if s['closed'] or not nb[s['code']]: continue
        key=(s['original_name'],s['prefecture'])
        if key in seen: seen[key]['nb']+=nb[s['code']];continue
        a=s['address'];city=(re.match(r'(?:.*?[都道府県])?(.+?[市区町村])',a) or [None,''])[1]
        d=dict(n=s['original_name'],k=s['name_kana'],kind='s',pref=s['prefecture'],city=city,adr=a,nb=list(nb[s['code']]),lat=s['lat'],lng=s['lng'],open=s.get('open_date'))
        seen[key]=d;out.append(d)
    big=['札幌市','仙台市','横浜市','川崎市','名古屋市','京都市','大阪市','堺市','神戸市','広島市','福岡市']
    W={};mun={}
    for r in csv.DictReader(open(raw+'addr.csv')):
        m=r['市区町村名'];mun.setdefault((r['都道府県コード'],m),[kat(r['市区町村名カナ']),float(r['緯度'] or 0),float(r['経度'] or 0),r['市区町村コード']])
        tok=r['都道府県名']=='東京都' and m.endswith('区')
        if not(tok or any(m.startswith(b) for b in big)): continue
        n=r['大字町丁目名'];k=kat(r['大字町丁目名カナ']);chome=bool(re.search(r'[一二三四五六七八九十]+丁目$',n))
        n=re.sub(r'[一二三四五六七八九十]+丁目$','',n);k=re.sub(r'\s*\d+$','',k).replace(' ','')
        if not n or len(n)>6 or not re.fullmatch(r'[ぁ-んー]+',k) or (re.search(r'[条線号]',n) and m.startswith('札幌')): continue
        c='東京' if tok else m.split('市')[0]
        w=W.setdefault((c,n),dict(n=n,k=k,kind='w',pref=int(r['都道府県コード']),city=m,cities=[],kana=collections.Counter()))
        w['kana'][k]+=1
        if m not in w['cities']: w['cities'].append(m)
    for w in W.values(): out.append(w)
    # municipalities and wards
    for (p,m),(k,la,lo,code) in mun.items():
        x=re.match(r'(.+市)(.+区)$',m)
        if x or (p=='13' and m.endswith('区')):
            nm=x[2] if x else m
            kk=re.sub(r'^.*?し(?=.{2,}く$)','',k) if x else k
            out.append(dict(n=nm[:-1],k=kk[:-1],kind='w',ward=1,pref=int(p),city=x[1] if x else '東京',full=m,fk=k));continue
        g=re.match(r'(?:.+郡)?(.+)([市町村])$',m)
        if g: out.append(dict(n=g[1],kind='c',suf=g[2],pref=int(p),full=m,code=code,fk=k,lat=la,lng=lo))
    for g in csv.DictReader(open(raw+'gaz.csv')):
        if g['class'] in('Municipality','Undersea feature','class','Populated area'): continue
        out.append(dict(n=g['kanji'],k=g['kana'],kind='n',cls=g['class'],lat=float(g['lat']),lng=float(g['lng'])))
    return out,mun,lines
if __name__=='__main__':
    o,mun,lines=build();print(len(o),collections.Counter(x['kind'] for x in o))
    c=collections.Counter(ch for x in o for ch in set(x['n']) if '\u4e00'<=ch<='\u9fff')
    print(len(c));json.dump(c.most_common(),open('kanji.json','w'),ensure_ascii=False)
    pc={l.split(' ',1)[0] for l in open('/home/claude/places/pieces.txt')}
    for t in(1,2,3,5,8): print(t,sum(v>=t for k,v in c.items() if k not in pc))
    print([x for x in o if x['kind']=='c'][:3],[x for x in o if x.get('ward')][:3],[x for x in o if x['kind']=='s'][300]['nb'][0][:3])
