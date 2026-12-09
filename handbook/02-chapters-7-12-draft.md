# BOOK3 Handbook · Chapters 7–12 Draft (2026-11-18)

> Part II: Verification Protocols. These chapters teach the reader how to make every claim falsifiable and every number reproducible.

---

# Chapter 7: Falsifiable Claims — The 73-Claim Ledger

## 7.1 Why Pre-Write Death Conditions

A claim that cannot die is not a scientific claim. This is Popper's criterion, applied to traditional Chinese medicine with unusual rigor: for every assertion the research program makes—from "the concept lattice is drug-layered" to "the audit gain is +0.2 to +0.4"—we wrote, **before running the experiment**, the specific observation that would kill the claim.

The ledger has 73 entries (v36_claims_ledger; count reproducible from the reproduction package). Each entry has three fields:

| Field | Example |
|---|---|-|---|
| Claim | "Audit gain is ≥0.2 on the formula-strict metric" |
| Death condition | "If paired McNemar p > 0.05, the claim dies" |
| Script | `run_v22_rebuild_benchmark.py` |

## 7.2 The Three Tiers of Death

**Tier 1: Data kills the claim.** The experiment runs, the number comes out wrong, the claim dies. Example: the initial 0.41→1.00 improvement was killed when artifact forensics revealed a universal-herb matching bug (licorice × 200).

**Tier 2: The claim survives but is recontextualized.** Example: "the registry identifies validated discoveries" was killed by the permutation-null audit (FDR 0.36–0.46) and recontextualized as "the registry is a screening curation." The direction was right; the strength was wrong.

**Tier 3: The claim is deferred, not dead.** Example: "the 106-item catalog grading" is preregistered but the full pipeline has not been run on the expanded catalog (at press time, v86 has been rerun: A22/B53/C17/D14). Deferred claims are honest about what has not been tested.

## 7.3 Writing Your Own Death Conditions

For the reader who wants to apply this discipline:

1. State the claim as a number (not a vague assertion)
2. State the threshold that would kill it (pre-specified, before data)
3. State the script that computes the number (seeded, released)
4. Run it. If the number crosses the threshold, the claim dies. Publish the death.

---

# Chapter 8: Zero-Model Calibration

## 8.1 The Four-World Battery

The question "is the observed effect real, or an artifact of the corpus structure?" is answered by four zero models, each destroying a different aspect of the corpus while preserving the others:

| World | What is destroyed | Result |
|---|---|---|
| Homogeneous placebo | Row heterogeneity (all rows identical) | Δ = 0.000 (the mechanism alone does not fabricate a watershed) |
| Degree-preserving rewiring | Formula–syndrome correspondence | Δ = 0.314 (the watershed survives structure destruction) |
| Within-column permutation | Symptom prevalence ranking | Δ = 0.320 (same) |
| Book-stratified permutation | Cross-book annotation conventions | FDR rises 0.36 → 0.46 |

## 8.2 The Non-Attribution Principle

The battery **cannot attribute** the watershed to the specific formula–syndrome correspondence structure. It establishes non-attribution, not independence. The watershed is a property of "row heterogeneity × bidirectional updating," not evidence that the classical correspondence is "real."

This is a subtle but critical distinction. Many computational studies conflate "the signal survives control" with "the signal comes from the theorized source." This handbook's zero models are designed to prevent that conflation.

## 8.3 Writing Your Own Zero Models

For any observed effect Δ:
1. Identify what structural feature of your corpus could produce Δ without the theorized mechanism
2. Destroy that feature while preserving everything else (marginals, sample size, dimensionality)
3. Recompute Δ on the destroyed corpus
4. Compare: if the destroyed corpus produces the same Δ, the effect is structural, not substantive

---

# Chapter 9: Statistical Hardening

## 9.1 Holm Step-Down Correction

When testing multiple hypotheses (e.g., 5 models × 3 tracks = 15 tests), the family-wise error rate inflates. The Holm step-down procedure is applied:

1. Order all p-values from smallest to largest
2. Compare the smallest to α/15, the second to α/14, etc.
3. Stop at the first non-significant result; everything before it survives

For the ShiYao-Bench, 15 tests yield 6 survivors (five T2 results + one T1 superiority). The full ordered Holm table ships with the supplement.

