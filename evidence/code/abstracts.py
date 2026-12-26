"""abstracts.py - for the records without readable full text: read title and abstract, keep those that name APOE4 and an acidity word"""
import json,os,glob,re,time,urllib.request
from lxml import etree
C=json.load(open("work/candidates.json")); have={os.path.basename(x)[:-4] for x in glob.glob("xml/*.xml")}
no=[c for c in C if (c.get("pmcid") or "") not in have and not (c["key"].startswith("PPR:") and c["key"].split(":")[1] in have)]
UA={"User-Agent":"python-urllib literature search"}
get=lambda u: urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
A={}
ids=[str(c["pmid"]) for c in no if c.get("pmid")]
if ids:
    r=etree.fromstring(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="+",".join(ids)))
    for a in r.xpath("//PubmedArticle|//PubmedBookArticle"):
        A[a.findtext(".//PMID")]=(" ".join("".join(x.itertext()) for x in a.xpath(".//Abstract/AbstractText")),[x.text for x in a.xpath(".//PublicationType")])
for c in no:
    if not c.get("pmid"):
        k=c["key"].split(":")[-1]; time.sleep(0.4)
        try:
            d=json.loads(get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=EXT_ID:{k}"))["resultList"]["result"]
            if d: A[c["key"]]=(re.sub(r"<[^>]+>"," ",d[0].get("abstractText") or ""),[d[0].get("pubTypeList",{}).get("pubType") if isinstance(d[0].get("pubTypeList"),dict) else ""])
        except Exception as e: print("ERR",k,e)
E4=re.compile(r"apo\s?-?e?\s?[-(]*\s*(?:ε|ɛ|e|epsilon)?\s?-?4|ε4|ɛ4|\bE4\b",re.I); AC=re.compile(r"\bpH\b|acidif|acidic|acidity|alkalini|NHE\d|SLC9A|V-ATPase|ATP6V|LysoTracker|LysoSensor|proton",re.I)
out=[]; empty=0; rev=0
for c in no:
    ab,ty=A.get(str(c.get("pmid")) if c.get("pmid") else c["key"],("",[])); 
    if not ab: empty+=1
    t=(c.get("title") or "")+". "+ab; isrev=any("eview" in str(x) for x in ty); rev+=isrev
    if AC.search(t) and E4.search(t): out.append((isrev,c.get("pmid") or c["key"],c.get("year"),c.get("title"),[s for s in re.split(r"(?<=[.;])\s",ab) if AC.search(s)][:3]))
print(f"no full text: {len(no)}; abstracts read: {len(no)-empty}; no abstract: {empty}; reviews among them: {rev}; naming APOE4 and acidity: {len(out)}")
json.dump(out,open("work/abstract_hits.json","w"))
for o in sorted(out,key=lambda x:x[0]): print(("REVIEW " if o[0] else "- "),o[1],o[2],(o[3] or "")[:110],"||"," / ".join(s[:230] for s in o[4]))
