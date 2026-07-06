"""
Aging pathway annotation for BEE.

The tagger maps paper titles and abstracts to aging-related biological themes.
"""

from __future__ import annotations

from typing import Dict, List

from bee.aging_terms import AGING_PATHWAYS, AGING_TERMS


def detect_aging_pathways(text: str) -> List[str]:
    """
    Detect aging pathway/topic tags using keyword matching.
    """
    text_lower = text.lower()
    tags = []

    for pathway, keywords in AGING_PATHWAYS.items():
        for keyword in keywords:
            if keyword.lower() in text_lower:
                tags.append(pathway)
                break

    return tags if tags else ["General aging biology"]


def aging_relevance_score(text: str) -> int:
    """
    Score how strongly a paper appears aging-related.
    This is intentionally simple and transparent for the MVP.
    """
    text_lower = text.lower()
    score = 0

    for term in AGING_TERMS:
        if term.lower() in text_lower:
            score += 2

    for pathway, keywords in AGING_PATHWAYS.items():
        for keyword in keywords:
            if keyword.lower() in text_lower:
                score += 1

    return score


def summarize_abstract_rule_based(abstract: str, max_chars: int = 700) -> str:
    """
    Free MVP summary:
    returns a concise abstract preview without any paid LLM call.
    """
    if not abstract:
        return "No abstract available."

    cleaned = " ".join(abstract.replace("\n", " ").split())

    if len(cleaned) <= max_chars:
        return cleaned

    return cleaned[:max_chars].rsplit(" ", 1)[0] + "..."


def annotate_paper(paper: Dict[str, str]) -> Dict[str, str]:
    """
    Add pathway tags, aging relevance score, and short summary to a paper record.
    """
    combined_text = f"{paper.get('title', '')} {paper.get('abstract', '')}"

    annotated = dict(paper)
    annotated["aging_pathways"] = detect_aging_pathways(combined_text)
    annotated["aging_relevance_score"] = aging_relevance_score(combined_text)
    annotated["summary"] = summarize_abstract_rule_based(paper.get("abstract", ""))

    return annotated