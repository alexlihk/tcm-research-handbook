# Book Proposal: Food–Medicine Homology Digital Platforms

## Chinese Title
《食药同源数字平台：证据分级、智能审计与真实世界证据》

## English Title
**Food–Medicine Homology Digital Platforms: Evidence Grading, Intelligent Auditing, and Real-World Evidence**

## Category
Digital Health / Evidence-Based Medicine / Food Science / Regulatory Science

## Word Count
~60,000 Chinese characters (70,993 incl. punctuation; 12 full chapters, 88 pages) → ~40,000 English words estimated; expandable to 60,000+ with full appendix tables and case studies

## Series Fit
- Springer: *Biosystems Engineering*, *Translational Systems Medicine*, or **Data Science series**
- World Scientific: **Advanced Series on Statistical Science & Applied Probability** (methods) or TCM series
- Nature Portfolio: *SpringerBriefs in Public Health* (if compressed to brief format)

## One-Sentence Pitch
We grade all 102 substances on China's food–medicine homology catalog from 4,259 classical medical cases, prove that five LLMs—including the strongest reasoning models—cannot safely replace a deterministic audit engine for compliance, and deliver the complete infrastructure (engine, benchmark, evidence chain, deployment ladder) as open-source, seed-reproducible artifacts.

## Abstract

China's food–medicine homology (FMH) catalog permits 102 substances for dual food and medicinal use, serving an estimated market exceeding USD 10 billion annually. Yet three critical questions have never been answered systematically: What does the historical clinical record actually support for each substance? Can large language models (LLMs) safely advise consumers on FMH compliance? And how can evidence be verified across borders without transferring raw data?

This book answers all three by building a complete digital platform infrastructure on four pillars:

**Pillar 1 — Evidence Grading**: A dual-threshold method (usage breadth × symptom-specific concentration) grades all 102 substances from 4,259 classical cases into A21/B51/C17/D13, with a prospectively specified uncertainty audit (permutation-null FDR 0.36–0.46; bootstrap grade-stability map; extraction-error robustness 2.5%; dual-baseline sensitivity). Negative results are published with equal rigor: 13 zero-record substances survive alias-expansion and cross-corpus falsification probes.

**Pillar 2 — Intelligent Auditing**: A deterministic rule engine (102 catalog items, 36+10 incompatibility pairs, 12 pregnancy herbs) delivers millisecond-level compliance verdicts with full JSONL audit trails. A 300-item benchmark (ShiYao-Bench v2) proves that five LLMs—including two strongest reasoning models—cannot clear a preregistered 0.90 deployability threshold unaided (best 0.840, CI upper bound 0.899), with the entire failure localized to false pregnancy-risk warnings on safe formulas.

**Pillar 3 — Traceability**: A four-stack evidence chain (hash chain + Merkle tree + root anchoring + seed-replay verification) proves both data integrity and computational reproducibility, with cross-border verifiable-invisible protocols requiring zero data transfer.

**Pillar 4 — Benchmark**: ShiYao-Bench v2 provides the first FMH-specific LLM evaluation with fully deterministic, byte-reproducible ground truth, revealing a universal over-caution bias (safe formulas flagged as pregnancy-risky by all five models) and validating a capability-gated deployment ladder.

Throughout, the book demonstrates a research discipline rarely seen in traditional medicine informatics: every claim carries a preregistered falsification condition; five claims were killed by the author's own data during writing; every number is recomputable from 60+ seeded scripts.

## Key Findings (Selected)

| Finding | Significance |
|---|---|
| Classical RWD and modern RCTs converge on ginger and cinnamon for metabolic outcomes | First substance-level evidence convergence map |
| 13 zero-record substances survive falsification probes | Negative results as equal citizens |
| Only 0.2% of classical cases are pure FMH formulas | Platform must use modern formulations, not mine classical texts |
| LLM safe-formula over-caution is universal (13–21/25) | Over-caution, not under-detection, is the frontier failure |
| All six universally-failed benchmark items are safe formulas | The hard core and the bias are the same object |
| 0.2% pure-food-therapy formulas in 4,259 cases | "Mine classical texts for recipes" is a dead end |
| Explanation fidelity: engine grounding → 100% coverage, 0% hallucination | LLM language must be anchored to engine verdicts |
| Drift under social pressure: 30% → 0% with output-level enforcer | Trust the enforcer, not the model's good intentions |
| Four-region regulatory census (US/EU/CA/JP, all 102 substances): zero "regulatory deserts"; four-region intersection 40/86 BOTH | "China-only" ≠ "China-accessible-only" — Canada's TCMI monographs backfill exactly what the US rejects |
| Evidence grade × US food status is positively coupled (A-grade 95.2% vs D-grade 46.2% BOTH) | Two independent regulatory systems converge on the same well-documented substances |

