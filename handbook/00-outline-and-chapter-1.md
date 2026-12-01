# BOOK3 · TCM Research Handbook · Outline & Chapter 1 Draft

**Title**: Computational Approaches to Classical Chinese Medicine: A Research Handbook
**Format**: GitHub open handbook (github.com/shennong-ai/tcm-research-handbook) + per-chapter Zenodo DOI
**Timeline**: M1 start, quarterly updates (v0.1 → v0.2 → v0.3)
**Audience**: International researchers with no TCM/statistics/programming background
**Language**: English

---

## TOC (30 chapters, 6 parts)

### Part I: Building the Corpus
1. The 398-Clause Song Edition: Digitization and Clause-Level Segmentation
2. Six-Column Schema: Book/Symptoms/Pulse/Pattern/Formula/Herbs
3. Extraction Pipeline: LLM Structured Extraction + Rule-Based Back-Checking
4. Quality Gates: Error Rates, G1 Review, and the 2.7%/6.6%/82% Triple
5. The Alias Table: Same-Origin Synonyms, Processing-Suffix Rules, and False Friends
6. Scaling: From 4 Books (1,019 Cases) to 28 Books (4,259 Cases) to 597 Books

### Part II: Verification Protocols
7. Falsifiable Claims: The 67-Claim Registry with Pre-Written Death Conditions
8. Zero-Model Calibration: Four-World Battery (Placebo, Rewiring, Permutation, Stratified)
9. Statistical Hardening: Holm Correction, Paired Bootstrap, and Exact McNemar
10. Dual-Extractor Cross-Checking: When Rules and LLMs Agree
11. Split-Half Stability and Bootstrap Confidence Intervals
12. Multi-Model Adversarial Deliberation: Proposer → Critic → Adjudicator

### Part III: Benchmarks and Evaluation
13. ShiYao-Bench v2: Rule-Ground-Truth Benchmark Design
14. Three Tracks: Catalog Compliance, Contraindication Recognition, Evidence Assessment
15. The 0.90 Deployability Threshold and the Hard Core
16. Grounded Variants: Rule Injection and the Capability Gate
17. Explanation Fidelity and the Output-Level Enforcer
18. The Deployment Ladder: Engine Floor → Rule Injection → Hard Gating

### Part IV: Known Failures (Publish Your Negative Results)
19. The Lexical Gap: 30% Coverage Ceiling and Domain-Level Non-Overlap
20. The Over-Caution Bias: Safe-Formula False Warnings
21. The Word-Table Constraint Loop in B-Direction Analysis
22. The 6.8% Coverage Rate: Registry vs. Clinical Reality
23. The 0.36–0.46 False-Discovery Fraction: Registry as Screening Curation
24. Thirteen Zero-Record Substances: A Complete Falsification Lifecycle

### Part V: Reproducible Toolchain
25. The Audit Engine: 0.05 ms Compliance, SHA-256 Hashing, Append-Only Logs
26. Version Discipline: v28–v115 Script Chain and the Seed Registry
27. The Supplement Pipeline: Packaging Scripts, Data, and Results
28. The Double-Annotation Protocol: Preregistration and Inter-Rater Reliability

### Part VI: Compliance and Cross-Border
29. Regulatory Alignment: FMH × GRAS × EU × Canada × Japan
30. The Five-Tuple: Substance × Plant-Part × Origin × Form × Use

---

## Chapter 1 Draft (from CORPUS_SCHEMA.md)

# Chapter 1: The 398-Clause Song Edition

## 1.1 Why the Source Text Matters

Every computational study of classical Chinese medicine begins with the same question: which text are you using? The *Shanghan Lun* (傷寒論, Treatise on Cold Damage) exists in multiple editions, with substantial variant readings between them. If your corpus is built from the wrong edition, or from an inconsistent mix, every downstream number inherits that noise.

The standard reference is the Zhao Kemei facsimile reprint of the Song edition (明·萬曆二十七年趙開美覆刻宋本, 1599). This is the version used throughout this handbook. When we say "398 clauses," we mean the 398 numbered clauses in this edition.

## 1.2 Clause-Level Segmentation

The text is segmented at the clause level (條文級切分), where each clause is a self-contained clinical statement—typically beginning with a symptom description and ending with a prescription or prognostic comment. Clause boundaries are marked by full-width periods (。) in the digitized text.

The segmentation is deterministic: given the same digitized source, the same script produces the same clause boundaries. This is verified by SHA-256 hashing of the output.

## 1.3 The Six-Column Schema

Each clause is structured into six columns:

| Column | Content | Example |
|---|---|---|
| book | Source book name | 傷寒論 |
| symptoms | Semicolon-separated symptom terms | 發熱;汗出;惡風 |
| pulse | Pulse description (if present) | 脈浮緊 |
| pattern | Syndrome pattern (證型) | 太陽病 |
| formula | Formula name (if prescribed) | 麻黃湯 |
| herbs | Pipe-separated herb list | 麻黃|桂枝|杏仁|甘草 |

This schema is the atomic unit of the corpus. Every downstream analysis—concept lattice construction, information-gain calculation, evidence grading—operates on this six-column structure.

## 1.4 Verification

Composition and clause citations are hard-verified against the full 398-clause text (100% match rate, relative to the selected edition). The verification protocol includes:

- Rule-based character-level comparison of herb names
- Edition-variant tolerance rules (e.g., 濃朴 = 厚朴)
- A published discrepancy list for full auditability

The 78-formula teaching skeleton used in the companion papers is a subset of the full 264-formula registry (101 Shanghan + 163 Jinkui), selected for formulas whose composition can be fully verified from clause text.

## 1.5 Reproducibility

All scripts are seeded and released. Given the same digitized text and the same script version, you will produce the same corpus, byte-for-byte. The verification hash chain is documented in the companion repository.

---

## Next Steps for BOOK3

1. Register `github.com/shennong-ai/tcm-research-handbook`
2. Push Chapter 1 draft + TOC
3. Create Zenodo deposit for v0.1
4. Chapters 2–6: expand from CORPUS_SCHEMA.md + pipeline scripts
5. Chapters 7–12: expand from falsification registry + zero-model scripts
6. Chapters 13–18: expand from B1 manuscript content
7. Chapters 19–24: expand from negative results (lexical gap, over-caution, FDR)
8. Chapters 25–30: expand from engine + compliance papers
