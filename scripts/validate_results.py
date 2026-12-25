#!/usr/bin/env python3
"""Validate the curated DRR031244 result files using Python's standard library."""

from __future__ import annotations

import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "ecoli-wgs-project"


def read_fasta(path: Path) -> tuple[int, int]:
    records = 0
    bases = 0
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                records += 1
            else:
                bases += len(line)
    return records, bases


def read_key_value_tsv(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.reader(handle, delimiter="\t"):
            if len(row) >= 2:
                values[row[0].strip()] = row[1].strip()
    return values


def parse_bakta_summary(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    values: dict[str, str] = {}
    for key in ("Length", "Count", "GC", "N50", "N90", "coding density", "CDSs",
                "tRNAs", "tmRNAs", "rRNAs", "ncRNAs", "CRISPR arrays", "hypotheticals"):
        match = re.search(rf"^\s*{re.escape(key)}:\s*([0-9.]+)\s*$", text, re.MULTILINE | re.IGNORECASE)
        if match:
            values[key.lower()] = match.group(1)
    return values


def read_amrfinder_types(path: Path) -> Counter[str]:
    counts: Counter[str] = Counter()
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            value = row.get("Type", "").strip()
            if value:
                counts[value] += 1
    return counts


def check(condition: bool, description: str, errors: list[str]) -> None:
    mark = "PASS" if condition else "FAIL"
    print(f"[{mark}] {description}")
    if not condition:
        errors.append(description)


def main() -> int:
    errors: list[str] = []
    required = [
        ROOT / "README.md",
        ROOT / "docs" / "workflow-methods.md",
        ROOT / "docs" / "evidence-summary.md",
        ROOT / "docs" / "figures" / "workflow.svg",
        ROOT / "docs" / "figures" / "results-dashboard.svg",
        ROOT / "scripts" / "validate_results.py",
        PROJECT / "results" / "contigs.fasta",
        PROJECT / "quast" / "report.tsv",
        PROJECT / "bakta" / "annotation" / "DRR031244.txt",
        PROJECT / "bakta" / "annotation" / "DRR031244.tsv",
        PROJECT / "amr" / "amrfinder_protein.tsv",
        PROJECT / "amr" / "amrfinder_results.tsv",
        PROJECT / "metadata" / "ena_filereport.tsv",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    check(not missing, "All curated evidence and result files are present", errors)
    if missing:
        for path in missing:
            print(f"       Missing: {path}")
        return 1

    fasta_count, fasta_bases = read_fasta(PROJECT / "results" / "contigs.fasta")
    quast = read_key_value_tsv(PROJECT / "quast" / "report.tsv")
    bakta = parse_bakta_summary(PROJECT / "bakta" / "annotation" / "DRR031244.txt")

    check(fasta_count == 120, f"FASTA contains 120 contigs (observed {fasta_count})", errors)
    check(fasta_bases == 4_770_137, f"FASTA contains 4,770,137 bases (observed {fasta_bases:,})", errors)
    check(quast.get("# contigs (>= 0 bp)") == "120", "QUAST all-contig count agrees with assembly", errors)
    check(quast.get("Total length (>= 0 bp)") == "4770137", "QUAST all-contig length agrees with assembly", errors)
    check(quast.get("N50") == "246667", "QUAST N50 is 246,667 bp", errors)
    check(bakta.get("length") == "4770137", "Bakta assembly length agrees with assembly", errors)
    check(bakta.get("count") == "120", "Bakta contig count agrees with assembly", errors)
    check(bakta.get("cdss") == "4426", "Bakta reports 4,426 CDS features", errors)

    protein_types = read_amrfinder_types(PROJECT / "amr" / "amrfinder_protein.tsv")
    check(sum(protein_types.values()) == 9, f"AMRFinderPlus protein table contains 9 matches (observed {sum(protein_types.values())})", errors)
    check(protein_types == Counter({"AMR": 3, "STRESS": 2, "VIRULENCE": 4}),
          f"AMRFinderPlus categories are AMR=3, STRESS=2, VIRULENCE=4 (observed {dict(protein_types)})", errors)

    with (PROJECT / "amr" / "amrfinder_results.tsv").open(encoding="utf-8", newline="") as handle:
        nucleotide_rows = list(csv.DictReader(handle, delimiter="\t"))
    check(len(nucleotide_rows) == 0, f"Nucleotide-only AMRFinderPlus table has no reportable rows (observed {len(nucleotide_rows)})", errors)

    print()
    if errors:
        print(f"Validation finished with {len(errors)} issue(s).")
        return 1
    print("Validation successful: curated DRR031244 evidence is internally consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
