"""
PubMed search and fetch utilities for BEE.

Uses NCBI E-utilities:
- esearch: find PubMed IDs
- efetch: retrieve paper metadata and abstracts

No paid API key is required.
"""

from __future__ import annotations

import time
import xml.etree.ElementTree as ET
from typing import Dict, List

import requests

from bee.aging_terms import AGING_TERMS


BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


def build_aging_pubmed_query(molecule: str) -> str:
    """
    Build an aging-focused PubMed query for a biomarker, gene, protein, or molecule.
    """
    aging_query = " OR ".join([f'"{term}"' for term in AGING_TERMS])
    return f'("{molecule}") AND ({aging_query})'


def validate_molecule_query(molecule: str) -> str:
    """
    Basic security guardrails:
    - no empty query
    - length limit
    - blocks shell/control characters
    """
    molecule = molecule.strip()

    if not molecule:
        raise ValueError("Molecule query cannot be empty.")

    if len(molecule) > 100:
        raise ValueError("Molecule query is too long. Please use a shorter name.")

    blocked_chars = [";", "&", "|", "`", "$", ">", "<", "\\", "\n", "\r"]
    if any(char in molecule for char in blocked_chars):
        raise ValueError("Molecule query contains unsafe characters.")

    return molecule


def search_pubmed(
    molecule: str,
    max_results: int = 10,
    sort: str = "relevance",
) -> List[str]:
    """
    Search PubMed for aging-related papers about a molecule.

    Returns a list of PMIDs.
    """
    molecule = validate_molecule_query(molecule)
    max_results = min(max(1, int(max_results)), 20)

    if sort not in {"relevance", "pub_date"}:
        sort = "relevance"

    query = build_aging_pubmed_query(molecule)

    params = {
        "db": "pubmed",
        "term": query,
        "retmode": "json",
        "retmax": max_results,
        "sort": sort,
    }

    response = requests.get(
        f"{BASE_URL}/esearch.fcgi",
        params=params,
        timeout=30,
    )
    response.raise_for_status()

    data = response.json()
    return data.get("esearchresult", {}).get("idlist", [])


def _extract_abstract(article: ET.Element) -> str:
    abstract_parts = []

    for part in article.findall(".//AbstractText"):
        label = part.attrib.get("Label")
        text = "".join(part.itertext()).strip()

        if not text:
            continue

        if label:
            abstract_parts.append(f"{label}: {text}")
        else:
            abstract_parts.append(text)

    return " ".join(abstract_parts)


def _extract_authors(article: ET.Element, max_authors: int = 5) -> str:
    authors = []

    for author in article.findall(".//Author"):
        last = author.findtext("LastName")
        initials = author.findtext("Initials")

        if last and initials:
            authors.append(f"{last} {initials}")
        elif last:
            authors.append(last)

    if not authors:
        return "Unknown"

    if len(authors) > max_authors:
        return ", ".join(authors[:max_authors]) + ", et al."

    return ", ".join(authors)


def _extract_year(article: ET.Element) -> str:
    year = article.findtext(".//PubDate/Year")

    if year:
        return year

    medline_date = article.findtext(".//PubDate/MedlineDate")
    if medline_date:
        return medline_date[:4]

    return "Unknown"


def fetch_pubmed_details(pmids: List[str]) -> List[Dict[str, str]]:
    """
    Fetch metadata and abstracts for PubMed IDs.
    """
    if not pmids:
        return []

    # Be gentle with NCBI.
    time.sleep(0.34)

    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml",
    }

    response = requests.get(
        f"{BASE_URL}/efetch.fcgi",
        params=params,
        timeout=30,
    )
    response.raise_for_status()

    root = ET.fromstring(response.text)
    papers = []

    for article in root.findall(".//PubmedArticle"):
        pmid = article.findtext(".//PMID", default="").strip()
        title = "".join(article.find(".//ArticleTitle").itertext()).strip() if article.find(".//ArticleTitle") is not None else "No title"
        journal = article.findtext(".//Journal/Title", default="Unknown journal").strip()
        year = _extract_year(article)
        authors = _extract_authors(article)
        abstract = _extract_abstract(article)

        papers.append(
            {
                "pmid": pmid,
                "title": title,
                "year": year,
                "journal": journal,
                "authors": authors,
                "abstract": abstract,
                "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "",
            }
        )

    return papers