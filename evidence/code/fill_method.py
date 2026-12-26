"""fill_method.py - puts the author's own values on the Method sheet and saves the file that is uploaded.

  python fill_method.py IN.xlsx OUT.xlsx --team "TEAM" --email YOUR-EMAIL --url https://github.com/YOU/REPO --sha <git rev-parse HEAD> --who both

--who both   if a person really compared lines with the papers, otherwise --who agent
"""
import argparse,openpyxl
a=argparse.ArgumentParser(); a.add_argument("inp"); a.add_argument("out")
for k in ("team","email","url","sha"): a.add_argument("--"+k,required=True)
a.add_argument("--who",choices=["agent","both"],required=True); a=a.parse_args()
import re,sys
if any("[" in v for v in (a.team,a.email,a.url,a.sha)) or not re.fullmatch(r"[0-9a-f]{7,40}|N/A",a.sha) or not a.url.startswith("https://"):
    sys.exit("please give your real team name, e-mail, https address and commit SHA (7 to 40 characters 0-9 a-f)")
wb=openpyxl.load_workbook(a.inp); m=wb["Method"]
V={"Team":a.team,"Team leader email":a.email,"Method URL":a.url,"Commit SHA":a.sha,"Who did the work":a.who}
for row in range(1,m.max_row+1):
    k=str(m.cell(row,1).value or "").strip()
    if k in V: m.cell(row,2).value=V[k]
    if k: print(f"{k}: {m.cell(row,2).value}")
wb.save(a.out)
