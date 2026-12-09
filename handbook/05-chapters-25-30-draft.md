# BOOK3 Handbook · Chapters 25–30 Draft (2026-11-18)

> Part V: Reproducible Toolchain + Part VI: Compliance and Cross-Border.

---

# Chapter 25: The Audit Engine

## 25.1 The Artifact

The audit engine (v87.3) is the production implementation of the safety layer described in Part III. It is a Python module (api/core.py, 7.3 KB) that encodes:

- 102-item FMH catalog (exact match, food mode)
- 36 shi-ba-fan pairs + 10 shi-jiu-wei pairs
- 12 pregnancy-taboo herbs (exact-match caliber)
- Classical-formula tracing (235 unique names from 264 registry entries)
- Per-audit evidence tiers (v86 identity cards)
- SHA-256 input hashing
- Append-only audit logs with fsync

## 25.2 Performance

| Metric | Value |
|---|---|
| Median per-audit latency | 0.05 ms |
| P95 latency | 0.10 ms |
| Rule load (one-time) | 54 ms |
| Self-test | 15/15 |
| Environment | CPython 3.14, Windows 11 x64 |

## 25.3 The Boundary

The engine encodes **codified rules** (what the tradition prohibits). It does not encode semantic risks (dosage, constitution, drug-herb interactions not in the codified lists). This boundary is published with the engine rather than left implicit. Rule-layer truth and historical practice are different objects—the engine flags 73 cases (1.7%) where the codified rules were historically co-used, but it still enforces the codified prohibition.

---

# Chapter 26: Version Discipline

## 26.1 The Script Chain

Every number in this handbook traces to a script in the repository. The version sequence (v28 → v65 → v86 → v87 → v102 → v115 → v158 → v344) represents incremental improvements, each documented in a changelog. The key discipline: **when a script is revised, all downstream numbers that depend on it must be recomputed**.

## 26.2 The Seed Registry

| Script | Seed | Purpose |
|---|---|---|
| run_v4 | 0 | Main interrogation simulation |
| run_v99b | 0 | Paired watershed + McNemar |
| run_v102 | 0 | Six-Channel stratification |
| run_v139 | 20261111 | Bootstrap CI (2,000 resamples) |
| run_v154 | 20261111 | Benchmark build (300 items) |
| batch3 | 20261112 | Permutation nulls |

## 26.3 The Hash Chain

Every audit result includes an SHA-256 hash of the input (rx_text + pregnant + food). The hash chain makes it possible to verify that the same input produces the same output—the determinism claim is testable, not asserted.

---

# Chapter 27: The Supplement Pipeline

## 27.1 What Ships

Each paper ships with a supplement containing: (a) all scripts needed to reproduce every number; (b) the data files (corpus, catalog, registry, alias table); (c) result files (CSV, JSON, logs); (d) a requirements.txt (Python 3.14); (e) a README with recomputation commands.

## 27.2 The Rule

**If a number cannot be recomputed from the supplement, it should not be in the paper.** This rule has teeth: during preparation of this handbook, several numbers were found to be non-reproducible (e.g., "89/115 type agreement" was corrected to "82/115" after recomputation) and the papers were revised accordingly.

## 27.3 The Double-Annotation Protocol

The current corpus is a teaching skeleton. Publication-grade conclusions require double annotation with inter-rater reliability (Cohen's κ). The protocol is preregistered: two independent annotators, disagreement adjudication by a third party, κ reported with confidence interval. Until κ is reported, results are labeled exploratory.

---

# Chapter 28: Preregistration

## 28.1 What Was Preregistered

The uncertainty audit for the evidence-grading study was internally locked before the analyses were run: H1 (permutation-null FDR), A1 (bootstrap grade stability), A2 (dual-baseline sensitivity), A3 (extraction-error perturbation), and their thresholds. The plan is deposited with the supplement.

## 28.2 What Was Added After Review

The book-stratified permutation null and the support-stratum FDR decomposition were added after external review, flagged as such in the deposited plan. Results derived from the extension are labeled wherever reported.

## 28.3 The Honest Distinction

The analysis plan carries **no independent third-party timestamp**: it is an attestation, not proof. All "a priori / pre-specified" statements should be read as internal documentation. When an OSF timestamp is obtained, the wording upgrades to "preregistered."

---

# Chapter 29: Regulatory Alignment — FMH × GRAS

## 29.1 The 84.3% Finding

86 of 102 FMH substances have a US food-use pathway (GRAS affirmation/notification, or documented common food use). The 16 FMH-only substances follow a predictable two-part pattern: 13 botanical/fungal substances with DSHEA supplement status, plus 3 animal-derived substances.

## 29.2 The Method

Three-round matching: automated name cross-reference → knowledge-based classification → expert-led residual resolution. The internally locked analysis plan has no third-party timestamp. The GRAS determination is based on publicly available data, not on formal legal opinion.

## 29.3 The Non-Equivalence Warning

Listing overlap does not imply regulatory equivalence. Differences in permitted use levels, preparation forms, and purity standards require detailed negotiation. The 86-substance set is a starting pool for dialogue, not a harmonization conclusion.

---

# Chapter 30: The Five-Tuple

## 30.1 Why Substance Name Is Not Enough

The correct unit of description for regulatory divergence is not the substance name but the five-tuple: **substance × plant-part × botanical-origin × form × use**. Example: 杜仲 (bark, medicinal) vs. 杜仲叶 (leaf, food) are different regulatory objects despite sharing a botanical origin.

## 30.2 The Implication for AI Systems

An AI system that selects formulas by substance name alone cannot capture the regulatory complexity of real-world FMH products. The platform's knowledge layer must distinguish plant parts, processing forms, and use contexts—each of which may carry a different regulatory status in different jurisdictions.

## 30.3 The Research Agenda

Extending the regulatory alignment from the current US-only focus to the full four-region census (US, EU, Canada, Japan) is the next step. The four-region mapping reveals that Canada's TCMI monograph route backfills exactly the three animal-derived substances the US system rejects—demonstrating that "regulatory desert" is a jurisdiction-specific concept, not an absolute.

---

*This concludes the 30-chapter handbook draft. Comments and contributions welcome via GitHub PR.*
