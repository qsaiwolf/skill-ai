#!/usr/bin/env python3
"""Zero-dependency Python stdlib client for PubMed, Europe PMC full-text XML, and ClinicalTrials.gov v2."""
import argparse
import json
import os
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

USER_AGENT = "Antigravity-MedicalEvidenceReader/1.0"
EUTILS_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EPMC_BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest"
CT_BASE = "https://clinicaltrials.gov/api/v2/studies"


def http_get(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_pubmed_xml(xml_text: str) -> list:
    root = ET.fromstring(xml_text)
    articles = []
    for art in root.findall(".//PubmedArticle"):
        pmid = art.findtext(".//MedlineCitation/PMID") or ""
        title = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
        journal = art.findtext(".//Journal/Title") or ""
        year = art.findtext(".//JournalIssue/PubDate/Year") or art.findtext(".//JournalIssue/PubDate/MedlineDate") or ""
        doi = ""
        pmcid = ""
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if aid.attrib.get("IdType") == "doi":
                doi = aid.text or ""
            elif aid.attrib.get("IdType") == "pmc":
                pmcid = aid.text or ""
        authors = []
        for au in art.findall(".//AuthorList/Author")[:5]:
            ln = au.findtext("LastName") or ""
            ini = au.findtext("Initials") or ""
            if ln:
                authors.append(f"{ln} {ini}".strip())
        abs_parts = []
        for ab in art.findall(".//Abstract/AbstractText"):
            lbl = ab.attrib.get("Label")
            txt = "".join(ab.itertext()).strip()
            abs_parts.append(f"{lbl}: {txt}" if lbl else txt)
        articles.append({
            "pmid": pmid,
            "pmcid": pmcid,
            "doi": doi,
            "title": title.strip(),
            "journal": journal,
            "year": year,
            "authors": authors,
            "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "",
            "abstract": "\n".join(abs_parts),
        })
    return articles


def parse_epmc_fulltext_sections(xml_text: str, max_chars_per_sec: int = 4000) -> dict:
    root = ET.fromstring(xml_text)
    sections = []
    for sec in root.findall(".//body/sec"):
        title = "".join(sec.find("title").itertext()).strip() if sec.find("title") is not None else "Section"
        paras = []
        for p in sec.findall(".//p"):
            txt = re.sub(r"\s+", " ", "".join(p.itertext())).strip()
            if txt:
                paras.append(txt)
        body = "\n".join(paras)
        if body:
            sections.append({"title": title, "text": body[:max_chars_per_sec]})
    return {"section_count": len(sections), "sections": sections}


def search_pubmed(query: str, max_results: int = 10, sort: str = "relevance") -> list:
    api_key = os.environ.get("NCBI_API_KEY", "")
    params = {"db": "pubmed", "term": query, "retmax": max_results, "sort": sort, "retmode": "json"}
    if api_key:
        params["api_key"] = api_key
    data = json.loads(http_get(f"{EUTILS_BASE}/esearch.fcgi?{urllib.parse.urlencode(params)}"))
    ids = data.get("esearchresult", {}).get("idlist", [])
    if not ids:
        return []
    return fetch_pmids(ids)


def fetch_pmids(ids: list) -> list:
    api_key = os.environ.get("NCBI_API_KEY", "")
    params = {"db": "pubmed", "id": ",".join(str(i) for i in ids[:20]), "retmode": "xml"}
    if api_key:
        params["api_key"] = api_key
    xml_text = http_get(f"{EUTILS_BASE}/efetch.fcgi?{urllib.parse.urlencode(params)}")
    return parse_pubmed_xml(xml_text)


def search_europepmc(query: str, max_results: int = 10, oa_only: bool = False) -> list:
    q = f"({query}) AND OPEN_ACCESS:y" if oa_only else query
    params = {"query": q, "format": "json", "pageSize": max_results, "resultType": "core"}
    data = json.loads(http_get(f"{EPMC_BASE}/search?{urllib.parse.urlencode(params)}"))
    out = []
    for r in data.get("resultList", {}).get("result", []):
        out.append({
            "pmid": r.get("pmid"),
            "pmcid": r.get("pmcid"),
            "doi": r.get("doi"),
            "title": r.get("title"),
            "year": r.get("pubYear"),
            "journal": r.get("journalTitle"),
            "is_open_access": r.get("isOpenAccess"),
            "cited_by_count": r.get("citedByCount"),
            "abstract": (r.get("abstractText") or "")[:1500],
        })
    return out


def fetch_fulltext(pmcid: str) -> dict:
    cid = pmcid.upper()
    if not cid.startswith("PMC"):
        cid = f"PMC{cid}"
    xml_text = http_get(f"{EPMC_BASE}/{cid}/fullTextXML")
    res = parse_epmc_fulltext_sections(xml_text)
    res["pmcid"] = cid
    return res


def search_trials(query: str, max_results: int = 10) -> list:
    params = {"query.term": query, "pageSize": max_results, "format": "json"}
    data = json.loads(http_get(f"{CT_BASE}?{urllib.parse.urlencode(params)}"))
    trials = []
    for st in data.get("studies", []):
        ps = st.get("protocolSection", {})
        idm = ps.get("identificationModule", {})
        stm = ps.get("statusModule", {})
        des = ps.get("designModule", {})
        trials.append({
            "nct_id": idm.get("nctId"),
            "title": idm.get("briefTitle"),
            "status": stm.get("overallStatus"),
            "study_type": des.get("studyType"),
            "phases": des.get("phases", []),
            "enrollment": des.get("enrollmentInfo", {}),
            "url": f"https://clinicaltrials.gov/study/{idm.get('nctId')}",
        })
    return trials


def main():
    p = argparse.ArgumentParser(description="Medical Evidence Retriever & Full-Text Reader")
    sub = p.add_subparsers(dest="cmd", required=True)

    pm = sub.add_parser("pubmed")
    pm.add_argument("--query", required=True)
    pm.add_argument("--max-results", type=int, default=10)
    pm.add_argument("--sort", choices=["relevance", "pub+date"], default="relevance")

    pi = sub.add_parser("pmid")
    pi.add_argument("--ids", nargs="+", required=True)

    ep = sub.add_parser("europepmc")
    ep.add_argument("--query", required=True)
    ep.add_argument("--max-results", type=int, default=10)
    ep.add_argument("--oa-only", action="store_true")

    ft = sub.add_parser("fulltext")
    ft.add_argument("--pmcid", required=True)

    tr = sub.add_parser("trials")
    tr.add_argument("--query", required=True)
    tr.add_argument("--max-results", type=int, default=10)

    args = p.parse_args()
    if args.cmd == "pubmed":
        res = search_pubmed(args.query, args.max_results, args.sort)
    elif args.cmd == "pmid":
        res = fetch_pmids(args.ids)
    elif args.cmd == "europepmc":
        res = search_europepmc(args.query, args.max_results, args.oa_only)
    elif args.cmd == "fulltext":
        res = fetch_fulltext(args.pmcid)
    elif args.cmd == "trials":
        res = search_trials(args.query, args.max_results)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
