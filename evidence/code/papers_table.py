"""papers_table.py - evidence/papers.md: papers used and papers left out, with licence and reason (titles, years, DOIs from the search records)"""
import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from records import PAPERS,FINDINGS
from lxml import etree
C=json.load(open("work/candidates.json"))
def rec(k):
    for c in C:
        if k in (c.get("pmid"),c.get("pmcid"),c.get("key"),(c.get("key") or "").split(":")[-1]): return c
    return {}
def lic(pmcid):
    f=f"xml/{pmcid}.xml"
    if not pmcid or not os.path.exists(f): return "full text not open to us"
    r=etree.parse(f,etree.XMLParser(recover=True,huge_tree=True)).getroot(); t=" ".join("".join(x.itertext())+" "+" ".join(x.attrib.values()) for x in r.xpath("//permissions"))
    t+=" "+" ".join(x.get("{http://www.w3.org/1999/xlink}href") or "" for x in r.xpath("//permissions//ext-link"))
    m=re.search(r"creativecommons\.org/(licenses/([a-z-]+)/([\d.]+)|publicdomain/zero)",t)
    return (("CC "+m.group(2).upper()+" "+m.group(3)) if m.group(2) else "CC0") if m else "no Creative Commons licence stated in PMC"
OUT=[ # key, reason
("30375977","Changes endosome pH through NHE6 and follows receptor traffic; no pH measured in APOE4 against APOE3 cells."),
("34617884","NHE6 removed in mice with human APOE; plaques, glia and receptor traffic measured, no pH of APOE4 against APOE3."),
("29567836","Shows how histone deacetylases set endosome and lysosome pH; no APOE4 against APOE3 comparison."),
("41933339","NHE6 and HDAC4 in 2026; no cells with APOE4, no comparison with APOE3."),
("37594184","Proton pump transcripts in the hippocampus of 18-month-old APOE4 mice (bulk tissue, old animals); the statement is about non-aged cells."),
("27340853","Proton pump subunit in bulk cortex; no pH, no difference between APOE3 and APOE4 (P = 0.671)."),
("34982109","Place of tagged ApoE in a kidney cell line; no pH of vesicles."),
("40457456","Uptake of dextran with a pH dye used as a measure of uptake, not of pH."),
("33450186","One transcript related to the proton pump; no pH."),
("PMC5733017","Gene lists from brain tissue of aged mice; no pH."),
("PMC12642224","Proton pump genes in APOE4 combined with amyloid; no pH, no plain APOE4 against APOE3 comparison."),
("39532095","Uptake of ApoE particles marked with a pH dye; the dye reports uptake, no acidity of APOE4 against APOE3 cells is given."),
("PMC11520887","Dye used only to mark lysosomes in APOE4 cells with tau fibrils; no acidity value against APOE3."),
("PMC8758949","Human APOE4 astrocytes and lipids; no pH data found in the text."),
("PMC9340815","Human APOE4 cells, transcripts, matrix and lipids; no pH data found in the text."),
("42636814","Journal version of P8; the LysoSensor experiment of the preprint is no longer in it."),
("37873080","Preprint of P7; same figure, listed once. Used only for its correct star key."),
("PPR20176","Preprint of P1; same experiments. Used only for P and n of two supplementary panels."),
("41785939","Lysosome function in APOE4 fibroblasts (2026); full text not open to us, only the abstract was read. Could be added by somebody with access."),
("16298992","Lysosomes of a neuron-like cell line made neutral by drugs; no pH of APOE4 against APOE3 in the abstract; full text not open to us."),
("11162242","Path of ApoE3 and ApoE4 in human neurons and astrocytes (2001); no pH in the abstract; full text not open to us."),
("21699199","Purified ApoE at low pH in the test tube; no cells."),
("PPR1237392","Peptides that block the uptake of ApoE4; lysosome pH appears only as background in the abstract; full text not read."),
]
L=["# Papers","","## Used (11)","","| ID | Paper | Journal | DOI | PubMed ID | Licence | Rows: for / contradicting / no difference |","|---|---|---|---|---|---|---|"]
for p in PAPERS:
    d=[f["dir"] for f in FINDINGS if f["id"].split(".")[0]==p["id"]]
    L.append(f"| {p['id']} | {p['first']} | {p['journal']}{' (preprint)' if 'preprint' in p['type'] else ''} | {p['doi']} | {p['pmid']} | {p['licence']} | {d.count('for')} / {d.count('against')} / {d.count('none')} |")
L+=["","From papers under CC BY short passages are quoted. From every other paper at most one quote of fewer than 15 words is used; the other quote cells of these papers are `N/A`, which does not mean that the paper says nothing.","","## Looked at and left out","","| Paper | Year | DOI or ID | Licence | Reason |","|---|---|---|---|---|"]
miss=[]
for k,why in OUT:
    c=rec(k)
    if not c: miss.append(k)
    L.append(f"| {(c.get('title') or '?').rstrip('.')} | {c.get('year') or ''} | {c.get('doi') or c.get('pmid') or k} | {lic(c.get('pmcid'))} | {why} |")
L+=["","Review articles were not used, because they report no experiment of their own. The remaining records of the search named APOE4 and a lysosome or endosome word but held no measurement of acidity, of the proton leak (NHE6, NHE9) or of the proton pump in cells with APOE4 against APOE3."]
open(sys.argv[1],"w").write("\n".join(L)+"\n"); print("missing in records:",miss); print("\n".join(l[:230] for l in L[21:]))
