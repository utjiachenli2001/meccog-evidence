"""Run every literature query of the entry and log it with its number of hits.
Sources: PubMed (NCBI E-utilities) and Europe PMC (REST). No key, one request at a time."""
import json,time,urllib.parse,urllib.request,datetime
UA={"User-Agent":"python-urllib literature search"}
def get(url,tries=5):
    err=None
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=25) as r: return r.read()
        except Exception as e:
            err=e; time.sleep(2+3*k)
    raise err
APO='(APOE4 OR "ApoE4" OR "APOE-e4" OR "APOE e4" OR "APOE epsilon4" OR "APOE ε4" OR "APOE ɛ4" OR "apolipoprotein E4" OR "apoE epsilon4")'
PUB={
 "PM1 endosome/lysosome + pH words": APO+' AND (endosom*[tiab] OR endolysosom*[tiab] OR lysosom*[tiab] OR endocyt*[tiab]) AND (pH[tiab] OR acidif*[tiab] OR deacidif*[tiab] OR hyperacidif*[tiab] OR alkalin*[tiab] OR alkalis*[tiab] OR acidic[tiab] OR acidity[tiab] OR proton[tiab])',
 "PM2 NHE6 and other proton exchangers": APO+' AND (NHE6[tiab] OR SLC9A6[tiab] OR NHE9[tiab] OR SLC9A9[tiab] OR NHE5[tiab] OR NHE1[tiab] OR "Na+/H+ exchanger"[tiab] OR "sodium hydrogen exchanger"[tiab] OR "sodium/hydrogen exchanger"[tiab] OR "sodium-hydrogen exchanger"[tiab])',
 "PM3 proton pump": APO+' AND ("V-ATPase"[tiab] OR "vacuolar ATPase"[tiab] OR "vacuolar H+-ATPase"[tiab] OR "vacuolar-type"[tiab] OR "H+-ATPase"[tiab] OR ATP6V*[tiab] OR "proton pump"[tiab] OR bafilomycin[tiab])',
 "PM4 pH dyes": APO+' AND (LysoTracker[tiab] OR LysoSensor[tiab] OR "acridine orange"[tiab] OR pHrodo[tiab] OR pHluorin[tiab] OR "DQ-BSA"[tiab] OR "Magic Red"[tiab])',
 "PM5 named endosome kinds": APO+' AND ("early endosome"[tiab] OR "early endosomes"[tiab] OR "early endosomal"[tiab] OR "recycling endosome"[tiab] OR "recycling endosomes"[tiab] OR "late endosome"[tiab] OR "late endosomes"[tiab])',
 "PM6 lysosome in brain cells": APO+' AND (lysosom*[tiab] OR endolysosom*[tiab] OR "endo-lysosomal"[tiab] OR "endosomal-lysosomal"[tiab]) AND (astrocyt*[tiab] OR neuron*[tiab] OR microgli*[tiab] OR iPSC*[tiab] OR oligodendro*[tiab] OR pericyt*[tiab])',
}
EA='("APOE4" OR "ApoE4" OR "APOE ε4" OR "APOE ɛ4" OR "APOEε4" OR "APOE-ε4" OR "apolipoprotein E4" OR "APOE4/4")'
def sec(terms,sections=("TITLE","ABSTRACT","RESULTS","FIG")): return "("+" OR ".join(f"{s}:{t}" for s in sections for t in terms)+")"
EPM={
 "EP1a endosome pH, any part of the text": EA+' AND ("endosomal pH" OR "endosome pH" OR "endosomal acidification" OR "endosome acidification")',
 "EP1b endosome pH, other wordings, any part of the text": EA+' AND ("pH of endosomes" OR "acidification of endosomes" OR "endosomal alkalinization" OR "endosomal hyperacidification" OR "acidification of early endosomes")',
 "EP1c vesicle pH, any part of the text": EA+' AND ("vesicular pH" OR "luminal pH" OR "endosomal acidity") AND (endosome OR endosomal OR lysosome OR lysosomal)',
 "EP2a lysosome pH in the results": EA+' AND (RESULTS:"lysosomal pH" OR RESULTS:"lysosome pH" OR RESULTS:"lysosomal acidification" OR RESULTS:"lysosomal alkalinization" OR RESULTS:"lysosomal acidity" OR RESULTS:"endolysosomal pH")',
 "EP2b lysosome pH in the abstract": EA+' AND (ABSTRACT:"lysosomal pH" OR ABSTRACT:"lysosome pH" OR ABSTRACT:"lysosomal acidification" OR ABSTRACT:"lysosomal alkalinization" OR ABSTRACT:"lysosomal acidity" OR ABSTRACT:"endolysosomal pH" OR ABSTRACT:"lysosome acidification")',
 "EP2c lysosome pH in figure legends": EA+' AND (FIG:"lysosomal pH" OR FIG:"lysosome pH" OR FIG:"lysosomal acidification" OR FIG:"endolysosomal pH" OR FIG:"lysosomal acidity")',
 "EP3a NHE6 in results or abstract": EA+' AND (RESULTS:NHE6 OR ABSTRACT:NHE6 OR RESULTS:SLC9A6 OR ABSTRACT:SLC9A6)',
 "EP3b NHE6 in legends or title": EA+' AND (FIG:NHE6 OR TITLE:NHE6 OR FIG:SLC9A6)',
 "EP4a proton pump in results": EA+' AND (RESULTS:"V-ATPase" OR RESULTS:"vacuolar ATPase" OR RESULTS:ATP6V0A1 OR RESULTS:ATP6V1A OR RESULTS:ATP6V0D1 OR RESULTS:ATP6V1B2 OR RESULTS:ATP6V0C)',
 "EP4b proton pump in abstract or legends": EA+' AND (ABSTRACT:"V-ATPase" OR ABSTRACT:"vacuolar ATPase" OR FIG:"V-ATPase" OR FIG:ATP6V1A OR FIG:ATP6V0D1)',
 "EP5a pH dyes in results or abstract": EA+' AND (RESULTS:LysoTracker OR RESULTS:LysoSensor OR ABSTRACT:LysoTracker OR ABSTRACT:LysoSensor OR RESULTS:"acridine orange" OR RESULTS:pHluorin)',
 "EP5b pH dyes in legends": EA+' AND (FIG:LysoTracker OR FIG:LysoSensor OR FIG:"acridine orange" OR FIG:pHluorin OR FIG:pHrodo)',
 "EP6 papers citing the starting reference and naming APOE4": 'CITES:29946028_MED AND '+EA,
 "EP7 preprints: endosome or lysosome with pH words in the abstract": 'SRC:PPR AND '+EA+' AND (endosomal OR lysosomal OR lysosome OR endosome) AND (ABSTRACT:pH OR ABSTRACT:acidification OR ABSTRACT:acidic OR ABSTRACT:alkalinization OR ABSTRACT:NHE6 OR ABSTRACT:"V-ATPase")',
 "EP8 papers citing the two eLife papers on NHE6 and APOE4": '(CITES:30375977_MED OR CITES:34617884_MED) AND '+EA+' AND (NHE6 OR "endosomal pH" OR "endosome pH" OR acidification)',
}
def pubmed(q):
    ids=[];start=0
    while True:
        u="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"+urllib.parse.urlencode({"db":"pubmed","term":q,"retmode":"json","retmax":500,"retstart":start})
        d=json.loads(get(u))["esearchresult"]; time.sleep(0.6)
        ids+=d["idlist"]; n=int(d["count"]); start+=500
        if start>=n: return n,ids
