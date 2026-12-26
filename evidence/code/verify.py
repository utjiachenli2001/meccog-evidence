"""verify.py - checks every line of records.py against the full text of the paper.

  python verify.py TEXTDIR        TEXTDIR holds xml/PMC....xml (made by fetch.py), read/*.txt (pages read in a browser)
                                  and files/ (supplement of one paper)
For each finding:
 1 the quote stands in the paper character by character (only white space, dashes and quotation marks are unified);
 2 a paper without an open licence carries at most one quote, shorter than 15 words;
 3 every anchor is found and every required string stands close behind it;
 4 every number of the line (effect, P, n, description, system, summary) is covered by the quote, by a checked string,
   by a recomputed subtraction or percentage, by a recomputed figure reading, or is marked as seen in the picture only;
 5 star keys stand in the legend and fit the P value.
"""
import sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from records import PAPERS,FINDINGS
from lxml import etree
D=sys.argv[1] if len(sys.argv)>1 else "."

def uni(s):
    s=re.sub("[\u2010-\u2015\u2212\ufe63\uff0d]","-",s)
    for a,b in (("\u223c","~"),("\u2217","*"),("\u2019","'"),("\u2018","'"),("\u201c",'"'),("\u201d",'"'),("\u03bc","\u00b5")): s=s.replace(a,b)
    return re.sub(r"\s+"," ",s).strip()
def squeeze(s): return re.sub(r"\s","",uni(s))

_cache={}
def source(key):
    if key in _cache: return _cache[key]
    kind,name=key.split(":")
    if kind=="xml":
        r=etree.parse(f"{D}/xml/{name}.xml",etree.XMLParser(recover=True,huge_tree=True)).getroot()
        for b in r.xpath(".//ref-list"): b.getparent().remove(b)
        t="".join(r.itertext())
    elif kind=="page":
        t=open(f"{D}/read/{'lee2023_passages' if name=='lee2023' else name}.txt",encoding="utf8").read()
    else:
        import docx
        t=" ".join(p.text for p in docx.Document(f"{D}/files/{name}/NIHMS1773242-supplement-1.docx").paragraphs)
    _cache[key]=uni(t); return _cache[key]

# names that contain digits but are not values
NAMES=(r"APOE\d(?:/\d)?|ApoE\d(?:/\d)?|NHE\d|LAMP1|V0a1|V0D1|Neuro-2a|KOLF2\.1J|UCI5|DND-\d+|Alexa Fluor \d+|P\d+\.F\d+|\(PMID \d+\)"
       r"|\(10\.\d+/\S+?\)|\(?Fig \d+[A-Z]?\)?|reference 23|pairs? \d(?: and \d)?")
def nums(t): return re.findall(r"(?<![A-Za-z\d.])\d+(?:\.\d+)?(?:e-?\d+)?",re.sub(NAMES," ",t))
def at(axis,y):
    (y0,v0),(y1,v1)=axis; return v0+(y-y0)*(v1-v0)/(y1-y0)
def reading(e):
    out=[]
    for q3,q4 in e.get("pairs") or [(e["e3"],e["e4"])]:
        a,b=at(e["axis"],q3),at(e["axis"],q4); out.append({"diff":b-a,"ratio":b/a,"lower":100*(1-b/a)}[e["kind"]])
    return sum(out)/len(out)
paper={p["id"]:p for p in PAPERS}

