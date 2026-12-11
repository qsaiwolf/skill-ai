---
name: medical-evidence-reader
description: Retrieve, verify, and deeply read peer-reviewed medical literature and clinical trials from PubMed, PubMed Central (PMC OA full text), Europe PMC, ClinicalTrials.gov, and CrossRef/OpenAlex. Includes PICO framing, GRADE evidence appraisal, and PRISMA/CONSORT/STROBE reporting quality checks.
---

# Medical Evidence Retrieval & Full-Text Agent Reader

Evidence-first clinical literature workflow + zero-dependency Python retrieval & full-text reader (`scripts/med_lit_fetch.py`).

## Authoritative Medical Sources Hierarchy
1. **Systematic Reviews & Clinical Guidelines:** Cochrane Library, PubMed (`Meta-Analysis[pt]`, `Systematic Review[pt]`, `Practice Guideline[pt]`).
2. **Randomized Controlled Trials (RCTs):** PubMed (`Randomized Controlled Trial[pt]`), ClinicalTrials.gov v2 API (`NCT...` protocols & results).
3. **Full-Text Open Access Articles:** Europe PMC REST API (`fullTextXML`), NCBI PMC (`efetch` XML), OpenAlex/Unpaywall OA links.
4. **Reference Verification:** CrossRef / PubMed PMID / DOI resolution — never cite a PMID, DOI, or sample size from memory.

## Clinical Appraisal Workflow
1. **Frame the Question (PICO):**
   - **P**opulation / Patient (age, diagnosis, stage, comorbidities)
   - **I**ntervention / Exposure (drug, dose, procedure, diagnostic index test)
   - **C**omparator (placebo, standard of care, active comparator)
   - **O**utcomes (mortality, morbidity, validated surrogate, adverse events)
2. **Retrieve & Read Full Text (Not Abstracts Alone):**
   - Search PubMed (`scripts/med_lit_fetch.py pubmed --query "..."`) with MeSH + Title/Abstract filters.
   - Fetch full structured abstracts (`scripts/med_lit_fetch.py pmid --ids ...`).
   - Pull **Open-Access Full Text** sections (`Methods`, `Results`, `Discussion`, `Limitations`) via Europe PMC (`scripts/med_lit_fetch.py fulltext --pmcid PMC...`).
   - Query active/completed trials (`scripts/med_lit_fetch.py trials --query "..."`).
3. **Appraise Evidence Quality (GRADE & Reporting Guidelines):**
   - **GRADE:** Check Risk of Bias, Inconsistency ($I^2$), Indirectness, Imprecision (CI width / sample size), Publication Bias.
   - **Guidelines:** Match study design to CONSORT (RCTs), PRISMA 2020 (systematic reviews), STROBE (observational), STARD (diagnostic accuracy), TRIPOD+AI (clinical AI prediction).
4. **Strict Clinical Grounding Rules:**
   - Distinguish statistical significance ($p$-value) from clinical significance (ARR, NNT, MCID, 95% CI).
   - Flag conflicts of interest, industry funding, small sample sizes, and surrogate-only endpoints.
   - State clearly that literature synthesis supports research/clinical education and does not replace licensed medical judgment.

## CLI Usage
```bash
python scripts/med_lit_fetch.py pubmed --query '"atrial fibrillation"[MeSH] AND "anticoagulants"[MeSH]' --max-results 10
python scripts/med_lit_fetch.py pmid --ids 39466269
python scripts/med_lit_fetch.py europepmc --query "SGLT2 inhibitors heart failure" --oa-only --max-results 5
python scripts/med_lit_fetch.py fulltext --pmcid PMC10824532
python scripts/med_lit_fetch.py trials --query "tirzepatide MASH" --max-results 5
```