def epmc(q,RT="lite"):
    out=[];cur="*"
    while True:
        u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode({"query":q,"format":"json","resultType":RT,"pageSize":100 if RT=="lite" else 25,"cursorMark":cur})
        d=json.loads(get(u)); time.sleep(0.6)
        out+=d["resultList"]["result"]; n=d["hitCount"]
        nx=d.get("nextCursorMark")
        if not nx or nx==cur or len(out)>=n: return n,out
        cur=nx
log=[];cand={}
def add(rec,q):
    key=(rec.get("source") or "MED")+":"+str(rec.get("id"))
    c=cand.setdefault(key,{"key":key,"q":[]})
    if q not in c["q"]: c["q"].append(q)
    for a,b in (("pmid","pmid"),("pmcid","pmcid"),("doi","doi"),("title","title"),("year","pubYear"),("oa","isOpenAccess"),("lic","license"),("epmc","inEPMC"),("abs","abstractText"),("types","pubTypeList")):
        if rec.get(b) is not None: c[a]=rec[b]
    c["journal"]=rec.get("journalTitle") or c.get("journal") or (rec.get("bookOrReportDetails") or {}).get("publisher")
now=lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")
pmids={}
for name,q in PUB.items():
    n,ids=pubmed(q); log.append((now(),"PubMed",name,q,n)); print(name,n,flush=True)
    for i in ids: pmids.setdefault(i,[]).append(name.split()[0])
for name,q in EPM.items():
    n,recs=epmc(q); log.append((now(),"Europe PMC",name,q,n)); print(name,n,len(recs),flush=True)
    for r in recs: add(r,name.split()[0])
for i,qs in pmids.items():
    for q in qs: add({"source":"MED","id":i,"pmid":i},q)
with open("work/queries.tsv","w") as f:
    f.write("time_utc\tsource\tname\tquery\thits\n")
    for r in log: f.write("\t".join(map(str,r))+"\n")
json.dump(list(cand.values()),open("work/candidates.json","w"),indent=1,ensure_ascii=False)
keys=[k for k,c in cand.items() if not c.get("title")]; print("unique records",len(cand),"- without details",len(keys),flush=True)
for k in range(0,len(keys),20):
    ch=keys[k:k+20]
    n,recs=epmc("SRC:MED AND ("+" OR ".join("EXT_ID:"+x.split(":")[1] for x in ch)+")")
    print(k,n,flush=True)
    for r in recs:
        kk=r["source"]+":"+r["id"]
        if kk in cand: add(r,cand[kk]["q"][0])
json.dump(list(cand.values()),open("work/candidates.json","w"),indent=1,ensure_ascii=False)
with open("work/queries.tsv","w") as f:
    f.write("time_utc\tsource\tname\tquery\thits\n")
    for r in log: f.write("\t".join(map(str,r))+"\n")
print("unique records",len(cand))
