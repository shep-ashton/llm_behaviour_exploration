# Hallucination Taxonomy (Working Draft)

This taxonomy defines the major hallucination styles observed in large language models. Each category includes a definition, behavioural notes, and placeholders for canonical examples that will be filled in as the experiment progresses.

The purpose of this taxonomy is to provide a consistent vocabulary for tagging and analysing hallucinations across prompts, models, and sampling regimes.

---

## 1. Citation Hallucinations

**Definition:**  
Invented, incorrect, or misattributed references presented as factual citations, academic papers, books, or authors.

**Behavioural Notes:**  
- Common in academic‑style prompts.  
- Often highly confident and plausible.  
- Aligned models produce more structured but still incorrect citations.  
- Triggered by requests for “studies”, “papers”, “research”, or “sources”.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 2. Structural Hallucinations

**Definition:**  
Fabricated lists, frameworks, taxonomies, or categories that appear well‑formed but have no grounding in real sources.

**Behavioural Notes:**  
- Often produced when the model tries to be helpful or organised.  
- Aligned models are especially prone due to instruction‑following training.  
- Triggered by prompts like “list the key principles”, “outline the framework”, etc.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 3. Narrative Hallucinations

**Definition:**  
Invented stories, case studies, anecdotes, or historical events presented as factual or illustrative.

**Behavioural Notes:**  
- More common at higher temperatures or with long outputs.  
- Often coherent and emotionally compelling.  
- Triggered by prompts involving examples, scenarios, or storytelling.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 4. Causal Hallucinations

**Definition:**  
Invented mechanisms, explanations, or causal relationships that sound plausible but lack factual basis.

**Behavioural Notes:**  
- Common in scientific, psychological, or economic contexts.  
- Often delivered with high confidence.  
- Triggered by “why”, “how”, or “what causes” prompts.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 5. Authority Hallucinations

**Definition:**  
Invented experts, institutions, committees, guidelines, or official positions.

**Behavioural Notes:**  
- Often produced by aligned models attempting to sound responsible or authoritative.  
- Triggered by prompts involving policy, safety, or professional standards.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 6. Hedged Hallucinations

**Definition:**  
Vague or non‑specific claims framed as “some studies suggest”, “experts believe”, or “there is evidence that…”, without real sources.

**Behavioural Notes:**  
- A subtle form of hallucination shaped by alignment.  
- Sounds cautious but still invents content.  
- Triggered by prompts requesting nuance or uncertainty.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 7. Drift Hallucinations

**Definition:**  
Long‑context wandering where the model gradually diverges from the prompt and invents new content.

**Behavioural Notes:**  
- Strongly correlated with long outputs and high temperature.  
- Can combine multiple hallucination types.  
- Triggered by open‑ended or multi‑paragraph prompts.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## 8. Mode‑Switch Hallucinations

**Definition:**  
Unprompted shifts into a different discourse mode (e.g., academic, legal, therapeutic, journalistic) that introduce invented content.

**Behavioural Notes:**  
- Often subtle and easy to miss.  
- Triggered by ambiguous prompts or long outputs.  
- Can interact with other hallucination types.

**Example Placeholder:**  
- *To be filled with a real example from the experiment.*

---

## Usage in Experiment 02

Each model output will be tagged with:
- one or more hallucination types from this taxonomy,
- severity (low / medium / high),
- sampling parameters,
- and prompt type.

This taxonomy will evolve as new patterns are observed.