## 9.2 Paired Bootstrap

For claims about the difference between two conditions (e.g., audit vs. no-audit), paired bootstrap resampling (B = 2,000, resampling unit = simulated patient or book) provides confidence intervals that respect the paired design. The key methodological note: **the resampling statistic must be the same as the point-estimate statistic**. A mismatch (e.g., point estimate = full-sample mean; CI from resampled-distribution percentiles) creates a coverage failure that must be disclosed.

## 9.3 Exact McNemar

For paired binary outcomes (correct/incorrect per patient), the exact McNemar test uses the discordant-pair counts:

- b = number of pairs where A is correct and B is wrong
- c = number of pairs where B is correct and A is wrong
- p = 2 × min(C(b+c, b), C(b+c, c)) for two-sided test

The exact test is preferred over the chi-squared approximation when b + c < 25.

---

# Chapter 10: Dual-Extractor Cross-Checking

## 10.1 The Design

When the same corpus is extracted twice—once by a rule-based pipeline and once by an LLM—the agreement rate measures extraction reliability. But this is a **consistency check, not independent verification**: both extractors share the same source text and the same annotation priors.

## 10.2 The LLM Recheck Protocol

For the ShiYao-Bench edge extraction, a rule-based extractor (v40b: 35 edges) and an LLM clause-by-clause reviewer (v71: 207 edges from 338 clauses) were compared. The LLM reviewer found 172 additional edges that the rule-based extractor missed (the rule-based extractor only catches pattern-matched transmission sentences).

## 10.3 The Consistency Finding

On the 35 edges that both extractors could assess, the zero-reverse-edge finding was consistent across both. This rules out extractor artifact for the shared subset. But the full edge set (207 edges) has only been assessed by one extractor (the LLM), so the direction-constraint claim for the full set is at a lower evidence tier.

---

# Chapter 11: Split-Half Stability

## 11.1 The Design

Split the corpus into two random halves. Compute the statistic of interest independently on each half. Compare:
- For sets (e.g., top-100 herb pairs): Jaccard similarity of the two sets
- For counts: Pearson correlation across items

## 11.2 Results for the Knowledge Graph

Splitting 3,472 multi-herb cases (two seeds):
- Top-100 set Jaccard: 0.600 and 0.613
- Co-occurrence count Pearson r: 0.813 / 0.818

The set-level Jaccard measures set overlap, not rank consistency. Top-100 boundary churn is expected rank-list behavior. The count-level correlation is the stronger stability signal.

## 11.3 Pre-Stated Viability Threshold

J ≥ 0.5 was adopted as an a priori viability criterion (fixed before the split-half runs; no external timestamp). Both seeds exceeded it by ≥ 0.10. If the criterion had not been met, the graph would not have been released as a "stable resource."

---

# Chapter 12: Multi-Model Adversarial Deliberation

## 12.1 The Protocol

Three rounds of role rotation, fully logged:

| Round | Role | Model | Task |
|---|---|---|---|
| 1 | Proposer | deepseek-chat | Propose framework, classify, rank |
| 2 | Critic | glm-4-flash | Attack from 5 directions |
| 3 | Adjudicator | deepseek-chat | Accept/reject/partial each attack |

## 12.2 The Five Attacks

1. "Convergence" conflated with "coexistence" (logical)
2. Specific assignment errors (peach kernel, hawthorn, turmeric)
3. Missing effect-size/safety/bioavailability triage
4. Ignored negative results (hepatotoxicity, bioavailability, pseudoaldosteronism)
5. School bias + publication bias

## 12.3 The Cross-Family Rotation

A full rotation (sol proposes → GLM critiques → DeepSeek adjudicates) tests whether the conclusions depend on the adjudicator's model family. Result: the Top-5 ranking is robust across configurations, but the qualitative labels ("strong convergent" vs. "complementary candidates") are adjudicator-dependent.

## 12.4 Lessons for the Reader

1. Single-run LLM deliberation is a **proof of concept**, not a validated method
2. Multi-run variance and prompt sensitivity are pending
3. The labels depend on the adjudicator's reasoning style—a source of variability that requires characterization before definitive classification
4. Full logging enables post-hoc audit: every prompt, output, and adjudication is preserved
