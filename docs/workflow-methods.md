# Workflow methods and reproducibility notes

This file records the commands and parameters retained from the DRR031244 analysis. It distinguishes commands confirmed from the session record from steps whose exact invocation was not preserved.

## Dataset

- ENA run: `DRR031244`
- Paired FASTQ files:
  - `DRR031244_1.fastq.gz`
  - `DRR031244_2.fastq.gz`
- Download URLs and MD5 checksums are recorded in `ecoli-wgs-project/metadata/ena_filereport.tsv`.
- Raw FASTQ files are intentionally excluded from this repository.

## 1. Read quality control — FastQC

FastQC v0.13.0 was run on both raw FASTQ files and on the trimmed paired reads. HTML and ZIP outputs were generated for raw and trimmed data.

The exact FastQC command line was not retained in the committed project, so it is not reproduced here as if it were the original command.

## 2. Read trimming — Trimmomatic

Trimmomatic 0.39 was used in paired-end mode with Phred+33 quality encoding and these settings:

- Leading quality trim: 3
- Trailing quality trim: 3
- Sliding window: 4 bases, minimum average quality 20
- Minimum retained read length: 50 bp

Command used:

```bash
trimmomatic PE \
  -threads 2 \
  -phred33 \
  ecoli-wgs-project/data/raw/DRR031244_1.fastq.gz \
  ecoli-wgs-project/data/raw/DRR031244_2.fastq.gz \
  ecoli-wgs-project/trimmed/DRR031244_R1_paired.fastq.gz \
  ecoli-wgs-project/trimmed/DRR031244_R1_unpaired.fastq.gz \
  ecoli-wgs-project/trimmed/DRR031244_R2_paired.fastq.gz \
  ecoli-wgs-project/trimmed/DRR031244_R2_unpaired.fastq.gz \
  LEADING:3 TRAILING:3 SLIDINGWINDOW:4:20 MINLEN:50
```

Recorded summary: 466,709 input read pairs; 380,895 pairs survived in paired output (81.61%); 67,270 forward-only reads (14.41%); 4,935 reverse-only reads (1.06%); 13,609 pairs dropped (2.92%).

## 3. De novo assembly — SPAdes

SPAdes completed successfully and produced `contigs.fasta` in `ecoli-wgs-project/assembly/spades_output/`. The contigs were used for QUAST, Bakta, and nucleotide-only AMRFinderPlus screening.

The exact SPAdes command line and version were not retained in the committed project. Thread, memory, and k-mer options should therefore not be inferred from this document.

## 4. Assembly evaluation — QUAST

QUAST was run on the SPAdes contigs with a 500 bp minimum contig threshold:

```bash
quast \
  ecoli-wgs-project/assembly/spades_output/contigs.fasta \
  -o ecoli-wgs-project/quast \
  -t 2 \
  --min-contig 500
```

The published report is in `ecoli-wgs-project/quast/`. QUAST's main statistics use contigs of at least 500 bp; the report separately lists all-contig count and total length.

## 5. Completeness assessment — BUSCO

BUSCO 6.1.0 was run using the `enterobacterales_odb12` lineage (542 BUSCO groups). The recorded result was:

- Complete: 99.6%
- Complete, single-copy: 99.4%
- Complete, duplicated: 0.2%
- Fragmented: 0.2%
- Missing: 0.2%

The exact BUSCO command line was not retained in the committed project. The lineage and summary values above are reported from the completed run; command options not recorded at the time are not reconstructed here.

## 6. Genome annotation — Bakta

Bakta 1.12.2 was run with the light database v6.0 and two threads:

```bash
bakta \
  --db ecoli-wgs-project/bakta/db/db-light \
  --output ecoli-wgs-project/bakta/annotation \
  --prefix DRR031244 \
  --threads 2 \
  ecoli-wgs-project/assembly/spades_output/contigs.fasta
```

The Bakta database is large and is not stored in Git. Obtain the compatible Bakta database separately before rerunning this step.

## 7. AMR and virulence-associated screening — AMRFinderPlus

AMRFinderPlus 4.2.22 used database release `2026-10-29.1`.

### Nucleotide-only search

```bash
amrfinder \
  -n ecoli-wgs-project/assembly/spades_output/contigs.fasta \
  -o ecoli-wgs-project/amr/amrfinder_results.tsv \
  --threads 2
```

This output contained the header only (no reportable hits).

### Protein-only search

```bash
amrfinder \
  -p ecoli-wgs-project/bakta/annotation/DRR031244.faa \
  -O Escherichia \
  --plus \
  --threads 2 \
  -o ecoli-wgs-project/amr/amrfinder_protein.tsv
```

This search reported nine matches: three AMR-classified, two stress-associated, and four virulence-associated records.

A combined nucleotide + protein invocation requires a GFF file. The Bakta GFF3 file failed AMRFinderPlus GFF validation in this run, so the combined search was not used for the reported result. The protein-only and nucleotide-only outputs are retained separately.

## Reproduction checklist

1. Retrieve both FASTQ files from ENA run DRR031244 and verify them against the MD5 values in the ENA file report.
2. Install the tool versions listed in the project README.
3. Obtain compatible Bakta and BUSCO databases; database files are not committed.
4. Run FastQC, Trimmomatic, SPAdes, QUAST, BUSCO, and Bakta.
5. Run the separate AMRFinderPlus nucleotide-only and protein-only commands documented above.
6. Preserve software versions, database release identifiers, commands, logs, and output checksums when repeating the workflow.

## Interpretation cautions

- A high BUSCO score supports recovery of conserved genes; it does not independently demonstrate nucleotide-level correctness or absence of contamination.
- AMRFinderPlus hits are sequence-based annotations, not antimicrobial susceptibility test results.
- Virulence-associated annotations do not by themselves establish pathogenicity.
- A reference-based assembly comparison and phenotypic antimicrobial susceptibility testing were not part of the reported analysis.


## Curated result validation

A standard-library Python validator is provided at `scripts/validate_results.py`. It checks the presence of the selected evidence files and verifies key cross-file values, including FASTA sequence count and length, QUAST/Bakta assembly totals, N50, CDS count, and AMRFinderPlus category counts.

Run it from the repository root:

```bash
python scripts/validate_results.py
```

The same validation is configured to run automatically through GitHub Actions on pushes to `main` and on pull requests.
