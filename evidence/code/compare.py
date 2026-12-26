"""compare.py - first reading (first_reading.json) against second reading (second_reading.tsv), cell by cell.
Readings from a figure count as equal within 0.02 pH units, 0.02x or 2 percentage points; relevance within less than 0.1;
the place counts as equal when figure and panel overlap."""
import json,csv,re
A={r["id"]:r for r in json.load(open("first_reading.json"))}; B={r["id"]:r for r in csv.DictReader(open("second_reading.tsv"),delimiter="\t")}
num=lambda s: float(re.search(r"-?\d+(?:\.\d+)?",s).group())
def same(c,a,b):
    a,b=str(a),str(b)
    if a==b: return True
    if c=="rel": return abs(float(a)-float(b))<0.0999
    if c=="eff" and a.startswith("~") and b.startswith("~"): return re.sub(r"[-\d.]+","",a)==re.sub(r"[-\d.]+","",b) and abs(num(a)-num(b))<=(2 if "%" in a else 0.0201)
    if c=="loc": return a.split("-")[0][:-1]==b[:-1] and b[-1] in a
    return False
cols=["dir","eff","eff_src","p","p_src","n","n_src","loc","cls","stg","rel"]; tot={c:0 for c in cols}; lines=set(); common=[i for i in A if i in B]
for i in common:
    for c in cols:
        if not same(c,A[i][c],B[i][c]): tot[c]+=1; lines.add(i); print(f"{i:7s} {c:8s} first: {A[i][c]}   second: {B[i][c]}")
n=len(common)
print(f"lines compared: {n}; cells compared: {n*len(cols)}; cells that differ: {sum(tot.values())} ({100*sum(tot.values())/(n*len(cols)):.1f}%); lines with a difference: {len(lines)} ({100*len(lines)/n:.0f}%)")
print("per column:",tot); print("lines only in the second reading (missed at first):",[i for i in B if i not in A]); print("lines dropped in the second reading:",[i for i in A if i not in B])
