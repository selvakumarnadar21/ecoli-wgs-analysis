# *Escherichia coli* Whole-Genome Sequencing Analysis

[![Validate curated WGS results](https://github.com/selvakumarnadar21/ecoli-wgs-analysis/actions/workflows/validate-results.yml/badge.svg)](https://github.com/selvakumarnadar21/ecoli-wgs-analysis/actions/workflows/validate-results.yml)

**End-to-end bacterial WGS analysis** of paired-end public sequencing data from ENA run [DRR031244](https://www.ebi.ac.uk/ena/browser/view/DRR031244).

<p align="center">
  <img src="docs/figures/results-dashboard.svg" alt="DRR031244 results dashboard" width="100%">
</p>

## Project overview

This project processes paired-end reads through read quality assessment, trimming, de novo assembly, assembly evaluation, gene-space completeness assessment, genome annotation, and AMR-associated protein screening.

### Workflow

<p align="center">
  <img src="docs/figures/workflow.svg" alt="E. coli whole-genome sequencing workflow" width="92%">
</p>

| Stage | Tool | Output |
|---|---|---|
| Raw and trimmed read QC | FastQC 0.13.0 | QC reports |
| Quality trimming | Trimmomatic 0.39 | Paired and unpaired reads |
| De novo assembly | SPAdes | Contigs FASTA |
| Assembly evaluation | QUAST | Assembly statistics and report |
| Genome completeness | BUSCO 6.1.0 | Enterobacterales odb12 assessment |
| Genome annotation | Bakta 1.12.2 | GFF3, protein FASTA and feature table |
| AMR-associated screening | AMRFinderPlus 4.2.22 | Protein and nucleotide search results |

## Key results

### Read processing

| Trimmomatic outcome | Result |
|---|---:|
| Input read pairs | 466,709 |
| Both reads surviving | 380,895 pairs (81.61%) |
| Forward-only reads | 67,270 (14.41%) |
| Reverse-only reads | 4,935 (1.06%) |
| Dropped read pairs | 13,609 (2.92%) |

Trimming parameters: `LEADING:3 TRAILING:3 SLIDINGWINDOW:4:20 MINLEN:50` with Phred+33 encoding.

### Assembly statistics

QUAST's principal assembly statistics use contigs of at least 500 bp.

| Metric | Result |
|---|---:|
| Assembly length (≥500 bp) | 4,752,950 bp |
| Contigs (all sizes) | 120 |
| Contigs (≥500 bp) | 55 |
| Largest contig | 592,072 bp |
| N50 | 246,667 bp |
| N90 | 56,405 bp |
| L50 | 7 |
| L90 | 22 |
| GC content | 50.61% |
| Ns per 100 kbp | 0.00 |

### BUSCO completeness

| Category | Result |
|---|---:|
| Complete BUSCOs | 99.6% |
| Complete, single-copy | 99.4% |
| Complete, duplicated | 0.2% |
| Fragmented | 0.2% |
| Missing | 0.2% |
| BUSCO groups | 542 |

Lineage: **Enterobacterales odb12**.

### Genome annotation

| Feature | Count |
|---|---:|
| CDSs | 4,426 |
| tRNAs | 84 |
| tmRNAs | 1 |
| rRNAs | 13 |
| ncRNAs | 168 |
| ncRNA regions | 51 |
| CRISPR arrays | 2 |
| Hypothetical proteins | 245 |
| sORFs | 23 |
| Coding density | 88.8% |

### AMRFinderPlus protein screening

The protein-only search reported nine matches across three result classes.

| AMRFinderPlus class | Matches |
|---|---:|
| AMR | 3 |
| Stress-associated | 2 |
| Virulence-associated | 4 |
| **Total** | **9** |

Selected AMR-classified matches:

| Gene | Annotation | Reference coverage | Identity |
|---|---|---:|---:|
| `blaEC` | Class C beta-lactamase family | 100.00% | 98.42% |
| `acrF` | RND multidrug efflux transporter | 100.00% | 99.52% |
| `mdtM` | MFS multidrug efflux transporter | 100.00% | 97.80% |

The nucleotide-only search produced no reportable rows. Protein-only and nucleotide-only results are retained as separate outputs. AMRFinderPlus matches are sequence-based annotations; phenotypic antimicrobial susceptibility is determined by laboratory testing.

## Evidence and reports

A curated evidence page links the main outputs and summarizes QC, trimming, assembly, BUSCO, annotation, and AMRFinderPlus results.

- **[Evidence summary and results](docs/evidence-summary.md)**
- [QUAST report (PDF)](ecoli-wgs-project/quast/report.pdf)
- [QUAST report (TSV)](ecoli-wgs-project/quast/report.tsv)
- [QUAST report (TXT)](ecoli-wgs-project/quast/report.txt)
- [Bakta annotation summary](ecoli-wgs-project/bakta/annotation/DRR031244.txt)
- [Bakta feature table](ecoli-wgs-project/bakta/annotation/DRR031244.tsv)
- [Bakta GFF3](ecoli-wgs-project/bakta/annotation/DRR031244.gff3)
- [Predicted protein sequences](ecoli-wgs-project/bakta/annotation/DRR031244.faa)
- [Bakta genome overview](ecoli-wgs-project/bakta/annotation/DRR031244.png)
- [AMRFinderPlus protein results](ecoli-wgs-project/amr/amrfinder_protein.tsv)
- [AMRFinderPlus nucleotide results](ecoli-wgs-project/amr/amrfinder_results.tsv)
- [Final assembled contigs](ecoli-wgs-project/results/contigs.fasta)
- [ENA source metadata and file checksums](ecoli-wgs-project/metadata/ena_filereport.tsv)

## Reproducibility and validation

- [Workflow methods and parameters](docs/workflow-methods.md)
- [Primary software references](docs/references.md)
- [Automated result validator](scripts/validate_results.py)

Run the validator from the repository root:

```bash
python scripts/validate_results.py
```

A GitHub Actions workflow runs the same checks on pushes to `main` and on pull requests.

Raw FASTQ files and large reference databases are not committed. The source ENA accession and file metadata are provided so the dataset can be retrieved and verified.

## Repository structure

```text
.
├── .github/workflows/
│   └── validate-results.yml
├── docs/
│   ├── evidence-summary.md
│   ├── workflow-methods.md
│   └── figures/
│       ├── results-dashboard.svg
│       └── workflow.svg
├── scripts/
│   └── validate_results.py
└── ecoli-wgs-project/
    ├── amr/
    ├── bakta/annotation/
    ├── metadata/
    ├── quast/
    └── results/
```

## Software

FastQC · Trimmomatic · SPAdes · QUAST · BUSCO · Bakta · AMRFinderPlus

**Dataset:** ENA DRR031244 · **Organism:** *Escherichia coli*
