import re
def load():
    D={}
    for l in open('/home/claude/places/pieces.txt'):
        a,b,c=l.strip().split(' ',2);D[a]=['' if b in('-','(kokuji)') else b.replace('+',' '),c]
    for f in('k1.txt','k2.txt'):
        for e in re.split(r'[;\n]',open('/home/claude/mega/'+f).read()):
            e=e.strip()
            if not e: continue
            a,b,c=e.split(' ',2)
            if a not in D: D[a]=['' if b=='(kokuji)' else b,c]
    return D
