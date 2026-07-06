<div align="center">

# <img width="45" height="35" alt="logo-bee" src="https://github.com/user-attachments/assets/d9f028fa-ad76-404b-a8bd-974f5faa7f09" />  BEE: Biomarker Evidence Explorer     <img width="45" height="35" alt="logo-bee" src="https://github.com/user-attachments/assets/d9f028fa-ad76-404b-a8bd-974f5faa7f09" /> 

### AI-powered evidence retrieval and pathway-aware literature synthesis for aging biomarkers

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)]()
[![PubMed](https://img.shields.io/badge/Data-PubMed%20NCBI-green)]()
[![No API Key](https://img.shields.io/badge/Default-No%20API%20Key%20Required-yellow)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)]()

**From a molecule name to aging-focused PubMed evidence, pathway tags, and reproducible reports.**

</div>

<img width="1041" height="633" alt="site" src="https://github.com/user-attachments/assets/8c10d16d-61cb-4f9a-88db-eceb0c2cb6e6" />

---
## Main Section

Hi, I’m **BEE** — your **Biomarker Evidence Explorer**.

BEE is an AI-powered evidence retrieval tool for aging biomarker research. It helps researchers in the aging community answer a pragmatic question:

> Given a molecule goal, what aging-related evidence exists, and how can the evidences be organized by biological pathway?


BEE is:

| Core idea | Description |
|---|---|
| **1. Designed specifically for aging research** | BEE is not a generic PubMed search wrapper. Every query is automatically enhanced and optimized using aging-specific terminology and concepts to improve retrieval of relevant literature. |
| **2. Pathway-aware literature synthesis** | After retrieving relevant publications, BEE organizes the evidence according to aging-related biological pathways, enabling researchers to quickly identify which aging mechanisms are associated with the input molecule and where the strongest evidence exists. |
| **3. Evidence-grounded, traceable, and secure** | BEE retrieves real biomedical records with their corresponding PubMed IDs, allowing every citation to be checked and traced back to the original publication. By grounding its responses in retrieved literature, the default system avoids fabricated references. The retrieval pipeline is also designed to avoid unnecessary high-risk operations where possible, supporting a safer and more reproducible AI workflow. |


## Main Python Scripts

| File | Purpose |
|---|---|
| `main.py` | Command-line entry point for running BEE |
| `bee/aging_terms.py` | Aging query terms and aging pathway keyword dictionaries |
| `bee/pubmed_tool.py` | PubMed search and paper metadata/abstract retrieval |
| `bee/pathway_tagger.py` | Aging relevance scoring and pathway annotation |
| `bee/report_writer.py` | Markdown and CSV report generation |

## Requirements

Install dependencies with:

```bash
pip install -r requirements.txt
```

`requirements.txt`:

```txt
requests
pandas
python-dotenv
jupyter
```

No paid API key is required for the default version.

## Example Commands

### 1. Search by aging relevance

```bash
python main.py --molecule GDF15 --max_papers 5 --sort_by relevance
```

### 2. Search and sort by publication year

```bash
python main.py --molecule KLOTHO --max_papers 5 --sort_by year
```

### 3. Search and sort by pathway

```bash
python main.py --molecule Rapamycin --max_papers 5 --sort_by pathway
```

## Output Format

BEE generates two output files:

```text
outputs/GDF15_bee_report.md
outputs/GDF15_bee_report.csv
```

## Example Output Table

| Title | Year | Journal | PMID | Aging relevance score | Aging pathways |
|---|---:|---|---:|---:|---|
| Mitochondrial stress and mitokines in aging. | 2025 | Aging Research Reviews | 40307172 | 14 | Mitochondrial dysfunction |
| A proteomic atlas of senescence-associated secretomes for aging biomarker development. | 2025 | Aging Cell | 40705563 | 13 | Cellular senescence; Inflammaging / immune aging |
| GDF15, an emerging key player in human aging. | 2025 | Experimental Gerontology | 40328492 | 12 | General aging biology |








