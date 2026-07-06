"""
BEE: Biomarker Evidence Explorer

AI-powered evidence retrieval and pathway-aware literature synthesis
for aging biomarkers.

Free MVP:
- PubMed search
- aging-focused query expansion
- rule-based pathway tagging
- Markdown and CSV report generation
"""

from __future__ import annotations

import argparse

from bee.pubmed_tool import search_pubmed, fetch_pubmed_details, validate_molecule_query
from bee.pathway_tagger import annotate_paper
from bee.report_writer import save_outputs, sort_papers


def run_bee(
    molecule: str,
    max_papers: int = 10,
    sort_by: str = "relevance",
):
    molecule = validate_molecule_query(molecule)
    max_papers = min(max(1, max_papers), 20)

    pubmed_sort = "pub_date" if sort_by == "year" else "relevance"

    print(f"🐝 BEE is searching aging-related PubMed literature for: {molecule}")
    print(f"Max papers: {max_papers}")
    print(f"Sort mode: {sort_by}\n")

    pmids = search_pubmed(
        molecule=molecule,
        max_results=max_papers,
        sort=pubmed_sort,
    )

    if not pmids:
        print("No PubMed papers found for this aging-focused query.")
        return None, None

    papers = fetch_pubmed_details(pmids)
    annotated = [annotate_paper(paper) for paper in papers]
    sorted_papers = sort_papers(annotated, sort_by=sort_by)

    md_path, csv_path = save_outputs(
        molecule=molecule,
        papers=sorted_papers,
        output_dir="outputs",
        sort_by=sort_by,
    )

    print("✅ Done.")
    print(f"Markdown report: {md_path}")
    print(f"CSV report: {csv_path}")

    print("\nTop result:")
    top = sorted_papers[0]
    print(f"- {top.get('title')}")
    print(f"- Year: {top.get('year')}")
    print(f"- PMID: {top.get('pmid')}")
    print(f"- Aging score: {top.get('aging_relevance_score')}")
    print(f"- Pathways: {', '.join(top.get('aging_pathways', []))}")

    return md_path, csv_path


def main():
    parser = argparse.ArgumentParser(
        description="BEE: Aging-focused biomarker evidence explorer."
    )
    parser.add_argument(
        "--molecule",
        required=True,
        help="Biomarker, gene, protein, drug, or molecule name, e.g. GDF15, KLOTHO, Rapamycin.",
    )
    parser.add_argument(
        "--max_papers",
        type=int,
        default=10,
        help="Maximum number of PubMed papers to retrieve. Capped at 20.",
    )
    parser.add_argument(
        "--sort_by",
        choices=["relevance", "year", "pathway"],
        default="relevance",
        help="Sort papers by relevance, year, or pathway.",
    )

    args = parser.parse_args()

    run_bee(
        molecule=args.molecule,
        max_papers=args.max_papers,
        sort_by=args.sort_by,
    )


if __name__ == "__main__":
    main()