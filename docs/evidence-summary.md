# DRR031244 — evidence and results summary

This page consolidates the main outputs generated during the analysis. Values below are transcribed from the retained QUAST, Bakta, AMRFinderPlus, and ENA result files, together with the recorded FastQC, Trimmomatic, and BUSCO run summaries.

## Dataset provenance

| Field | Value |
|---|---|
| Organism | *Escherichia coli* |
| ENA run | [DRR031244](https://www.ebi.ac.uk/ena/browser/view/DRR031244) |
| Sequencing layout | Paired-end |
| Input read pairs | 466,709 |
| Metadata and source file details | [ENA file report](../ecoli-wgs-project/metadata/ena_filereport.tsv) |

## Read quality control

FastQC was run on the raw read files and again on the trimmed paired reads.

- Raw R1: per-base sequence quality and per-sequence quality score modules passed.
- Raw R2: per-sequence quality score passed; per-base sequence quality was flagged for review.
- Both raw files passed the adapter-content and overrepresented-sequence modules.
- Trimmed paired-read reports showed improved/acceptable quality profiles across most modules.
- Per-base sequence-composition and GC-distribution flags were retained for interpretation after trimming.

The QC findings were reviewed alongside the Trimmomatic output and the subsequent assembly results.

## Trimmomatic read-retention summary

| Outcome | Count | Percentage |
|---|---:|---:|
| Input read pairs | 466,709 | 100.00% |
| Both surviving | 380,895 pairs | 81.61% |
| Forward only surviving | 67,270 reads | 14.41% |
| Reverse only surviving | 4,935 reads | 1.06% |
| Dropped | 13,609 pairs | 2.92% |

Parameters: `LEADING:3 TRAILING:3 SLIDINGWINDOW:4:20 MINLEN:50`, Phred+33.

## De novo assembly — QUAST

The QUAST report distinguishes the full contig set from the main-statistics subset (contigs ≥500 bp).

| Metric | All contigs / reported value |
|---|---:|
| Total length, all contigs | 4,770,137 bp |
| Number of contigs, all sizes | 120 |
| Number of contigs ≥500 bp | 55 |
| Main-statistics assembly length (≥500 bp) | 4,752,950 bp |
| Largest contig | 592,072 bp |
| N50 | 246,667 bp |
| N90 | 56,405 bp |
| L50 | 7 |
| L90 | 22 |
| GC content | 50.61% |
| Ns per 100 kbp | 0.00 |

Primary evidence:
- [QUAST report (PDF)](../ecoli-wgs-project/quast/report.pdf)
- [QUAST report (TSV)](../ecoli-wgs-project/quast/report.tsv)
- [QUAST report (TXT)](../ecoli-wgs-project/quast/report.txt)
- [Final contigs (FASTA)](../ecoli-wgs-project/results/contigs.fasta)

## BUSCO completeness — Enterobacterales odb12

| Category | Result |
|---|---:|
| Complete BUSCOs | 99.6% |
| Complete single-copy | 99.4% |
| Complete duplicated | 0.2% |
| Fragmented | 0.2% |
| Missing | 0.2% |
| BUSCO groups assessed | 542 |

Lineage: Enterobacterales odb12. BUSCO 6.1.0.

## Bakta genome annotation

| Feature | Result |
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

Primary evidence:
- [Bakta annotation summary](../ecoli-wgs-project/bakta/annotation/DRR031244.txt)
- [Feature annotation table](../ecoli-wgs-project/bakta/annotation/DRR031244.tsv)
- [GFF3 annotation](../ecoli-wgs-project/bakta/annotation/DRR031244.gff3)
- [Predicted proteins](../ecoli-wgs-project/bakta/annotation/DRR031244.faa)
- [Bakta genome overview image](../ecoli-wgs-project/bakta/annotation/DRR031244.png)

## AMRFinderPlus screening

AMRFinderPlus protein-only search used Bakta-predicted proteins, `-O Escherichia`, and `--plus`.

| Classification | Matches |
|---|---:|
| AMR | 3 |
| Stress-associated | 2 |
| Virulence-associated | 4 |
| **Total** | **9** |

Selected AMR-classified protein matches:

| Gene | Annotation | Reference coverage | Identity |
|---|---|---:|---:|
| `blaEC` | BlaEC-family class C beta-lactamase | 100.00% | 98.42% |
| `acrF` | RND multidrug efflux transporter permease subunit | 100.00% | 99.52% |
| `mdtM` | MFS multidrug efflux transporter | 100.00% | 97.80% |

Additional protein matches in the output: `emrE`, `sslE`, `ariR`, `fdeC`, `lpfA-O113`, and `espX1`.

The nucleotide-only run returned no reportable rows. The protein-only and nucleotide-only result files are kept separate to preserve the search mode and evidence for each result.

Primary evidence:
- [AMRFinderPlus protein-only results](../ecoli-wgs-project/amr/amrfinder_protein.tsv)
- [AMRFinderPlus nucleotide-only results](../ecoli-wgs-project/amr/amrfinder_results.tsv)

## Evidence files and visual summaries

- [Workflow diagram](figures/workflow.svg)
- [Results dashboard](figures/results-dashboard.svg)
- [Workflow methods and recorded commands](workflow-methods.md)

All numerical values in this summary are tied to the corresponding retained result files or recorded run summaries.
