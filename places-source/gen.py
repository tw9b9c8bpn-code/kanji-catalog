import json,re,glob,subprocess,os,sys,collections
os.chdir('/home/claude/places')
PC={}
for l in open('pieces.txt'):
    a,b,c=l.strip().split(' ',2); PC[a]=['' if b in('-','(kokuji)') else b.replace('+',' '),c,b=='(kokuji)']
T={}
for r,ks in {'':'あいうえお','k':'かきくけこ','g':'がぎぐげご','s':'さしすせそ','z':'ざじずぜぞ','t':'たちつてと','d':'だぢづでど','n':'なにぬねの','h':'はひふへほ','b':'ばびぶべぼ','p':'ぱぴぷぺぽ','m':'まみむめも','r':'らりるれろ'}.items():
    for v,k in zip('aiueo',ks): T[k]=r+v
T.update({'し':'shi','ち':'chi','つ':'tsu','じ':'ji','ぢ':'ji','づ':'zu','ふ':'fu','や':'ya','ゆ':'yu','よ':'yo','わ':'wa','を':'o','ん':'n'})
def rom(parts):
    s='|'.join(parts);o='';i=0
    while i<len(s):
        c=s[i]
        if c=='|': o+='|';i+=1;continue
        if c=='っ': o+='Q';i+=1;continue
        if i+1<len(s) and s[i+1] in 'ゃゅょ':
            b=T[c][:-1];y=T[{'ゃ':'や','ゅ':'ゆ','ょ':'よ'}[s[i+1]]]
            o+=b+(y[1:] if b in('sh','ch','j') else y);i+=2;continue
        if c=='ん':
            j=s[i+1:].lstrip('|')[:1]; o+="n'" if j and (j in 'あいうえおやゆよ') else 'n';i+=1;continue
        o+=T[c];i+=1
    o=re.sub(r'Q(\|?)(ch)',r't\1\2',o);o=re.sub(r'Q(\|?)([a-z])',r'\2\1\2',o)
    return re.sub('oo|ou','ō',re.sub('uu','ū',o))
HY={'寺','神宮','宮','社','大社','院'}
KIND={'s':['駅','gare'],'p':['県','préfecture'],'c':['市','ville'],'w':['街','quartier'],'n':['自然','nature'],'t':['名所','lieu célèbre']}
LAB={'北海道':['道','préfecture'],'東京':['都','préfecture'],'京都':['府','préfecture'],'大阪':['府','préfecture'],'関東':['地方','région'],'関西':['地方','région'],'東北':['地方','région'],'津軽':['地方','région'],'東海道':['街道','vieille route'],'中山道':['街道','vieille route'],'天神':['街','quartier'],
 '箱根':['町','ville'],'草津':['町','ville'],'軽井沢':['町','ville'],'平泉':['町','ville'],'白浜':['町','ville'],'本州':['島','île'],'四国':['島','île'],'九州':['島','île'],'白川郷':['村','village'],'瀬戸内海':['海','mer'],'九十九里浜':['浜','plage'],'那智の滝':['滝','cascade'],'尾瀬':['湿原','marais'],'上高地':['谷','vallée'],'天橋立':['砂州','banc de sable'],'富士山':['山','montagne']}
for w in '渋谷 新宿 千代田 文京 港 台東 墨田 江東 世田谷 杉並 板橋 練馬 葛飾 江戸川'.split(): LAB[w]=['区','arrondissement']
R=[]
for f in sorted(glob.glob('rows*.txt')):
    for l in open(f):
        c=l.strip().split('|');ps=[p.split('/') for p in c[0].split()];n=''.join(p[0] for p in ps)
        r=rom([p[1] for p in ps]).split('|');s=''
        for i,x in enumerate(r):
            tail=ps[i][0] in HY and c[1]=='t' or (i and ps[i-1][0]=='神' and ps[i][0] in('宮','社')) or (ps[i][0]=='神' and i+1<len(ps) and ps[i+1][0] in('宮','社'))
            if ps[i][0] in('宮','社') and i and ps[i-1][0]=='神': tail=False
            s+=('-' if i and tail and len(ps)>2-(ps[i][0] in('寺','大社')) else '')+x
        s=s[0].upper()+s[1:]
        s={"Chion'-in":'Chion-in','Fushimiinari-taisha':'Fushimi Inari-taisha','Kandamyōjin':'Kanda Myōjin','Dazaifutenmangū':'Dazaifu Tenmangū','Kumanokodō':'Kumano Kodō','Arimaonsen':'Arima Onsen','Nishikiichiba':'Nishiki Ichiba','Nachinotaki':'Nachi no Taki','Nijōjō':'Nijō-jō','Ōsakajō':'Ōsaka-jō','Kumamotojō':'Kumamoto-jō',"Shin'okachimachi":'Shin-okachimachi'}.get(s,s)
        lab=LAB.get(n) or (KIND['n'] if c[1]!='n' else {'山':['山','montagne'],'川':['川','rivière'],'湖':['湖','lac'],'島':['島','île']}.get(n[-1],['島','île'] if n in('佐渡','対馬') else KIND['n'])) if c[1]=='n' or n in LAB else KIND[c[1]]
        R.append(dict(n=n,k=''.join(p[1] for p in ps),r=s,kind=c[1],reg=c[2],sc=c[3],fl=c[4],note=c[5],ps=ps,rs=r,lab=lab))
kan=lambda s:{ch for ch in s if '\u4e00'<=ch<='\u9fff'}
use=collections.defaultdict(list)
for x in R:
    for ch in kan(x['n']): use[ch].append(x['n'])
KNOWN=['東京','大阪','京都','新宿','上野','浅草','富士山','横浜','広島','長崎','銀座','新橋','日本橋','山口','北海道','福岡','神戸','川崎','青森','長野','仙台','千葉','金沢','松本','高山','宮島','福島','秋田','渋谷','秋葉原','大宮','九州','四国','本州','品川','目黒','原宿','浅草寺','金閣寺','清水寺','関西','関東']
rank={n:i for i,n in enumerate(KNOWN)}
cnt=collections.Counter()
def rel(x,p):
    c=[]
    for ch in kan(p):
        c+=[n for n in use[ch] if n!=x['n'] and n not in c]
    c=[n for n in c if x['n'] not in n and n not in x['n']]
    c.sort(key=lambda n:(cnt[n]//4,rank.get(n,99),len(n)))
    for n in c[:2]: cnt[n]+=1
    return c[:2]
for x in R:
    x['p']=[[p[0],r.rstrip("'"),PC[p[0]][0] or ('né au Japon' if PC[p[0]][2] else ''),PC[p[0]][1],rel(x,p[0])] for p,r in zip(x['ps'],x['rs'])]
    if x['n']=='六本木': x['p'][1][3]='(compte les arbres)'
    x['hv']=' '.join(PC[p[0]][0] for p in x['ps'] if PC[p[0]][0])
json.dump(R,open('all.json','w'),ensure_ascii=False)
open('chars.txt','w').write(''.join(sorted({c for x in R for c in x['n']})))
if __name__=='__main__':
    for x in R: print(x['n'],x['r'],'|',x['hv'],'|',''.join(x['lab'][0]),x['reg'],'|',' + '.join(p[3] for p in x['p']),'|',' '.join('·'.join(p[4]) for p in x['p']))
