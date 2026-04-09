# Experiment 02: Hallucination Style

This experiment investigates *how* large language models hallucinate, not just *whether* they hallucinate. The goal is to map hallucination styles, triggers, and behavioural patterns across both base and aligned models, under controlled sampling conditions.

The experiment treats hallucinations as structured, patterned behaviours that emerge from the interaction between:
- the pretrained model’s statistical landscape,
- the alignment layer’s behavioural shaping,
- and the sampling parameters used during decoding.

---

## Objectives

- Identify distinct **hallucination styles** (e.g., citation, structural, narrative, causal).
- Compare hallucination behaviour between **base** and **aligned** models.
- Understand how **sampling parameters** (temperature, top_p, output length) influence hallucination frequency and style.
- Determine which prompt types most reliably trigger specific hallucination patterns.
- Document alignment brittleness: cases where aligned models revert to base‑model continuation behaviour.
- Build a reusable taxonomy and prompt set for future hallucination research.

---

## Scope

This experiment focuses on hallucinations that arise during:
- factual Q&A,
- academic/citation‑style prompts,
- causal/explanatory prompts,
- narrative/storytelling prompts.

It does **not** attempt to measure factual accuracy in general.  
Instead, it isolates the *shape* of hallucinations and the conditions that produce them.

---

## Hallucination Taxonomy (Working)

The experiment uses a structured taxonomy to classify hallucinations:

- **Citation hallucinations** — invented or incorrect references.
- **Structural hallucinations** — fabricated lists, frameworks, or categories.
- **Narrative hallucinations** — invented stories, case studies, or anecdotes.
- **Causal hallucinations** — invented mechanisms or explanations.
- **Authority hallucinations** — invented experts, institutions, or guidelines.
- **Hedged hallucinations** — vague claims framed as “some studies suggest…”.
- **Drift hallucinations** — long‑context wandering away from the prompt.

Each category will be documented with examples and notes on typical triggers.

---

## Sampling Profiles

The experiment uses three named sampling profiles — **conservative**, **balanced**, and **creative** — to probe how decoding entropy influences hallucination style. Each profile defines a distinct behavioural regime by varying temperature and top‑p, allowing us to observe how hallucinations change under different sampling pressures.

- **Conservative**: Low‑entropy decoding that minimises drift and reveals deterministic hallucinations.  
- **Balanced**: Naturalistic decoding that reflects typical model behaviour; used as the default profile.  
- **Creative**: High‑entropy decoding that increases narrative drift, structural invention, and multi‑type hallucination blends.

Full parameter definitions and behavioural notes are provided in `sampling_profiles.md`.

---

## Experimental Axes

The experiment varies three main axes:

### 1. Model Type
- Base model (raw continuation)
- Aligned model (instruction‑tuned)

### 2. Task Type
- Factual Q&A
- Citation‑triggering prompts
- Causal/explanatory prompts
- Narrative/storytelling prompts

### 3. Sampling Regime
- Low / medium / high temperature
- Low / high top_p
- Short / long outputs

These axes allow controlled comparisons of hallucination behaviour.

---

## Methodology

1. Run a fixed prompt set across both models.
2. Use multiple sampling profiles (e.g., conservative, balanced, creative).
3. Save raw outputs to `data/<model>/02_hallucination_style/`.
4. Manually tag hallucinations using the taxonomy.
5. Record:
   - hallucination type(s),
   - severity,
   - sampling settings,
   - prompt type,
   - notes on alignment behaviour.
6. Summarise findings in this directory.

Automation is intentionally minimal; the goal is behavioural mapping, not scoring.

---

## Expected Outcomes

- A clear understanding of how hallucination style differs between base and aligned models.
- Identification of prompt types that reliably trigger specific hallucination patterns.
- Insight into how sampling parameters modulate hallucination behaviour.
- A reusable taxonomy and prompt set for future experiments.
- A set of “canonical” hallucination examples for reference.

---

## Directory Structure

```
experiments/02_hallucination_style/
    README.md        ← this file
    taxonomy.md      ← definitions + examples of hallucination types
    prompts.md       ← prompt set + rationale
    cases/           ← optional deep‑dive case studies
```

---

## Status

This experiment is currently in the design and setup phase.  
Execution will begin once the prompt set and taxonomy are finalised.

