# Escherichia coli Whole-Genome Sequencing Analysis

A reproducible, command-line bacterial whole-genome sequencing (WGS) analysis of paired-end public reads from ENA run **DRR031244**. The workflow covers read quality assessment, adapter/quality trimming, de novo assembly, assembly evaluation, genome completeness assessment, structural and functional annotation, and AMR/virulence-associated protein screening.

> **Interpretation note:** This is an in-silico analysis. Sequence matches do not establish antimicrobial susceptibility, clinical pathogenicity, or phenotype. Those conclusions require appropriate laboratory validation.

## Project at a glance

| Item | Result |
|---|---|
| Organism | *Escherichia coli* |
| ENA run accession | [DRR031244](https://www.ebi.ac.uk/ena/browser/view/DRR031244) |
| Input layout | Paired-end FASTQ |
| Raw read pairs | 466,709 |
| Read trimming | Trimmomatic 0.39 |
| De novo assembly | SPAdes |
| Assembly evaluation | QUAST |
| Completeness assessment | BUSCO 6.1.0; Enterobacterales odb12 |
| Genome annotation | Bakta 1.12.2; light database v6.0 |
| AMR screening | AMRFinderPlus 4.2.22; database 2026-10-29.1 |

## Workflow

1. **Read quality control — FastQC 0.13.0**  
   Raw and trimmed FASTQ files were assessed for per-base quality, sequence composition, GC distribution, duplication, adapter content, and sequence length.

2. **Read trimming — Trimmomatic 0.39**  
   Paired-end reads were processed with:
   `LEADING:3 TRAILING:3 SLIDINGWINDOW:4:20 MINLEN:50`

3. **De novo assembly — SPAdes**  
   The trimmed paired reads were assembled without a reference genome. The resulting contigs were used for downstream analysis.

4. **Assembly assessment — QUAST**  
   Assembly continuity, length, GC content, contig counts, and N50/L50 statistics were calculated. No reference genome was supplied, so reference-based misassembly assessment was not performed.

5. **Genome completeness — BUSCO 6.1.0**  
   The assembly was assessed against the Enterobacterales odb12 lineage (542 BUSCO groups).

6. **Genome annotation — Bakta 1.12.2**  
   Coding sequences and non-coding features were identified and annotated using the Bakta light database v6.0.

7. **AMR/virulence-associated screening — AMRFinderPlus 4.2.22**  
   A protein-only search was run on the Bakta-predicted protein FASTA with the `--plus` option and organism setting `Escherichia`. A separate nucleotide-only search was run on the assembled contigs. The combined nucleotide + protein + GFF invocation was not used because the Bakta GFF3 file did not pass AMRFinderPlus's GFF validation.

## Results

### Read trimming

| Trimmomatic outcome | Read pairs / reads | Percentage |
|---|---:|---:|
| Input read pairs | 466,709 | 100% |
| Both reads surviving | 380,895 pairs | 81.61% |
| Forward only surviving | 67,270 reads | 14.41% |
| Reverse only surviving | 4,935 reads | 1.06% |
| Dropped | 13,609 pairs | 2.92% |

The percentages are the values reported by Trimmomatic. Paired and unpaired outputs were retained for downstream processing.

### Assembly statistics

QUAST's main statistics are based on contigs **at least 500 bp** unless specified otherwise.

| Metric | Result |
|---|---:|
| Total assembled length, all contigs | 4,770,137 bp |
| Total length used for QUAST main statistics (≥500 bp) | 4,752,950 bp |
| Number of contigs, all sizes | 120 |
| Number of contigs ≥500 bp | 55 |
| Largest contig | 592,072 bp |
| N50 | 246,667 bp |
| N90 | 56,405 bp |
| L50 | 7 |
| L90 | 22 |
| GC content | 50.61% |
| Ns per 100 kbp | 0.00 |

The distinction between all contigs and the ≥500 bp QUAST subset is important; the total length and contig count therefore differ depending on the reported threshold.

### BUSCO completeness

| BUSCO category | Result |
|---|---:|
| Complete (C) | 99.6% |
| Complete single-copy (S) | 99.4% |
| Complete duplicated (D) | 0.2% |
| Fragmented (F) | 0.2% |
| Missing (M) | 0.2% |
| BUSCO groups assessed | 542 |

BUSCO indicates high recovery of conserved Enterobacterales genes. It does not independently prove base-level assembly accuracy or absence of contamination.

### Bakta annotation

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
| Pseudogenes | 0 |
| Coding density | 88.8% |

A hypothetical protein is a predicted protein whose function was not confidently assigned by the annotation process; it should not be interpreted as necessarily non-functional.

### AMRFinderPlus findings

The protein-only search reported **9 matches**:

| Category in AMRFinderPlus output | Number |
|---|---:|
| AMR | 3 |
| STRESS | 2 |
| VIRULENCE | 4 |

Notable AMR-classified matches:

| Gene | AMRFinderPlus annotation | Reference coverage | Identity |
|---|---|---:|---:|
| `blaEC` | BlaEC-family class C beta-lactamase | 100.00% | 98.42% |
| `acrF` | RND multidrug efflux transporter permease subunit | 100.00% | 99.52% |
| `mdtM` | MFS multidrug efflux transporter | 100.00% | 97.80% |

The other reported matches include the stress-associated `emrE` and `ariR`, and virulence-associated `sslE`, `fdeC`, `lpfA-O113`, and `espX1`.

The separate nucleotide-only AMRFinderPlus output contained only its header (no reportable hits). The protein-only result is the source of the nine reported matches above. These are database-based sequence detections, not phenotypic antimicrobial susceptibility results. In particular, the presence of an efflux-associated gene or beta-lactamase-family match does not by itself predict the isolate's complete antibiotic susceptibility profile. Phenotypic antimicrobial susceptibility testing is required for confirmation.

## Repository structure

```text
.
├── README.md
└── ecoli-wgs-project/
    ├── amr/
    │   ├── amrfinder_protein.tsv
    │   └── amrfinder_results.tsv
    ├── bakta/
    │   └── annotation/
    │       ├── DRR031244.faa
    │       ├── DRR031244.gff3
    │       ├── DRR031244.hypotheticals.faa
    │       ├── DRR031244.hypotheticals.tsv
    │       ├── DRR031244.png
    │       ├── DRR031244.tsv
    │       └── DRR031244.txt
    ├── metadata/
    │   └── ena_filereport.tsv
    ├── quast/
    │   ├── report.pdf
    │   ├── report.tsv
    │   └── report.txt
    └── results/
        └── contigs.fasta
```

## Key output files

- `results/contigs.fasta` — final assembled contigs used as the main assembly output.
- `bakta/annotation/DRR031244.tsv` — tabular Bakta feature annotations.
- `bakta/annotation/DRR031244.gff3` — genome feature coordinates and annotations.
- `bakta/annotation/DRR031244.faa` — predicted protein sequences.
- `bakta/annotation/DRR031244.txt` — Bakta run summary.
- `amr/amrfinder_protein.tsv` — AMRFinderPlus protein-search results.
- `amr/amrfinder_results.tsv` — nucleotide-only AMRFinderPlus results.
- `quast/report.pdf`, `report.tsv`, `report.txt` — assembly evaluation reports.

## Reproducing the analysis

See [`docs/workflow-methods.md`](docs/workflow-methods.md) for the retained command lines, parameters, tool/database versions, and an explicit record of steps whose exact commands were not preserved. The documentation does not invent missing SPAdes, BUSCO, or FastQC command options.

The raw FASTQ files and large reference databases are intentionally excluded from Git. Retrieve the paired-end data using the ENA accession **DRR031244**, then install the tools and database versions listed above. The ENA file report with download paths, checksums, and file sizes is retained in `ecoli-wgs-project/metadata/ena_filereport.tsv`.

The workflow used standard command-line bioinformatics tools. Exact commands and parameters should be retained alongside any future rerun so that tool versions, database releases, and input files can be traced.

## Limitations

- No reference-guided assembly or reference-based misassembly comparison was performed.
- BUSCO completeness measures conserved gene recovery; it is not a direct measure of nucleotide accuracy.
- AMRFinderPlus detections are computational sequence matches and must not be presented as confirmed resistance phenotypes.
- No phenotypic antimicrobial susceptibility test is included.
- Annotation quality and functional assignments depend on the versions and contents of the reference databases.
- A research sequencing dataset should not be assumed to represent a clinical isolate or a specific disease outcome without supporting metadata and validation.

## Acknowledgements and tools

FastQC · Trimmomatic · SPAdes · QUAST · BUSCO · Bakta · AMRFinderPlus · European Nucleotide Archive (ENA)

---

**Project type:** Bacterial WGS / NGS bioinformatics  
**Dataset:** ENA DRR031244
