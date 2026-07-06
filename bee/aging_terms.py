"""
Aging-focused query expansion terms for BEE.

BEE is not a generic PubMed search wrapper.
Every molecule query is expanded using aging biology terms.
"""

AGING_TERMS = [
    "aging",
    "ageing",
    "longevity",
    "lifespan",
    "healthspan",
    "senescence",
    "cellular senescence",
    "frailty",
    "inflammaging",
    "biological age",
    "biological aging",
    "epigenetic clock",
    "age-related",
    "age associated",
]


AGING_PATHWAYS = {
    "Cellular senescence": [
        "senescence",
        "senescent",
        "p16",
        "cdkn2a",
        "p21",
        "cdkn1a",
        "sasp",
    ],
    "Inflammaging / immune aging": [
        "inflammation",
        "inflammatory",
        "cytokine",
        "immune",
        "il-6",
        "tnf",
        "inflammaging",
        "macrophage",
        "t cell",
        "b cell",
    ],
    "Mitochondrial dysfunction": [
        "mitochondria",
        "mitochondrial",
        "oxidative stress",
        "reactive oxygen species",
        "ros",
        "respiration",
    ],
    "Nutrient sensing / mTOR-IGF": [
        "mtor",
        "igf",
        "insulin",
        "ampk",
        "rapamycin",
        "nutrient sensing",
        "metabolic",
    ],
    "Proteostasis / autophagy": [
        "proteostasis",
        "autophagy",
        "lysosome",
        "ubiquitin",
        "protein folding",
        "proteasome",
    ],
    "Genomic instability / telomeres": [
        "dna damage",
        "genomic instability",
        "telomere",
        "telomerase",
        "dna repair",
    ],
    "Epigenetic aging": [
        "epigenetic",
        "dna methylation",
        "methylation clock",
        "chromatin",
        "histone",
    ],
    "Stem cell exhaustion / regeneration": [
        "stem cell",
        "progenitor",
        "regeneration",
        "tissue repair",
    ],
    "Vascular aging": [
        "vascular",
        "endothelial",
        "arterial",
        "atherosclerosis",
        "arterial stiffness",
        "cardiovascular",
    ],
}