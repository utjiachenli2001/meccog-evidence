import json,re,os,sys
from lxml import etree
C=json.load(open("work/candidates.json"))
E4=re.compile(r"(APO\s?E\s?[-–]?\s?(ε|ɛ|e|epsilon)?\s?4|\bE4\b|ε4|ɛ4|E4/E?4|E44|A4\b)",re.I)
PH=re.compile(r"(endosom\w* pH|lysosom\w* pH|\bpH\b[^.]{0,40}(endosom|lysosom|lumen|vesic)|(endosom|lysosom)\w*[^.]{0,60}(acidif|acidic|acidity|alkalin|\bpH\b)|acidif|alkalini|LysoTracker|LysoSensor|acridine orange|pHluorin|pHrodo|NHE6|SLC9A6|V-ATPase|vacuolar (H\+-)?ATPase|ATP6V|ATP6AP|luminal pH|proton)",re.I)
DIRECT=re.compile(r"((endosom|lysosom)\w*[^.]{0,80}(\bpH\b|acidif|acidity|alkalin)|(\bpH\b|acidif|acidity|alkalin)[^.]{0,80}(endosom|lysosom))",re.I)
def txt(e): return re.sub(r"\s+"," "," ".join(e.itertext())).strip()
rows=[]
for c in C:
    p=c.get("pmcid") or (c["key"].split(":")[1] if c["key"].startswith("PPR:") else None)
    f=f"xml/{p}.xml" if p else None
    abs_=re.sub(r"<[^>]+>","",c.get("abs") or "")
    ft=bool(f and os.path.exists(f))
    hits=[];direct=0
    if ft:
        try: t=etree.parse(f,etree.XMLParser(recover=True,huge_tree=True))
        except Exception as e: print("bad",f,e); continue
        for r in t.xpath("//ref-list"): r.getparent().remove(r)
        body=t.xpath("//body//p")+t.xpath("//fig//caption")+t.xpath("//table-wrap")
        for e in body:
            s=txt(e)
            for sent in re.split(r"(?<=[.;])\s+(?=[A-Z(])",s):
                if E4.search(sent) and PH.search(sent): hits.append(sent)
                if E4.search(sent) and DIRECT.search(sent): direct+=1
    a=len([1 for s in re.split(r"(?<=[.])\s+",abs_+" "+(c.get("title") or "")) if PH.search(s)])
    rows.append((direct,len(hits),a,ft,c,hits))
rows.sort(key=lambda r:(-r[0],-r[1],-r[2]))
json.dump([{"direct":r[0],"n":r[1],"abs":r[2],"ft":r[3],"key":r[4]["key"],"title":r[4].get("title"),"year":r[4].get("year"),"lic":r[4].get("lic"),"hits":r[5]} for r in rows],open("work/scan.json","w"),indent=1,ensure_ascii=False)
for r in rows:
    c=r[4]
    if r[0] or r[1]>=2 or r[2]>=1:
        rev="REV" if "review" in json.dumps(c.get("types") or "").lower() else ""
        print(r[0],r[1],r[2],"FT" if r[3] else "--",c["key"],c.get("pmcid"),c.get("year"),c.get("lic"),rev,(c.get("title") or "")[:105],sep=" | ")
print(len(rows),"records;",sum(r[3] for r in rows),"with full text")
