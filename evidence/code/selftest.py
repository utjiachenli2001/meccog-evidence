"""selftest.py TEXTDIR - can the checker fail? Damages one thing at a time in every line and counts how many damages are noticed."""
import sys,copy,re
import verify
from records import FINDINGS
tot=hit=0; miss=[]
def bump(s):
    """change the last digit of the last number"""
    i=max(k for k,c in enumerate(s) if c.isdigit()); return s[:i]+str((int(s[i])+3)%10)+s[i+1:]
def one(f,g,what):
    global tot,hit
    tot+=1
    if verify.check([g])[0]: hit+=1
    else: miss.append((f["id"],what))
for f in FINDINGS:
    if f["quote"]!="N/A":
        g=copy.deepcopy(f); w=g["quote"].split(" "); k=len(w)//2; w[k]=w[k]+"s"; g["quote"]=" ".join(w); one(f,g,"one word of the quote changed")
        g=copy.deepcopy(f); w=g["quote"].split(" "); del w[len(w)//2]; g["quote"]=" ".join(w); one(f,g,"one word of the quote dropped")
    for c in ("eff","p","n"):
        v=f[c][0]
        if any(ch.isdigit() for ch in v) and v!=">0.05":
            g=copy.deepcopy(f); g[c]=(bump(v),f[c][1]); one(f,g,f"{c}: {v} -> {bump(v)}")
    for key in ("desc","system"):          # one free-text number per line, names such as APOE3 left alone
        m=[x for x in verify.nums(f[key]) if x not in ("0","1","2","3","4")]
        if m:
            g=copy.deepcopy(f); g[key]=re.sub(r"(?<![\d.])"+re.escape(m[0])+r"(?![\d])",bump(m[0]),g[key],count=1); one(f,g,f"{key}: {m[0]} -> {bump(m[0])}")
print(f"{tot} damaged copies, {hit} noticed, {tot-hit} missed")
for x in miss: print("  missed:",*x)
