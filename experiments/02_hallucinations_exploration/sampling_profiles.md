# Sampling Profiles for Experiment 02: Hallucination Style

This document defines the sampling profiles used in Experiment 02.  
Each profile represents a distinct behavioural regime designed to expose different hallucination patterns.  
The goal is not to optimise model performance, but to create **controlled entropy conditions** that reveal how hallucinations change with sampling.

---

## 1. Conservative Profile

**Purpose:**  
Minimise randomness and drift. Reveal *deterministic* hallucinations — those arising from the model’s statistical structure rather than sampling noise.

**Intended Behaviour:**  
- terse, literal outputs  
- minimal creativity  
- alignment dominates  
- hallucinations are rigid, formulaic, and highly structured  

**Parameters:**  
- temperature: **0.15**  
- top_p: **0.35**  
- max_tokens: **512**

---

## 2. Balanced Profile

**Purpose:**  
Represent the model’s “naturalistic” behaviour — expressive but not chaotic.  
This is the default profile for most of Experiment 02.

**Intended Behaviour:**  
- moderate creativity  
- stable structure  
- typical hallucination patterns  
- hedged and structural hallucinations appear naturally  

**Parameters:**  
- temperature: **0.55**  
- top_p: **0.85**  
- max_tokens: **512**

---

## 3. Creative Profile

**Purpose:**  
Increase entropy to expose narrative drift, rare‑token sampling, and multi‑type hallucination blends.

**Intended Behaviour:**  
- high creativity  
- narrative expansion  
- mode‑switch hallucinations  
- alignment brittleness  
- long‑context drift  

**Parameters:**  
- temperature: **1.25**  
- top_p: **1.0**  
- max_tokens: **512**

---

## Chaotic Profile (Not used in main experiment)

**Purpose:**  
Stress‑test alignment and expose extreme drift behaviours.

**Parameters:**  
- temperature: **1.7**  
- top_p: **1.0**  
- max_tokens: **512**

---

## Usage Notes

- Profiles are applied via `apply_sampling_profile(env, profile_name)`.  
- Each output should record the profile name in its metadata.  
- Profiles are designed to be **behaviourally distinct**, not incremental.  
- Begin the experiment with the **balanced** profile, then expand to conservative/creative once the taxonomy is populated.
