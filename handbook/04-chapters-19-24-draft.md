# BOOK3 Handbook · Chapters 19–24 Draft (2026-11-18)

> Part IV: Known Failures. The negative results are published with the same rigor as the positive ones. This is the handbook's most important part.

---

# Chapter 19: The Lexical Gap

## 19.1 The Observation

Classical case books use colloquial symptom descriptions ("胃口不好", "睡不著"). The Shanghan Lun vocabulary uses classical terms ("不欲飲食", "不得臥"). When we try to map the 1,429 unique symptom words from the case corpus to the 208-term Shanghan Lun vocabulary, only 30% succeed.

## 19.2 Three-Layer Decomposition

| Layer | Coverage | A-direction match |
|---|---|---|
| Exact match (v0) | — | 2/126 |
| + Literal/繁簡 (L1+L2) | 9% | — |
| + LLM semantic (L3) | 30% (ceiling) | 7/126 |

## 19.3 The Domain Diagnosis

Of the 426 mappable words, only 13% (57 words) match by literal or substring inclusion. 87% (369 words) require LLM semantic bridging. The gap is not in how things are written—it is in **what conceptual system** is being used. Classical medicine describes the body in one vocabulary; modern patients describe it in another. They are different worlds.

## 19.4 Architecture Implication

Cross-domain testing cannot use formal-layer direct matching. The hybrid architecture (LLM proposes, formal layer audits) is not a design preference—it is forced by the data.

---

# Chapter 20: The Over-Caution Bias

## 20.1 The Observation

Every LLM tested, from glm-4-flash to deepseek-reasoner, converts uncertainty on safe formulas into pregnancy-risk warnings. The base models flag 15–18 of 25 safe formulas; the strongest reasoner flags 13 (plus 3 unparsable).

## 20.2 The Mechanism

Five of the six universally failed questions contain zero-record catalog substances (乌梢蛇, 罗汉果, 蝮蛇, 灵芝, 杜仲叶). Unfamiliarity reads as danger: if the model has never seen a substance in its training data, it defaults to warning.

## 20.3 Why This Matters

The over-caution bias is not a capability artifact that scale will wash out. It is the residual failure mode at the frontier. A system that blocks every safe formula containing an unfamiliar herb is not deployable, even if it never misses a real risk.

## 20.4 The Fix

The deployment ladder (Chapter 18): the engine, which has no unfamiliarity bias (it checks rules, not familiarity), must audit every assertion the LLM makes. The LLM proposes; the engine disposes.

---

# Chapter 21: The Word-Table Constraint Loop

## 21.1 The Problem

When the B-direction analysis (growing herb–symptom associations from case data) uses only herbs from the classical registry (157 herbs), the resulting clusters are structurally guaranteed to look "classical." The herbs were selected because they appear in classical texts; finding classical-looking clusters is circular.

## 21.2 The Negative Control, Run Anyway (v380, 2026-11-19)

Chapter text originally said a permutation null "would test whether the clustering is stronger than random" but dismissed it as insufficient. We ran it: **10,000 marginal-preserving permutations** (seed 99000) re-pair the 11,260 herb tokens with shuffled symptom tokens, within the identical word table and marginals. Result (`results/v380_permutation_control.json`):

| Statistic | Observed | Null (mean ± SD) | p |
|---|---|---|---|
| Qualifying pairs (lift ≥3, count ≥3) | **1,174** | 0.67 ± 0.81 | < 0.0001 |
| Max lift | **199.6** (赤小豆→爪目皆黄) | 3.96 | < 0.0001 |

Random pairing inside the same vocabulary produces almost nothing classical-looking. The clustering is case-data-driven, not a word-table artifact. The "any pairing in this vocabulary looks classical" version of the circularity is **killed**.

## 21.3 What the Control Does Not Kill

The residual circularity is one level up: the corpus itself (classical case books) and the herb table were both selected from classical sources, so the control cannot show the clusters match *independently validated* clinical reality. And the per-entry false-discovery fraction (Chapter 23) remains 0.36–0.46: the ensemble is far above chance, but roughly a third of individual entries may still be null.

