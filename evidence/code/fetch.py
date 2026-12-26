"""Download the open full text (PubMed Central XML, NCBI E-utilities) of every candidate that has one and scan it for
paragraphs or legends that name both APOE4 and a pH-related measurement."""
import json,re,sys,time,os,urllib.request
from lxml import etree
UA={"User-Agent":"python-urllib literature search"}
C=json.load(open("work/candidates.json"))
EXTRA={"42182449":("PMC13192593","2026","Impaired lipoprotein secretion by APOE4 leads to lysosomal and mitochondrial dysfunction in human microglia."),
"37873080":("PMC10592882","2025","Lysosomal proteomics reveals mechanisms of neuronal apoE4-associated lysosomal dysfunction. (preprint)"),
"42239208":("PMC13228211","2026","APOE4 and INPP5D converge on membrane mechanics to regulate endocytosis in human astrocytes."),
"41292981":("PMC12642400","2025","Investigating the Effects of APOE Genotype on Intracellular Cholesterol and the Endolysosomal System in the Aging Mouse Brain."),
"42539043":("PMC13419530","2026","APOE4 disrupts the central dogma by arresting neuronal proteome dynamics."),
"42465338":("PMC13371097","2026","Trisomy 21 cerebral organoids exhibit Alzheimer's disease amyloid and apolipoprotein E co-pathologies."),
"41292846":("PMC12642224","2025","APOE4-Abeta synergy drives brain network dysfunction and neuronal lysosomal-ER proteostasis dysregulation"),
"41278977":("PMC12633476","2025","APOE3 astrocytes can rescue lipid abnormalities and dystrophic neurites of APOE4 human neurons."),
"39975381":("PMC11839026","2025","Cholesterol-mediated Lysosomal Dysfunction in APOE4 Astrocytes Promotes alpha-Synuclein Pathology in Human Brain Tissue."),
"38798644":("PMC11118681","2024","Cellular senescence induced by cholesterol accumulation is mediated by lysosomal ABCA1 in APOE4 and AD."),
"37905059":("PMC10615013","2023","Genome-wide association study identifies APOE and ZMIZ1 variants as mitophagy modifiers in Lewy body disease."),
"43060145":("PMC13779340","2026","Subcellular Spatial Profiling Unveils Links Between Neuritic Plaques with Selective Tau Vulnerability in Alzheimer's Disease."),
"40672496":("PMC12265776","2025","Medication exposure and neurodegenerative disease risk across national biobanks.")}
for c in C:
    k=c["key"].split(":")[1]
    if k in EXTRA and not c.get("title"): c["pmcid"],c["year"],c["title"]=EXTRA[k]; c["oa"]="?"
json.dump(C,open("work/candidates.json","w"),indent=1,ensure_ascii=False)
C.sort(key=lambda c:(c.get("oa")=="N", not any(q in ("PM1","PM2","PM3","PM4","EP1a","EP1b","EP2a","EP2b","EP3a","EP3b") for q in c["q"])))
def get(u,oa=True):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (404,400) or not oa: return None
            time.sleep(2+2*k)
        except Exception: time.sleep(2+2*k)
    return None
n=0
for c in C:
    p=c.get("pmcid")
    if not p and c["key"].startswith("PPR:"): p=c["key"].split(":")[1]
    if not p: continue
    f=f"xml/{p}.xml"
    if os.path.exists(f) or os.path.exists(f+".none"): continue
    b=get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={p[3:]}&retmode=xml") if p.startswith("PMC") else None; time.sleep(0.45)
    if b and b"<body" in b: open(f,"wb").write(b); n+=1
    else: open(f+".none","w").write("")
    if n%25==0: print("fetched",n,flush=True)
print("done, new files:",n)
