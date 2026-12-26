"""check_ids.py - asks PubMed whether DOI and PubMed ID belong together and whether a paper was corrected or retracted"""
import json,urllib.request,re
from lxml import etree
from records import PAPERS
u="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="+",".join(p["pmid"] for p in PAPERS)
r=etree.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python-urllib literature search"}),timeout=40).read())
A={a.findtext("./MedlineCitation/PMID"):a for a in r.xpath("//PubmedArticle")}
for p in PAPERS:
    a=A[p["pmid"]]; doi=[x.text for x in a.xpath("./PubmedData/ArticleIdList/ArticleId[@IdType='doi']")]
    ty=[x.text for x in a.xpath(".//PublicationType")]; cc=[(c.get("RefType"),(c.findtext("PMID") or c.findtext("RefSource"))) for c in a.xpath(".//CommentsCorrections")]
    print(p["id"],p["pmid"],"DOI ok" if [d.lower() for d in doi]==[p["doi"].lower()] else "DOI DIFFERS %s"%doi,"|",a.findtext(".//ISOAbbreviation"),"|",(a.xpath("string(.//AuthorList/Author[1]/LastName)")),"|",", ".join(t for t in ty if t not in ("Journal Article",)),"|",[c for c in cc if c[0] not in ("Cites",)][:6])

# identifiers mentioned only in the text of the lines
import time
def epmc(q):
    time.sleep(0.5); u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&query="+urllib.request.quote(q)
    return [(r.get("source"),r.get("id"),r.get("doi"),r.get("title","")[:95]) for r in json.load(urllib.request.urlopen(u,timeout=40))["resultList"]["result"]][:2]
for what,q in (("preprint of P1",'DOI:"10.1101/243097"'),("journal version of P8","EXT_ID:42636814"),("correction of P11","EXT_ID:42446758")): print(what,epmc(q))
r=etree.fromstring(urllib.request.urlopen(u.split("&id=")[0]+"&id=37873080",timeout=40).read()); print("preprint of P7",r.findtext(".//PMID"),r.findtext(".//ISOAbbreviation"),(r.findtext(".//ArticleTitle") or "")[:95],[x.text for x in r.xpath(".//PubmedData/ArticleIdList/ArticleId[@IdType='pmc']")])
