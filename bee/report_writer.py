"""
Report generation for BEE.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd


def sort_papers(papers: List[Dict], sort_by: str = "relevance") -> List[Dict]:
    """
    Sort annotated papers by relevance, year, or pathway.
    """
    if sort_by == "year":
        return sorted(
            papers,
            key=lambda x: str(x.get("year", "0")),
            reverse=True,
        )

    if sort_by == "pathway":
        return sorted(
            papers,
            key=lambda x: ", ".join(x.get("aging_pathways", [])),
        )

    return sorted(
        papers,
        key=lambda x: x.get("aging_relevance_score", 0),
        reverse=True,
    )


def build_markdown_report(
    molecule: str,
    papers: List[Dict],
    sort_by: str = "relevance",
) -> str:
    lines = []

    lines.append(f"# BEE Aging Biomarker Evidence Report: {molecule}\n")
    lines.append(
        "**BEE (Biomarker Evidence Explorer)** is an AI agent for aging-focused "
        "biomarker evidence retrieval and pathway-aware literature synthesis.\n"
    )
    lines.append(f"- **Input molecule/biomarker:** {molecule}")
    lines.append(f"- **Number of papers retrieved:** {len(papers)}")
    lines.append(f"- **Sorting mode:** {sort_by}\n")

    lines.append("## Summary Table\n")
    lines.append("| Rank | Year | PMID | Aging score | Pathway tags | Title |")
    lines.append("|---:|---|---|---:|---|---|")

    for i, paper in enumerate(papers, start=1):
        pathways = "; ".join(paper.get("aging_pathways", []))
        title = paper.get("title", "").replace("|", "\\|")
        pmid = paper.get("pmid", "")
        year = paper.get("year", "Unknown")
        score = paper.get("aging_relevance_score", 0)

        lines.append(
            f"| {i} | {year} | {pmid} | {score} | {pathways} | {title} |"
        )

    lines.append("\n---\n")
    lines.append("## Paper Details\n")

    for i, paper in enumerate(papers, start=1):
        pathways = ", ".join(paper.get("aging_pathways", []))

        lines.append(f"### {i}. {paper.get('title', 'No title')}")
        lines.append(f"- **Year:** {paper.get('year', 'Unknown')}")
        lines.append(f"- **Journal:** {paper.get('journal', 'Unknown')}")
        lines.append(f"- **Authors:** {paper.get('authors', 'Unknown')}")
        lines.append(f"- **PMID:** {paper.get('pmid', '')}")
        lines.append(f"- **PubMed URL:** {paper.get('pubmed_url', '')}")
        lines.append(f"- **Aging relevance score:** {paper.get('aging_relevance_score', 0)}")
        lines.append(f"- **Aging pathway tags:** {pathways}")
        lines.append(f"- **Evidence summary:** {paper.get('summary', '')}\n")

    lines.append("## Notes\n")
    lines.append(
        "This MVP uses transparent rule-based pathway annotation and abstract summarization. "
        "Future versions can add LLM-based synthesis, Hallmarks of Aging classification, "
        "evidence grading, and citation export.\n"
    )

    return "\n".join(lines)


def save_outputs(
    molecule: str,
    papers: List[Dict],
    output_dir: str = "outputs",
    sort_by: str = "relevance",
) -> Tuple[Path, Path]:
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    safe_name = molecule.replace(" ", "_").replace("/", "_")
    md_path = out_dir / f"{safe_name}_bee_report.md"
    csv_path = out_dir / f"{safe_name}_bee_report.csv"

    report = build_markdown_report(molecule, papers, sort_by=sort_by)
    md_path.write_text(report, encoding="utf-8")

    table_rows = []
    for paper in papers:
        table_rows.append(
            {
                "title": paper.get("title"),
                "year": paper.get("year"),
                "journal": paper.get("journal"),
                "authors": paper.get("authors"),
                "pmid": paper.get("pmid"),
                "pubmed_url": paper.get("pubmed_url"),
                "aging_relevance_score": paper.get("aging_relevance_score"),
                "aging_pathways": "; ".join(paper.get("aging_pathways", [])),
                "summary": paper.get("summary"),
            }
        )

    pd.DataFrame(table_rows).to_csv(csv_path, index=False)

    return md_path, csv_path