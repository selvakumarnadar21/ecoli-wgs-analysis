# Workflow methods and reproducibility

## Dataset

- Organism: *Escherichia coli*
- ENA run: [DRR031244](https://www.ebi.ac.uk/ena/browser/view/DRR031244)
- Layout: paired-end FASTQ
- Input read pairs: 466,709
- Source file locations, sizes, and MD5 checksums: `ecoli-wgs-project/metadata/ena_filereport.tsv`

## Software and workflow

| Stage | Software | Version / configuration |
|---|---|---|
| Read quality assessment | FastQC | 0.13.0; raw and trimmed read sets |
| Read trimming | Trimmomatic | 0.39; paired-end; Phred+33 |
| De novo assembly | SPAdes | Paired-end assembly from trimmed reads |
| Assembly assessment | QUAST | Minimum contig size 500 bp; 2 threads |
| Genome completeness | BUSCO | 6.1.0; Enterobacterales odb12 |
| Genome annotation | Bakta | 1.12.2; light database v6.0; 2 threads |
| AMR-associated screening | AMRFinderPlus | 4.2.22; database 2026-10-29.1 |

## 1. Read quality assessment — FastQC

FastQC was applied to both raw FASTQ files and the trimmed paired-end FASTQ outputs. Reports were reviewed for per-base quality, per-sequence quality, base composition, GC distribution, sequence length, duplication, overrepresented sequences, and adapter content.

## 2. Read trimming — Trimmomatic

Trimmomatic was run in paired-end mode with Phred+33 encoding and the following filters:

- `LEADING:3`
- `TRAILING:3`
- `SLIDINGWINDOW:4:20`
- `MINLEN:50`

Recorded read-retention summary: 466,709 input read pairs; 380,895 paired survivors (81.61%); 67,270 forward-only reads (14.41%); 4,935 reverse-only reads (1.06%); and 13,609 dropped pairs (2.92%).

Command configuration:

```bash
trimmomatic PE \
  -threads 2 \
  -phred33 \
  DRR031244_1.fastq.gz \
  DRR031244_2.fastq.gz \
  DRR031244_R1_paired.fastq.gz \
  DRR031244_R1_unpaired.fastq.gz \
  DRR031244_R2_paired.fastq.gz \
  DRR031244_R2_unpaired.fastq.gz \
  LEADING:3 TRAILING:3 SLIDINGWINDOW:4:20 MINLEN:50
```

## 3. De novo assembly — SPAdes

Trimmed paired-end reads were assembled de novo with SPAdes. The resulting contig sequences were used for assembly evaluation, completeness assessment, genome annotation, and nucleotide-level screening.

Final contigs: [`results/contigs.fasta`](../ecoli-wgs-project/results/contigs.fasta).

## 4. Assembly assessment — QUAST

QUAST evaluated the SPAdes contigs using a 500 bp minimum contig threshold and two threads.

```bash
quast contigs.fasta -o quast -t 2 --min-contig 500
```

The report includes contig counts, total length, largest contig, GC content, N50, N90, L50, and L90. The main statistics are based on contigs ≥500 bp, while the report also provides all-contig totals.

## 5. Genome completeness — BUSCO

BUSCO 6.1.0 assessed the assembly using the Enterobacterales odb12 lineage (542 conserved single-copy ortholog groups).

Recorded summary:
- Complete: 99.6%
- Complete single-copy: 99.4%
- Complete duplicated: 0.2%
- Fragmented: 0.2%
- Missing: 0.2%

## 6. Genome annotation — Bakta

Bakta 1.12.2 used the light database v6.0 to annotate the assembled contigs.

```bash
bakta \
  --db db-light \
  --output annotation \
  --prefix DRR031244 \
  --threads 2 \
  contigs.fasta
```

The resulting annotation set includes the feature table, GFF3 coordinates, predicted protein FASTA, hypothetical-protein outputs, and a run summary.

## 7. AMR-associated screening — AMRFinderPlus

AMRFinderPlus 4.2.22 used database release `2026-10-29.1`. The nucleotide and protein searches were run separately and their outputs are retained independently.

### Nucleotide search

```bash
amrfinder \
  -n contigs.fasta \
  --threads 2 \
  -o amrfinder_results.tsv
```

### Protein search

```bash
amrfinder \
  -p DRR031244.faa \
  -O Escherichia \
  --plus \
  --threads 2 \
  -o amrfinder_protein.tsv
```

The protein search reported nine matches: three AMR-classified, two stress-associated, and four virulence-associated records. The nucleotide-only output contained no reportable rows.

## Automated result validation

A standard-library Python validator checks that the key output files are present and that the FASTA, QUAST, Bakta, and AMRFinderPlus summary values agree.

Run from the repository root:

```bash
python scripts/validate_results.py
```

The same validation is configured in GitHub Actions for pushes to `main` and pull requests.