def check(findings):
    bad=0; out=[]; count=dict(quotes=0,strings=0,numbers=0,eye=0); quotes={}
    for f in findings:
        pp=paper[f["id"].split(".")[0]]; prob=[]; cov=""
        if f["quote"]!="N/A":
            count["quotes"]+=1; quotes.setdefault(pp["id"],[]).append(f["quote"]); cov+=" "+f["quote"]
            if uni(f["quote"]) not in source(pp["src"]): prob.append("QUOTE NOT FOUND")
            if not pp["open_quote"] and len(f["quote"].split())>=15: prob.append("quote too long for the licence")
        for where,anchor,window,must in f["checks"]:
            t=source(pp["src"] if where=="main" else where); i=t.find(uni(anchor))
            if i<0: prob.append(f"anchor not found: {anchor}"); continue
            seg=squeeze(t[i:i+len(uni(anchor))+window])
            for m in must:
                count["strings"]+=1; cov+=" "+m
                if squeeze(m) not in seg: prob.append(f"not behind '{anchor[:30]}': {m}")
        if "stars" in f:
            st=f["stars"]; ns=st[0]=="ns"; keys=st[1:3] if ns else st[1:2]; legend=source(st[2]) if not ns and len(st)>2 else source(pp["src"])
            for k in keys:
                count["strings"]+=1; cov+=" "+k
                if squeeze(k) not in squeeze(legend): prob.append(f"star key not in legend: {k}")
            if not ns and "<"+re.search(r"<\s*([\d.]+)",st[1]).group(1)!=f["p"][0]: prob.append(f"P {f['p'][0]} does not fit the star key {st[1]}")
        if "derived" in f:
            v,a,b=f["derived"]; cov+=" "+v
            if abs(float(a)-float(b)-float(v))>1e-9: prob.append("subtraction wrong")
        if "derived_pct" in f:
            v,a,b=f["derived_pct"]; cov+=" "+v
            if abs(100*(1-float(a)/float(b))-float(v))>0.51: prob.append("percentage wrong")
        if "est" in f:
            r=reading(f["est"]); m=re.search(r"-?\d+(?:\.(\d+))?",f["eff"][0]); got=float(m.group()); cov+=" %g"%abs(got)
            if abs(got-r)>0.51*10**-len(m.group(1) or ""): prob.append(f"figure reading gives {r:.3f}, cell says {got}")
        count["eye"]+=len(f.get("panel",[])); cov+=" "+" ".join(f.get("panel",[]))
        c=uni(cov); have=set(re.findall(r"\d+(?:\.\d+)?",re.sub(NAMES," ",c)))|{f"{a}e-{b}" for a,b in re.findall(r"(\d+(?:\.\d+)?)×10-(\d+)",c)}
        have|={str(v) for w,v in dict(two=2,three=3,Three=3,four=4).items() if re.search(rf"\b{w}\b",c)}
        for cell in (f["eff"][0],f["p"][0],f["n"][0]):
            for x in re.findall(r"\d+(?:\.\d+)?(?:e-?\d+)?",cell):
                count["numbers"]+=1
                if x not in have and cell!=">0.05": prob.append(f"cell value {cell} not covered")
        if re.search(r"\d",f["p"][0]) and "stars" not in f:      # a P value must stand in the paper as a P value
            v=re.escape(re.sub(r"[<>~]","",f["p"][0]))
            if not re.search(r"p[=<>]"+v+r"(?!\d)",squeeze(cov).lower()): prob.append(f"{f['p'][0]} is not printed as a P value")
        for x in nums(f["desc"]+" "+f["system"]+" "+f["summary"]):
            count["numbers"]+=1
            if x not in have: prob.append(f"number {x} in the text of the line not covered")
        bad+=bool(prob); out.append((f["id"],f["dir"],"OK" if not prob else "PROBLEM: "+" | ".join(prob)))
    for i,q in quotes.items():
        if not paper[i]["open_quote"] and len(q)>1: bad+=1; out.append((i,"","PROBLEM: more than one quote from a paper without an open licence"))
    return bad,out,count

if __name__=="__main__":
    bad,out,c=check(FINDINGS)
    for o in out: print("%-7s %-8s %s"%o)
    print(f"{len(FINDINGS)} findings from {len(PAPERS)} papers: {c['quotes']} quotes compared, {c['strings']} strings looked up at the named place, "
          f"{c['numbers']} numbers covered ({c['eye']} values rest on a look at the picture only); lines with a problem: {bad}")
    sys.exit(1 if bad else 0)