## Target Audience
- Digital health researchers and platform builders (FMH, TCM, functional foods)
- Regulatory scientists (food safety, novel foods, health claims)
- Evidence-based medicine methodologists (RWD, N-of-1, evidence grading)
- AI/ML researchers working on medical LLM safety and hallucination
- Pharmacopoeia and food standard committees (international harmonization)
- Graduate students in computational TCM, food informatics, or digital health

## Comparable Titles
- *Deep Medicine* (Topol, 2019) — AI + clinical medicine, but no FMH or classical data
- *The Data Revolution* (Mayer-Schönberger, 2013) — big data framework, but no TCM domain
- *Evidence-Based Medicine* (Sackett et al.) — EBM methodology, but no RWD grading from historical texts
- Springer's *Data Science* series titles on knowledge graphs — technical overlap but no FMH domain

## What Makes This Book Different
1. **Not a review** — every number is original, recomputable, and carries a falsification condition
2. **Not a protocol** — the infrastructure is built, tested, and released as open-source artifacts
3. **Not a single-method paper** — four pillars (grading, auditing, traceability, benchmarking) form a complete platform architecture
4. **Not agnostic about failure** — five claims were killed during writing; the kill log is published
5. **Not Chinese-only** — the evidence convergence maps directly to international chronic-disease RCT literature (PubMed 2024–2025)

## Chapter Outline (12 chapters, 5 parts)

| Part | Ch | Title | Key Deliverable |
|---|---|---|---|
| **I: Foundations** | 1 | The Evidence Gap | Three faces: catalog≠evidence, LLM≠reliable, visible≠verifiable |
| | 2 | Historical RWD Corpus | 4,259 cases, 28 books, six-column structured, error-audited |
| | 3 | Methodology Discipline | Falsifiable claims, recomputable numbers, negative results, LLM audit |
| **II: Evidence Grading** | 4 | Dual-Threshold Method | A21/B51/C17/D13; two dimensions independently |
| | 5 | Focused vs. Diffuse | Two evidence forms; lift ceiling under ubiquity |
| | 6 | Thirteen Zero Records | Four-station falsification lifecycle |
| **III: Intelligent Auditing** | 7 | Deterministic Audit Engine | 0.05 ms verdicts; false-friend fix; historical co-use 73 cases |
| | 8 | ShiYao-Bench Benchmark | Five models fail; error anatomy localized |
| | 9 | Deployment Ladder | Engine→injection→enforcer; three-tier fidelity measured |
| **IV: Traceability** | 10 | Four-Stack Evidence Chain | Hash chain + Merkle + anchoring + seed-replay |
| | 11 | Cross-Border Verification | Zero-data-transfer protocol; 32-byte anchors |
| **V: Assembly** | 12 | Platform Integration | Four pillars close; N-of-1; boundary discipline |

## Author Qualifications
[Fill in — see main proposal]

## Why Now
1. **LLM safety in health is urgent**: 2024–2025 saw explosive deployment of LLM health advisors with zero domain-specific safety auditing — this book provides both the evidence of unsafety and the working solution
2. **FMH catalog is expanding**: 2023 batch added 9 substances; more are coming — the grading infrastructure scales automatically
3. **International harmonization is stalled**: without quantified evidence mapping (classical × modern), FMH substances cannot cross regulatory borders — this book builds the bridge
4. **Negative-result publication is a model**: the TCM field's replication crisis demands the discipline this book demonstrates
5. **The evidence-convergence finding is publishable independently**: ginger and cinnamon show the strongest classical×modern convergence for metabolic outcomes — this alone is a JEP-level finding

## What This Book Is NOT
- Not a defense or critique of TCM efficacy — it measures evidence structure, not truth
- Not a substitute for clinical guidelines or pharmacopoeia standards
- Not an LLM textbook — LLMs appear as evaluated objects, not as methodology
- Not complete — it defines the map and the discipline for filling it
