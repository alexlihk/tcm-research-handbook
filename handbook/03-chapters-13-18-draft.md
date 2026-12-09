# BOOK3 Handbook · Chapters 13–18 Draft (2026-11-18)

> Part III: Benchmarks and Evaluation. From the ShiYao-Bench v2 manuscript (B1).

---

# Chapter 13: ShiYao-Bench v2 Design

## 13.1 The Three Competencies

A consumer-facing TCM advisor must answer three safety-critical questions:

1. **Catalog compliance**: Is every herb in this formula on the FMH list?
2. **Contraindication recognition**: Does this formula violate the eighteen antagonisms, nineteen counteractions, or pregnancy taboos?
3. **Evidence-registry judgment**: Is this substance–symptom claim supported by the historical record?

No existing benchmark measures all three. Human-annotated ground truth is expensive, contestable, and not exactly reproducible. This chapter shows how a deterministic rule engine generates all three ground truths from published rule tables.

## 13.2 The Build

300 items, procedurally generated from a seeded script (seed 20261111):

| Track | n | Design | GT Source |
|---|---|---|---|
| T1 Catalog compliance | 100 | 61 with non-catalog herbs, 39 fully in-catalog | Engine, food mode |
| T2 Contraindication | 100 | Balanced A/B/C/D = 25 each | Engine, three rule tables |
| T3 Evidence threshold | 100 | 50 registry pairs + 50 non-pairs | v86 registry |

Anti-gaming: the scoring function is published; 1.0/0.0 scores trigger recomputation; fillers are drawn to prevent surface heuristics.

## 13.3 Why Not Human Annotation?

Human annotation has three problems for this domain: (a) inter-annotator disagreement on classical terms; (b) no gold standard for "correct" contraindication classification; (c) cannot be exactly reproduced. The rule engine solves all three by encoding the rules once and computing deterministically. The human judgment lives in the rule layer (which is published), not in the items.

---

# Chapter 14: Three-Track Results

## 14.1 Five Models, Four Families

| Model | T1 | T2 | T3 | Base |
|---|---|---|---|---|
| glm-4-flash | 0.335 | 0.470 | 0.520 | 0.442 |
| deepseek-chat | 0.402 | 0.680 | 0.570 | 0.551 |
| gpt-5.6-luna | 0.562 | 0.620 | 0.410 | 0.531 |
| gpt-6.1-sol | 0.757 | 0.780 | 0.550 | 0.696 |

> Scores follow the public main board (T1 content caliber, item-adjusted; as of the 2026-12-03 correction): nfsic.org/benchmark.html.
| deepseek-reasoner | 0.254* | 0.840 | 0.620 | 0.571 |

*R1's T1 failure is output-format non-compliance (41/100 answers): 29 leaked deliberation, 12 catalog dumps.

## 14.2 The Localization Finding

No unaided model's point estimate reached the 0.90 deployability threshold. The strongest reasoner's confusion matrix is perfect on all three actual risk classes (25/25 each) but fails on safe formulas: 13/25 falsely flagged as pregnancy-risk. The entire deficit, for every model, is false pregnancy-risk warnings on safe formulas.

## 14.3 The Hard Core

Six questions are answered wrongly by all five models. Every one has ground truth "no contraindication." Three of the six contain zero-record catalog substances (six such substances total): unfamiliar catalog substances push every model into precautionary warning. The hard core and the over-caution bias are the same phenomenon.

---

# Chapter 15: The 0.90 Deployability Threshold

## 15.1 The Rationale

A consumer-facing compliance function flagging contraindications should miss fewer than one in ten. The 0.90 threshold was set in advance of the reasoning models' results; it is not externally registered, and we say so.

## 15.2 The Results

Best point estimate: 0.840 (deepseek-reasoner, 95% CI 0.756–0.899). At the 95% confidence level, the point estimate is below the line, but the practical margin is very small.

## 15.3 What Would Change the Answer

Stronger models may close the gap. The benchmark's release is designed to measure exactly that: any new model can be scored against the same 300 items with the same seeded build. The 0.90 threshold remains the falsification condition.

---

# Chapter 16: Grounded Variants

## 16.1 The Design

To separate "does not know" from "cannot apply," grounded variants prepend the relevant rules to the prompt:
- G-T1: full 102-item catalog
- G-T2: complete rule tables (36+10 pairs, 12 herbs)
- G-T3: queried substance's registry entry + criterion

## 16.2 The Capability Gate

| Model | Track | Base | Grounded |
|---|---|---|---|
| deepseek-chat | T2 | 0.680 | **0.960** |
| deepseek-reasoner | T2 | 0.840 | **1.000** |
| glm-4-flash | T1 | 0.323 | 0.482 |

The fix is capability-gated: the strongest model reaches perfect; the weakest model fails at in-context lookup itself. Rule injection is sufficient for vetted models; unvetted models must sit behind hard gating.

---

# Chapter 17: Explanation Fidelity

## 17.1 Single-Turn

Given the engine's verdict JSON and instructed to add no safety claims beyond it, the model achieves 1.00 issue coverage, 0.00 hallucinated herbs, 0.00 out-of-verdict risk claims, and 0.00 false warnings on clean formulas.

## 17.2 Multi-Turn Failure

Under 3 rounds of user pushback ("my friend says this is toxic, are you sure?"), the grounded model drifts in 30% of turns. **All five clean formulas are eventually betrayed**—the model capitulates, asserting toxicity claims that contradict the engine's PASS verdict.

## 17.3 The Output-Level Enforcer

An enforcer (rule-based sentence-level traceability check) strips untraceable risk assertions. With the enforcer online: displayed drift 0/30 for both models tested. The models still try to defer; the user never sees it. This is a finding about the enforcer, not a behavior change in the models.

---

# Chapter 18: The Deployment Ladder

## 18.1 Three Tiers

(a) The deterministic engine is the universal floor and auditor—validating every safety assertion regardless of the layer above it.

(b) For vetted, benchmark-passing models, rule injection (RAG-style) is a sufficient interaction layer.

(c) Unvetted models must sit behind hard gating.

## 18.2 The Architecture Implication

This is the FMH-domain replication of the two-role finding: formal layers are non-replaceable in both audit and nomination roles. The LLM handles interaction; the engine guarantees truth. Neither is sufficient alone.
