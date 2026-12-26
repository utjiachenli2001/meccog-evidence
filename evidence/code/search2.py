"""Second round of queries (citation chasing from the papers that were kept, and transferrin/dextran wordings).
Appends to work/queries.tsv and work/candidates.json."""
import json,time,urllib.parse,urllib.request,datetime
UA={"User-Agent":"python-urllib literature search"}
def get(url,tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=12) as r: return r.read()
        except Exception as e: err=e; time.sleep(1+2*k)
    raise err
EA='("APOE4" OR "ApoE4" OR "APOE ε4" OR "APOE ɛ4" OR "APOEε4" OR "APOE-ε4" OR "apolipoprotein E4" OR "APOE4/4")'
Q={
 "EP9 papers citing the kept papers, with pH words": '(CITES:32517777_MED OR CITES:35031484_MED OR CITES:41103078_MED OR CITES:36825945_MED OR CITES:40845853_MED OR CITES:37777962_MED) AND '+EA+' AND ("lysosomal pH" OR LysoSensor OR "endosomal pH" OR "lysosomal acidification" OR "endosomal acidification" OR "lysosomal acidity")',
 "EP10 transferrin or dextran with a pH dye": EA+' AND (RESULTS:"pH-sensitive" OR FIG:"pH-sensitive" OR RESULTS:"ratiometric" OR FIG:"ratiometric") AND (RESULTS:endosome OR RESULTS:endosomal OR RESULTS:lysosome OR RESULTS:lysosomal) AND (dextran OR transferrin)',
 "EP11 cultured brain cells with acidity words": EA+' AND (astrocytes OR microglia OR neurons) AND (RESULTS:"more acidic" OR RESULTS:"less acidic" OR RESULTS:"hyperacidification" OR RESULTS:"alkalinized" OR RESULTS:"deacidification" OR RESULTS:"de-acidified") AND (RESULTS:endosomes OR RESULTS:lysosomes OR RESULTS:endosomal OR RESULTS:lysosomal)',
}
C=json.load(open("work/candidates.json")); K={c["key"]:c for c in C}; new=0
now=lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
f=open("work/queries.tsv","a")
for name,q in Q.items():
    cur="*";got=[]
    while True:
        d=json.loads(get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode({"query":q,"format":"json","resultType":"lite","pageSize":100,"cursorMark":cur})))
        got+=d["resultList"]["result"]; nx=d.get("nextCursorMark"); time.sleep(0.5)
        if not nx or nx==cur or len(got)>=d["hitCount"]: break
        cur=nx
    f.write("\t".join((now(),"Europe PMC",name,q,str(d["hitCount"])))+"\n"); a=0
    for r in got:
        k=(r.get("source") or "MED")+":"+str(r.get("id"))
        if k not in K:
            K[k]={"key":k,"q":[],"pmid":r.get("pmid"),"pmcid":r.get("pmcid"),"doi":r.get("doi"),"title":r.get("title"),"year":r.get("pubYear"),"oa":r.get("isOpenAccess"),"journal":r.get("journalTitle")}; C.append(K[k]); a+=1
        q0=name.split()[0]
        if q0 not in K[k]["q"]: K[k]["q"].append(q0)
    print(name,d["hitCount"],"new:",a); new+=a
json.dump(C,open("work/candidates.json","w"),ensure_ascii=False,indent=0); print(len(C),"records, new",new)
