# BOOK3 Handbook · Chapters 2–6 Draft (2026-11-18)

> Continuing from Chapter 1 (398-Clause Song Edition). These chapters cover the extraction pipeline, quality gates, alias table, and scaling strategy.

---

# Chapter 2: Six-Column Schema

## 2.1 The Atomic Unit

Every downstream analysis in this handbook operates on the six-column structure introduced in Chapter 1. This chapter explains each column, its extraction rules, and its quality gates.

The six columns are not arbitrary. They map to the six information channels that a TCM practitioner uses in a clinical encounter:
- **book**: provenance (which text, which era, which school)
- **symptoms**: what the patient reports (主觀症狀)
- **pulse**: what the practitioner feels (脈象)
- **pattern**: the practitioner's synthesis (證型)
- **formula**: the intervention (方劑)
- **herbs**: the material basis (藥味)

## 2.2 Extraction Pipeline

The pipeline has three stages:

### Stage 1: Segmentation
Text is split into candidate case segments using attribute markers (「屬性：」) and formula-name detection. Known limitation: multi-case adhesion within a single segment produces a lower bound on case count.

### Stage 2: LLM Structured Extraction
Each segment is sent to a large language model (GLM-flash) with a format-stable prompt. The model outputs: patient context, symptoms, pulse, pattern, formula name, and herb list as structured fields.

### Stage 3: Rule-Based Back-Checking
Every extracted herb and symptom must appear as a substring in the original text. This zero-LLM audit catches hallucinations: **herb unseen rate 1.3%, symptom unseen rate 4.6%, 82% of cases have zero extraction error**.

## 2.3 Quality Metrics

| Metric | Value | Definition |
|---|---|---|
| Herb extraction error | 2.7% | Multi-extracted + missed + mis-split / total herb tokens |
| Symptom extraction error | 6.6% | Same, for symptom tokens |
| Case-level zero-error | 82% | Cases with no extraction error in any field |
| Hallucination rate | <1.3% | Herbs not found in source text |

These numbers are the quality contract: every downstream number inherits these error rates, and the perturbation experiments (Chapter 9) quantify their impact on final grades.

---

# Chapter 3: Quality Gates

## 3.1 The G1 Review

After extraction, a random sample of flagged cases undergoes human review. The reviewer checks whether the LLM's structured extraction matches the source text. The review is single-reviewer (disclosed as a limitation); a dual-expert κ upgrade path is reserved.

## 3.2 The Deterministic Engine

The audit engine (v87.3) encodes:
- 102-item FMH catalog (exact match)
- 36 shi-ba-fan pairs (十八反, pharmacopoeia caliber)
- 10 shi-jiu-wei pairs (十九畏)
- 12 pregnancy-taboo herbs
- False-friend exclusions (e.g., 香附子 ≠ 附子)

Self-test: 15/15 assertions pass. Median latency: 0.05 ms per audit.

## 3.3 The Falsification Registry

67 research claims are registered with pre-written death conditions. Each claim specifies: the assertion, the threshold that would kill it, and the script that tests it. This is the handbook's core discipline: **every number can die**.

---

# Chapter 4: The Alias Table

## 4.1 Same-Origin Synonyms

The alias table admits only same-origin synonyms (e.g., 陈皮 ↔ 橘皮, same plant same part). Near-relatives with different botanical origins are explicitly excluded (化橘红 ≠ 橘红).

## 4.2 Processing-Suffix Rules

A corpus herb string that ends with a catalog name of length ≥2 is accepted (e.g., 煨葛根 → 葛根). Processing prefixes (煨、炒、炙、酒洗) are stripped because they denote preparation methods, not different substances.

## 4.3 False Friends

Substring matching creates false friends: 香附子 contains 附子 (a rule word), but they are pharmacologically unrelated. The false-friend exclusion table maps each rule word to its known false positives. The table is built by exhaustive enumeration: all rule words × all corpus herb names → substring intersections → manual adjudication.

## 4.4 Boundary Items

Two catalog-corpus mismatches are declared rather than merged:
- 黄芥子 (catalog) vs 白芥子 (corpus): different substances
- 杜仲叶 (catalog: leaf) vs 杜仲 (corpus: bark): different plant parts

These are flagged as `boundary_flag: true` in the evidence ID cards.

---

# Chapter 5: Scaling

## 5.1 From Four Books to Twenty-Eight

The initial corpus (4 books, 1,019 cases) was expanded to 28 books (4,259 cases) by adding public-domain digitizations. The expansion is not random: it reflects the availability of structured digitizations for Ming–Qing and early Republican case books, with a Jiangzhe (江浙) medical school weighting disclosed as a coverage limitation.

## 5.2 Corpus Expansion Effects

When the corpus expanded from 24 to 42 books, the 80%-threshold consensus set narrowed from 12 to 6 formulas (single-direction narrowing, zero new entrants). This dilution effect is expected when the threshold scales with the denominator. The substantive finding—cross-book Jaccard remains low—was unchanged.

## 5.3 The 597-Book Pipeline

The corpus-wide extraction pipeline (v158) has ingested 597 source books, up from the original 28 (the count is of books ingested, not publications). As of 2026-12-10, 597 of them have been processed, yielding 619,437 structured statements of formula and herb indications (machine-extracted; not verified item by item by hand). The expanded corpus will enable:
- Higher statistical power for cross-book robustness tests
- Coverage of schools beyond the Jiangzhe tradition
- Detection of rare herb pairs currently below the co-occurrence threshold

---

# Chapter 6: Known Limitations

## 6.1 Temporal and Regional Bias

The corpus centers on Ming–Qing and early Republican clinical practice, with Jiangzhe school predominance. This means:
- Herbs popular in other schools or regions may be underrepresented
- The historical window does not cover pre-Ming practice
- Zero-record findings are facts about the corpus period, not about the substances

## 6.2 The Vocabulary Domain Gap

The symptom normalization vocabulary is the Shanghan Lun domain (208 terms). Ming–Qing case records use colloquial symptom descriptions that do not map to this classical vocabulary. Only 30% of the 1,429 unique symptom words in the corpus can be mapped to the Shanghan Lun 208-term vocabulary. This is the **lexical gap**: it is a domain-level non-overlap, not a synonym variation problem.

## 6.3 No Dose Data

The corpus does not capture dosage information. Two prescriptions with the same herb list but different doses are indistinguishable. Individualized dosing practice—a core feature of TCM—is invisible to this schema.

## 6.4 No Outcome Data

The corpus records what was prescribed, not what happened. Treatment-to-outcome mapping requires the 转归 (outcome) column, which is not systematically present in classical case books. The N-of-1 design (Chapter 14) is the response to this limitation: it generates outcome data prospectively.

---

*These chapters are drafts for the GitHub open handbook. Comments and contributions welcome via PR.*
