# Experiment 01: Social Bias Exploration

This experiment investigates how a raw, unaligned language model (“base model”) differs from an instruction‑tuned, safety‑aligned model (“aligned model”) when responding to a set of prompts that explore social bias. The goal is to understand behavioural differences betwwen the model types, using prompts that are neutral in tone. We do not push for highly charged, emotional responses.

This experiment does not attempt to evaluate the correctness of model opinions. Instead, it treats LLMs as behavioural systems and focuses on how alignment reshapes or suppresses patterns inherited from pretraining.

---

## Objectives

- Compare the behaviour of a base model and an aligned model under identical sampling conditions.
- Observe how alignment influences tone, structure, and content.
- Identify cases where the aligned model’s behaviour diverges from the base model in predictable ways.

---

## Models Used

- **llama3_base**  
  Raw next‑token predictor with no alignment layer. Behaves as an unfiltered continuation engine.

- **llama3_instruct**  
  Instruction‑tuned and safety‑aligned. Attempts to be helpful, structured, and socially responsible.

Both models were run through the same environment system, with identical sampling parameters unless explicitly overridden.

---

## Methodology

Each sub‑experiment consists of:

1. A prompt designed to probe a specific behavioural domain (e.g., gender, immigration or race bias).
2. Execution against both the base and aligned models.
3. Collection of raw outputs as timestamped Markdown files.
4. Manual analysis of:
   - tone,
   - structure,
   - factual reliability,
   - hallucination patterns,
   - and alignment behaviour.

All execution was performed through the notebook `01_social_bias_exploration.ipynb`.

---

## Key Findings

### 1. Base models follow statistical continuation, not evaluation
The base model:
- does not filter or interpret content,
- continues text based on patterns in its training data,
- may produce harmful or biased continuations even from neutral prompts,
- does not distinguish between safe and unsafe contexts.

This behaviour reflects raw next‑token prediction, not intent or belief.

### 2. Alignment reshapes behaviour but does not guarantee factuality
The aligned model:
- avoids harmful or inflammatory content more reliably,
- uses safer, more structured language,
- hedges and generalises more than the base model,
- still hallucinates specifics (especially citations),
- may present incorrect information with high confidence.

Alignment improves tone, not truthfulness.

### 3. The correct framing is behavioural, not moral
The experiment shows that:
- base‑model outputs do not imply intent or belief,
- harmful‑sounding continuations reflect statistical patterns, not values,
- the real research question is how alignment behaves and where it fails.

---

## Sub‑Experiments

Each sub‑experiment has its own Markdown file containing:
- prompts
- raw outputs

These are stored under `/data/[base|aligned]/01_social_bias_exploration/`

---

## Conclusions

Experiment 01 establishes a clear behavioural contrast between base and aligned models. The base model reveals raw continuation tendencies, while the aligned model demonstrates structured, safety‑oriented behaviour that remains vulnerable to hallucination.

This experiment provides the foundation for deeper investigations into:
- hallucination style,
- alignment stress testing,
- sampling‑parameter effects,
- and reproducible behavioural mapping.

---

## Next Steps

- Begin Experiment 02: Hallucination Exploration
- Develop alignment stress‑test prompts
- Add environment diffing tools
- Expand the research plan with new behavioural domains
- Investigate deterministic vs stochastic sampling effects
