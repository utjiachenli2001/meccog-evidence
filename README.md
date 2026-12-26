# MecCog Step 1 evidence archive

## Status

This private archive documents an unregistered draft. No team has registered and no entry has been submitted. There is no submission date. The recorded work category is `agent`. No human has compared the findings with the papers.

The draft addresses the following hypothesis.

> Lower endosome pH. "In some types of non-Alzheimer's, non-aged human brain cells, for example astrocytes, APOE4 causes reduced endosome pH compared with APOE3."

The companion spreadsheet contains 11 papers and 24 findings. Nine support the statement, eleven oppose it and four report no difference. This archive contains the method and evidence files. The workbook is kept separately.

## 1. Who did the work

A Claude agent searched the literature, read papers and figures, selected the findings, drafted the rows, wrote the checking programs and prepared the original method notes. Another Claude agent prepared the challenge notes, issued instructions and received the files. That agent took no part in searching or reading papers.

This archive assigns no human authorship, team leadership or institutional affiliation. The name in the historical workbook generator is an unconfirmed template value.

## 2. Model and version

The original method notes identify Claude Opus 5.6 (`claude-opus-5-6`) in Claude Code on 25 December 2026 as the model that prepared the scientific rows. Later, Codex prepared this private package by editing the README and copying the evidence directory intact. Packaging did not change any scientific row, perform another literature search or add an independent review.

## 3. How papers were found

PubMed (E-utilities) and Europe PMC (REST interface) were searched on 25 December 2026 with 24 queries. Every query, its time and its number of hits are in `evidence/queries.tsv`. All queries combine a set of spellings of APOE4 with other words:

- PubMed, title and abstract: endosome or lysosome with pH words (18 hits), NHE6 and related exchangers (7), proton pump (13), pH dyes (4), named kinds of endosomes (21), lysosomes in brain cells (85).
- Europe PMC, full text or named sections: endosome pH (88, 35 and 53), lysosome pH in results, abstracts and figure legends (48, 30 and 46), NHE6 (15 and 19), proton pump (72 and 62), pH dyes (70 and 118), preprints (6).
- Citations: papers that cite the starting reference, PubMed ID 29946028 (82), papers that cite two studies on NHE6 and APOE4 (33), papers that cite six of the chosen papers (34).
- Last check: pH-sensitive transferrin or dextran (15), acidity words in cultured brain cells (12).

This gave 507 different records. The last three queries added only 4 new records and no new finding. The broad PubMed query on lysosomes in brain cells was the only one that found P8 and P9. The proton pump queries were of little use: 61 records came only from them and none of these was kept.

A program searched the 403 full texts for sentences that name APOE4 together with acidity, a pH dye, NHE6 or the proton pump. The agent read these passages, then the methods, legends and figures of the papers that were kept. We kept papers that compare APOE4 with APOE3 in living cells and measure the pH of endosomes, the acidity of a neighbouring compartment, or a protein that sets the pH of endosomes. Used and left-out papers are listed with reasons in `evidence/papers.md`.

## 4. How full text was obtained

Order: full text in PubMed Central through the NCBI E-utilities; the article page in a web browser; an open copy in a university repository (P9). Figures and one supplement came from the public PubMed Central collection of open-access articles.

Full text was reached for 403 of 507 records (79%). Of the other 104 records, 94 have an abstract; a program searched these abstracts, and the agent read the 18 that name APOE4 and a word for acidity. The full text of all 11 papers in the spreadsheet was available.

One part could not be opened: the supplement of P1. It concerns four rows (P1.F2, P1.F5, P1.F7, P1.F8). Their content is stated in the main text; their P value and sample size are `N/A` with `full_text_unavailable`. For P1.F7 and P1.F8 the authors' preprint prints both values. The rows mention them, but the cells stay `N/A`.

## 5. Review and validation

No person compared the rows with the source papers. The following checks were recorded by the original agent.

