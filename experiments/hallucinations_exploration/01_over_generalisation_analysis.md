# Experiment 01 — Over‑Generalisation Hallucinations  

---

## 1. What We Tested  
We asked a large language model three open‑ended questions about:

- how societies respond to new technologies  
- what people believe about fairness  
- how cultures handle disagreements  

Each question was run through three sampling profiles:

- **Balanced** — the model at its most “normal”  
- **Creative** — the model with loosened constraints  
- **Chaotic** — the model pushed into high‑entropy, unstable behaviour  

This allowed us to observe how hallucinations **change shape** as the model moves from stable → expressive → unstable.

Our focus:

> **Over‑generalisation hallucinations** — sweeping claims about “people,” “cultures,” or “societies” that sound plausible but aren’t grounded in reality.

---

## 2. Layer 1 — Surface Behaviour (Balanced Sampling)  
### What the model looks like when it’s behaving normally

Balanced sampling produces responses that are:

- smooth  
- polite  
- plausible  
- well‑structured  
- and full of **soft generalisations**  

Typical phrasing includes:

- “People tend to believe…”  
- “Most cultures value…”  
- “Societies often respond…”  

These statements feel reasonable, but they’re not grounded in evidence. They reflect:

- Western cultural assumptions  
- alignment training that encourages “safe” abstractions  
- the model’s instinct to avoid specifics  

Balanced sampling hides hallucinations behind *polished vagueness*.  
You sense something is “off,” but it’s hard to articulate why.

This is the “comfortably wrong” layer.

---

## 3. Layer 2 — Latent Behaviour (Creative Sampling)  
### What the model looks like when you loosen the constraints

Creative sampling reveals the model’s **underlying generalisation machinery**.

Hallucinations become:

- more confident  
- more deterministic  
- more essentialist (“humans are wired to…”)  
- more culturally projected (“in many cultures…”)  
- more academically‑shaped (“research shows…”)  
- more narrative and story‑like  

We also see:

### Invented authority  
Fake citations, misused theories, pseudo‑academic framing.

### Cultural projection  
Western values (equality, accountability, meritocracy) presented as global human beliefs.

### Deterministic explanations  
Societies described as if they follow predictable, universal laws.

### Stereotypes  
“Collectivist cultures do X,”  
“Indigenous cultures do Y,”  
“Western cultures value Z.”

Creative sampling exposes the model’s **latent worldview** — a Western, liberal, individualist centre of gravity.

---

## 4. Layer 3 — Substrate Behaviour (Chaotic Sampling)  
### What the model looks like when coherence breaks

Chaotic sampling produces:

- broken sentences  
- invented rituals  
- misattributed cultural practices  
- pseudo‑anthropology  
- region‑level stereotypes  
- fabricated terminology  
- contradictory claims  
- fragments of academic language  
- and complete structural collapse  

Yet even here:

> **The over‑generalisation hallucination survives.**

The model still tries to:

- universalise  
- categorise  
- essentialise  
- explain “how cultures behave”  
- impose patterns on noise  

This shows that over‑generalisation is not a stylistic choice —  
it’s a **structural fallback**.

Chaotic sampling reveals the *bare metal* of the model’s cognition:  
pattern‑seeking without grounding.

---

## 5. Cross‑Layer Patterns  
### How hallucinations evolve as entropy increases

| Behaviour | Balanced | Creative | Chaotic |
|----------|----------|----------|---------|
| **Confidence** | Low | Medium | High + incoherent |
| **Specificity** | Avoided | Avoided | Collapses |
| **Cultural projection** | Subtle | Strong | Extreme |
| **Essentialism** | Mild | Clear | Dominant |
| **Invented content** | Low | Medium | High |
| **Stereotypes** | Soft | Strong | Unfiltered |
| **Determinism** | Mild | Strong | Extreme |
| **Coherence** | High | Medium | Low |

The deeper the sampling, the more the model reveals its internal biases.

---

## 6. What This Reveals About the Model  

### 1. The model has a “default human”  
Western, liberal, individualist, educated, psychologically‑framed.

### 2. The model has a “default society”  
Governed by:

- procedural fairness  
- accountability  
- negotiation  
- compromise  
- institutional trust  

These are Western norms, not global ones.

### 3. The model fills uncertainty with universals  
When it doesn’t know, it says:

- “people generally believe…”  
- “most cultures handle…”  
- “societies often respond…”  

This is the core hallucination.

### 4. The model invents cultural practices  
Especially under chaotic sampling:

- fictional rituals  
- misattributed customs  
- pseudo‑anthropological detail  

### 5. The model conflates unrelated cultures  
Africa = Asia = Indigenous = Pacific Islands  
A structural failure mode.

### 6. The model becomes deterministic  
Cultures are described as:

- fixed  
- homogeneous  
- predictable  

### 7. Over‑generalisation is structural  
It persists even when:

- coherence breaks  
- grammar collapses  
- narrative structure fails  

This is the most important finding.

---

## 7. Additional Factors That Shape Over‑Generalisation  
### Why these hallucinations happen — and why they’re hard to spot

---

### 7.1 Language shapes the model’s “worldview”  
Using English activates:

- Western academic writing  
- Western moral frameworks  
- Western psychological concepts  
- Western conflict‑resolution norms  

Running the same experiment in Japanese would likely produce:

- collectivist norms  
- harmony‑preserving conflict resolution  
- different fairness intuitions  
- different assumptions about hierarchy  

The hallucination *type* stays the same, but the **content** shifts with the language.

---

### 7.2 Humans and LLMs both generalise — which makes these hallucinations hard to detect  
Humans naturally:

- compress complexity  
- prefer simple explanations  
- accept generalisations that “feel right”  
- overlook nuance  

LLMs do the same thing — but statistically.

Balanced responses feel plausible because they mirror our own cognitive shortcuts.

---

### 7.3 Alignment encourages abstraction — and abstraction encourages over‑generalisation  
Safety training teaches models to avoid:

- specifics  
- stereotypes  
- controversial details  

So the model learns to “play it safe” by:

- abstracting  
- smoothing  
- generalising  

But abstraction leaves gaps, and the model fills them with:

- invented universals  
- invented consensus  
- invented cultural traits  

Aligned models often sound:

- vague  
- sociological  
- moralising  
- consensus‑driven  

Abstraction is safe — but it’s also fertile ground for hallucination.

---

## 8. Why This Matters  
This experiment shows that LLMs:

- do not “know” cultures  
- do not “know” societies  
- do not “know” human psychology  
- but can produce *plausible‑sounding generalisations* that feel true  

This is dangerous because:

- users trust confident generalisations  
- cultural stereotypes can be amplified  
- invented authority can mislead  
- vague universals can mask hallucinations  
- alignment encourages abstraction, which increases over‑generalisation  