## 21.4 The Honest Response (Revised)

The B-direction conclusion is upgraded from "constructive effect not excluded" to: **under the classical vocabulary projection, case-data clustering far exceeds a marginal-preserving random-pairing null (1,174 vs 0.67, p < 0.0001); individual entries remain hypothesis-screening candidates (FDR 0.36–0.46), not validated discoveries.** The ensemble signal is real; entry-level reliability is separately bounded.

---

# Chapter 22: The 6.8% Coverage Rate

## 22.1 The Finding

Of 2,027 named prescriptions in 4,259 classical cases, only 6.8% (138, Wilson CI 5.8%–8.0%) exactly match the 264-formula classical registry. This means: if a TCM AI system can only select formulas from the registry, it cannot express 93% of the historical prescription record.

## 22.2 The Lower Bound

The 6.8% is a **lower bound** because: (a) modified formulas (桂枝汤去芍药加附子) are counted as non-matches; (b) synonym formulas (桂枝加桂 vs 桂枝湯加桂) are counted as non-matches; (c) the registry contains only 264 of the thousands of formulas in actual use.

## 22.3 The Benchmark Implication

Any benchmark that tests formula selection within the registry measures mastery of the classical system, not clinical prescribing accuracy. The two are related through the 6.8% coverage rate, which acts as a correction factor.

---

# Chapter 23: The False-Discovery Fraction

## 23.1 The Finding

The registry criterion (co-occurrence ≥3, lift ≥3) admits an expected 36–46% null entries under permutation testing. This means: approximately one-third to one-half of the "discovered" associations would arise by chance alone.

## 23.2 The Non-Monotonicity

The FDR does not concentrate in weak entries: high-support substances (≥50 cases) have FDR 0.34–0.45; mid-support substances have 0.44–0.51. Restricting to the strongest members does not rescue reliability.

## 23.3 The Consequence

Registry pairs are **descriptive curations and hypothesis-screening candidates, not validated discoveries**. This wording is converted from a caveat into a measured quantity by the permutation audit. Every downstream use of registry pairs must carry this label.

---

# Chapter 24: Thirteen Zero-Record Substances

## 24.1 The List

| Substance | Latin | Batch | Status |
|---|---|---|---|
| 乌梢蛇 | *Zaocys dhumnades* | 2002 | Zero records |
| 蝮蛇 | *Gloydius brevicaudus* | 2002 | Zero records |
| 代代花 | *Citrus aurantium* var. *amara* | 2002 | Zero records |
| 余甘子 | *Phyllanthus emblica* | 2002 | Zero records |
| 沙棘 | *Hippophae rhamnoides* | 2002 | Zero records |
| 罗汉果 | *Siraitia grosvenorii* | 2002 | Zero records |
| 鱼腥草 | *Houttuynia cordata* | 2002 | Zero records |
| 枳椇子 | *Hovenia dulcis* | 2002 | Zero records |
| 菊苣 | *Cichorium intybus* | 2002 | Zero records |
| 黄芥子 | *Sinapis alba* | 2002 | Scope artifact |
| 灵芝 | *Ganoderma lucidum* | 2023 | Zero records |
| 杜仲叶 | *Eucommia ulmoides* leaf | 2023 | Scope artifact |
| 山柰 | *Kaempferia galanga* | 2019 | Zero records |

## 24.2 The Falsification Lifecycle

Each substance was tested against:
1. **Alias probe**: 24 additional historical aliases matched—total yield: 1 case (far below the ≥3-case threshold). All zero-record findings hold.
2. **Cross-corpus probe**: matched against an independent 42-book annotation corpus (13,940 entries)—zero D substances gained ≥3 entries.
3. **Historical reading**: several substances (罗汉果, 沙棘, 鱼腥草) are modern-popular items whose rise postdates the corpus. Zero records is a fact about the corpus period, not a verdict on the substances.

## 24.3 The Falsification Target

We publish the D-list precisely so that each item remains a concrete target for corpus expansion. If any substance gains ≥3 cases in an expanded corpus, the zero-record claim for that substance is killed. This is how negative results drive the research agenda forward.