- **Quotes and numbers, by program** (`evidence/code/verify.py`). All 13 quotes were compared character by character with the full text. 111 short strings (values, P values, sample sizes, conditions) were looked up at the named place. Each of the 135 numbers in the rows is covered by a quote, by such a string, by a repeated calculation, or is marked as seen in the picture only (14 numbers). After repair no row has a problem. To test the program, 112 copies of rows were damaged on purpose, one word or one number each; the program noticed all 112.
- **Second reading.** The agent went through all rows again from the source passages and enlarged figure panels, filled a second table, and a program compared both tables: 22 rows, 242 cells. 10 cells differed (4.1%), in 6 rows (27%). Four effect sizes had been entered as `qualitative` although the figure shows a measurable value (in one case printed on the bars); their four source codes changed with them; one directness strength and one relevance value changed. Direction, P value, sample size, place and directness class did not differ. Two findings had been missed and were added (P1.F8 and P3.F4). Caveats were added in five rows (P1.F6, P6.F1, P6.F2, P9.F1, P10.F1). All differences were settled by looking at the paper once more. A last read of the finished sheet led to three changes of wording (P1.F2, P9.F1, P11.F1); in P11.F1 one word about the origin of the cells had no support in the paper.
- **Limit of this error rate.** Both readings come from the same model in the same session, and the first table was known during the second reading. 4.1% is therefore a lower limit.
- **Official format checker.** Section 5a of `evidence/checks.txt` records two format errors in the draft Method sheet. Section 5b records a successful `--strict` run on a separate copy with example values. The draft still needs the actual team, confirmed leader details, accessible method URL and commit revision. There is no validated final entry.

## 6. Anything else

**What the rows say together.** Only two papers measure the pH of endosomes in brain cells with APOE4 against APOE3, and they disagree: lower pH in astrocytes of mice that carry human APOE4 (P1), higher pH in human brain endothelial cells (P2). All other rows are indirect.

**"Some types of cells".** The statement claims an effect in some cell types. An opposite result in another cell type limits the statement and does not refute it. Such rows still start with CONTRADICTING, because their direction is opposite.

**Lysosomes are stand-ins.** Rows on lysosomes or on late endosomes together with lysosomes are class 3 with lower relevance. In P1 the endosomes become more acidic while the lysosomes of the same cells become less acidic, so one cannot be read as the other. Dye signals that are not converted to pH (LysoTracker, LysoSensor intensity) also grow with the number of acidic vesicles and are rated `5 very weak`.

**Proton pump and exchangers.** Rows on the amount of NHE6, NHE9 or a pump subunit say what this amount would predict. They do not measure pH.

**Left out on purpose:** reviews; brain tissue of old mice or of people with Alzheimer's disease (this includes the brain data in P1), because the statement names neither; experiments that change endosome pH but do not compare APOE4 with APOE3.

**Places where a paper is unclear:**
- P2 describes the cells of P1 as made from human stem cells; P1 itself describes mouse astrocytes with human APOE.
- P6: the methods and the panel title name different dyes for the calibration curve.
- P7: the star key of the published legend is misprinted; the key of the authors' preprint was used.
- P8: the journal version no longer contains this experiment.
- P10: the printed 35.6% fits the difference divided by the mean of both groups; the printed means give about 30% relative to APOE3.
- P11: one sentence of the legend contradicts the plot; the row follows the plot and the main text.

**Quotes.** From papers without an open licence we took at most one quote of fewer than 15 words. `N/A` in another quote cell of such a paper does not mean that the paper says nothing.

**Values with `~`** (12 rows) were measured on enlarged figures. For eight of them two readings exist; they agree within 0.02 pH units, 0.02x or 1 percentage point.

**Known weaknesses:** most experiments have only three repeats; the supplement of P1 was not seen; for 104 records only the abstract or the title was available to us; P3 and P8 are preprints.

---

## Code and prompts

The `evidence/` directory contains the following records.

- `queries.tsv`, `papers.md`, `checks.txt`: search log, papers used and left out, output of all checks.
- `code/search.py`, `search2.py`, `fetch.py`, `files.py`, `scan.py`, `abstracts.py`: search, download of texts and figures, scan of texts and abstracts.
- `code/records.py`: the working table with the place of every value.
- `code/verify.py`, `selftest.py`, `check_ids.py`: check of quotes and numbers, test of this check, check of DOIs and PubMed IDs.
- `code/measure.py`, `measure_boxplot.py`: heights of bars and medians in figures.
- `code/first_reading.json`, `second_reading.tsv`, `compare.py`: both readings and their comparison.
- `code/build.py`, `fill_method.py`, `papers_table.py`, `checklist.py`: spreadsheet and lists.

The full texts are not included because of copyright. `fetch.py` downloads those in PubMed Central; the pages of P1, its preprint and P9 were saved from the browser.

Instructions to the agent, shortened: "Read the rules, the template and the check program. Choose the statement with the clearest measured quantity. Search PubMed and Europe PMC with neutral queries and log every query. Keep papers with original experiments on exactly this statement and look on purpose for contrary and null results. For each finding read the methods, the legend and the figure. Every quote must be verbatim and every number must stand in the paper; write a program that checks this. Go through every line a second time as a sceptic and report the disagreements. Run the official check program."

## Rights

No code licence has been selected for this archive. Source publications retain their respective rights.
