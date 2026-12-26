"""build.py TEMPLATE.xlsx OUT.xlsx - writes the working table into the organisers' template (labels and sheets untouched)."""
import sys,copy,openpyxl
from openpyxl.styles import Alignment
from records import HYPOTHESIS,PAPERS,FINDINGS
wb=openpyxl.load_workbook(sys.argv[1]); ws=wb["Submission"]
def num(s):
    try: return int(s) if s.isdigit() else float(s)
    except ValueError: return s
r=2; ws.cell(r,1).value=HYPOTHESIS
wrap=Alignment(wrap_text=True,vertical="top")
def put(row,vals):
    for c,v in enumerate(vals,1):
        x=ws.cell(row,c); x.value=v; x.alignment=wrap
put(2,[HYPOTHESIS])
for p in PAPERS:
    r+=1; put(r,[None,p["doi"],p["type"],int(p["pmid"]),p["id"]])
    for f in [f for f in FINDINGS if f["id"].split(".")[0]==p["id"]]:
        r+=1
        put(r,[None,None,None,None,f["id"],f["desc"],f["quote"],f["summary"],f["rel"],f["system"],f["loc"],f["eff"][0],f["eff"][1],num(f["p"][0]),f["p"][1],num(f["n"][0]),f["n"][1],int(f["cls"]),f["stg"]])
m=wb["Method"]; TODO="[to be filled by the author]"
V={"Team":TODO,"Team leader":"Jiachen Li","Team leader email":TODO,"Method URL":TODO,"Commit SHA":TODO,"Who did the work":"agent","Model and version":"claude-opus-5-6 (Claude Opus 5.6, run in Claude Code)"}
for row in range(1,m.max_row+1):
    k=str(m.cell(row,1).value or "").strip()
    if k in V: m.cell(row,2).value=V[k]
wb.save(sys.argv[2]); print("rows written:",r)
