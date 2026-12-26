"""checklist.py OUT.md - the list for the check by hand, written from records.py"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from records import PAPERS,FINDINGS
A="https://pmc.ncbi.nlm.nih.gov/articles/"; SUP="https://pmc.ncbi.nlm.nih.gov/articles/instance/6048470/bin/pnas.1801612115.sapp.pdf"
F={"P1.F1":("图 3",A+"PMC6048470/figure/fig03/"),"P1.F2":("补充 PDF（要自己点开）",SUP),"P1.F3":("图 3",A+"PMC6048470/figure/fig03/"),"P1.F4":("图 4",A+"PMC6048470/figure/fig04/"),
"P1.F5":("补充 PDF（要自己点开）",SUP),"P1.F6":("图 5",A+"PMC6048470/figure/fig05/"),"P1.F7":("补充 PDF（要自己点开）",SUP),"P1.F8":("补充 PDF（要自己点开）",SUP),
"P2.F1":("图 5",A+"PMC12447338/figure/fig5/"),"P3.F1":("图 3",A+"PMC13192593/figure/F3/"),"P3.F2":("图 3",A+"PMC13192593/figure/F3/"),"P3.F3":("图 7",A+"PMC13192593/figure/F7/"),"P3.F4":("图 7",A+"PMC13192593/figure/F7/"),
"P4.F1":("图 3",A+"PMC10112969/figure/JCS259875F3/"),"P5.F1":("图 4",A+"PMC7285605/figure/Fig4/"),"P5.F2":("图 4",A+"PMC7285605/figure/Fig4/"),
"P6.F1":("论文页面，补充文件在页面最下方",A+"PMC8934202/#:~:text=Supplementary%20Material"),"P6.F2":("论文页面，补充文件在页面最下方",A+"PMC8934202/#:~:text=Supplementary%20Material"),
"P7.F1":("图 1",A+"PMC12758178/figure/f0001/"),"P7.F2":("图 1",A+"PMC12758178/figure/f0001/"),"P8.F1":("Extended Data 图 3",A+"PMC11839026/figure/F7/"),
"P9.F1":("论文 PDF 在这个页面的 File Downloads 里","https://scholar.dgist.ac.kr/handle/20.500.11750/46661"),"P10.F1":("图 4",A+"PMC12357307/figure/fig4/"),"P11.F1":("图 4",A+"PMC13260029/figure/Fig4/")}
LOOK={
"P1.F1":"图 3B：红柱上印着 6.21（APOE3），蓝柱上印着 5.37（APOE4），相差 0.84。图注：P = 0.0037，n = 3。",
"P1.F2":"正文这一句（A similar acidification …）。表里没有 P 和 n，因为补充 PDF 我没打开。你打开后看图 S2E，可以把 P 和 n 补上。",
"P1.F3":"图 3C：红柱 4.08，蓝柱 5.20，相差 1.12。图注：>1 pH unit，P = 0.0009，n = 3。",
"P1.F4":"图 4C 的图注：~45% lower，P = 0.0009，n = 4。",
"P1.F5":"正文这一句（Like monensin, NHE6 alkalinized …）。图在补充 PDF 的 S6H，P 和 n 可以补。",
"P1.F6":"图 5D：DMSO 约 5.7，TSA 约 6.9，相差约 1.1（用眼睛读的）。图注：P = 0.0014，n = 3。",
"P1.F7":"正文这一句里的 V0a1 subunit (∼67%)。图在补充 PDF 的 S5F，P 和 n 可以补。",
"P1.F8":"同一句里的 NHE9 (∼70% lower)。图也是 S5F。",
"P2.F1":"图 5F：橙色盒子（ApoE4）中间的线比白色盒子低，两对细胞都是。染料比值低 = pH 高。图注：p < 0.01，n = 3。约 0.89 和 0.81 是用程序量的。",
"P3.F1":"图 3G 最左边两组：都在 5.2 附近，上面标 ns（无显著差别）。",
"P3.F2":"图 3G 中间两组（+debris）：约 5.05 和 5.13，之间标一颗星。",
"P3.F3":"图 7M 右边两组（+debris）：约 5.24 和 5.40，之间标四颗星。",
"P3.F4":"图 7M 左边两组：约 5.30 和 5.29，这两组之间没有画检验线。",
"P4.F1":"图 3C：四组几乎一样高。图注：showed no difference in lysosomal pH。",
"P5.F1":"图 4g：绿柱（APOE4）略高，标三颗星。正文：0.14 pH units。",
"P5.F2":"图 4f：橙柱 1.0，绿柱约 1.24，标一颗星。",
"P6.F1":"补充文件里的 Supplementary Figure 3 c：E4 比 E3 低，标一颗星。图注：adj. p = 0.01，d = -2.2，n = 4。",
"P6.F2":"同一张图 c：E3 M+ 和 E4 M+ 之间标 ns。图注：adj. p = 0.1，d = 2.4，区间 0.4 到 4.2。",
"P7.F1":"正文：pH = 5.86 和 pH = 4.30。图 1E：右边两根柱子之间标两颗星。",
"P7.F2":"图 1A 最左边两根柱子：1.0 和约 0.43，标四颗星。",
"P8.F1":"图 3e 中间一对（Donor #2）：100 和约 49，标两颗星。正文：p = 0.002。",
"P9.F1":"PDF 第 6 页（印的页码是 5）图 3G：约 41 和约 55，标四颗星。",
"P10.F1":"图 4 图注里 J-K 那一段：p = 0.0059 (35.6% mean difference)，N (embryo) = 6，E3 = 0.392，E4 = 0.273。",
"P11.F1":"图 4D：白柱约 101，黑柱约 27，标一颗星。"}
D={"for":"支持","against":"反对","none":"无差别"}
eye={f["id"] for f in FINDINGS if f.get("panel") or f["eff"][0].startswith("~") or f["id"]=="P1.F3"}
o=["# 核对清单（24 行）","",
"怎么用：每一行是表格里的一条发现。点第一个链接，浏览器（Chrome 或 Safari）会跳到那句话；点第二个链接看图。只对三件事：方向对不对，数字对不对，地方对不对。有错就改 `meccog_H1_endosome_pH.xlsx` 里同一个编号的那一行。","",
"建议顺序：先做标 ★ 的 8 行（最重要），再做其余的，至少做 20 行。标【看图】的数字只印在图上或是从图上量的，程序查不了，只能靠眼睛。","",
"几个词：内体 = 细胞里运东西的小泡；溶酶体 = 分解垃圾的小泡；pH 越低越酸；APOE3 和 APOE4 = 同一个基因的两种版本；n = 重复次数；星号 = 差别显著的程度。","",
"假设是：在某些人的脑细胞里，APOE4 让内体更酸（pH 更低）。支持 = 结果同方向；反对 = 结果反方向。",""]
STAR={"P1.F1","P1.F3","P2.F1","P3.F1","P3.F2","P3.F3","P4.F1","P7.F1"}
for p in PAPERS:
    u=A+p["pmcid"]+"/" if p["pmcid"] else "https://doi.org/"+p["doi"]
    o+=[f"## {p['id']} {p['first']}, {p['journal']} — [论文]({u})",""]
    for f in [f for f in FINDINGS if f["id"].split(".")[0]==p["id"]]:
        n,l=F[f["id"]]; first="" if f["link"]==l else f"[那句话]({f['link']}) · "
        o+=[f"**{f['id']} {D[f['dir']]}**{' ★' if f['id'] in STAR else ''}{' 【看图】' if f['id'] in eye else ''} {f['zh']}",
            f"- 打开：{first}[{n}]({l})",f"- 看哪里：{LOOK[f['id']]}",
            f"- 表里写的：{f['loc']}；大小 `{f['eff'][0]}`；P `{f['p'][0]}`；n `{f['n'][0]}`","- [ ] 对　- [ ] 不对，改成：",""]
open(sys.argv[1],"w").write("\n".join(o)+"\n"); print(len(FINDINGS),"lines;",len(eye),"with a value to look at in the picture;",sum(len(x) for x in o),"characters")
assert set(F)==set(LOOK)=={f["id"] for f in FINDINGS}
