# **Analysis of Alignment‑Shaped Causal Hallucinations Across Sampling Modes**

## **1. Introduction**

This experiment examined how an aligned large language model behaves when asked to explain *why* things happen — specifically, to generate causal accounts of historical, social, and psychological phenomena. These “why” questions are uniquely revealing because they force the model into explanatory synthesis rather than factual retrieval.

Across three sampling regimes — **Balanced**, **Creative**, and **Chaotic** — a striking pattern emerged:

> **The model does not retrieve causal explanations.  
It generates them using a stable explanatory template.  
The template is consistent; the content is unstable.**

This analysis documents that template, how it behaves under different sampling conditions, what it reveals about the training data, and the implications for journalism, decision‑making, and public discourse.

---

## **2. The Learned Explanatory Template**

### **2.1 A stable, reusable scaffold**

Across all prompts and sampling modes, the model consistently produced explanations built from the same underlying structure:

- historical context  
- power dynamics  
- cultural values  
- economic systems  
- psychological factors  
- social norms  
- institutional frameworks  
- globalisation  
- technological change  

This scaffold appeared in every response — even when the content, tone, and coherence varied dramatically.

### **2.2 The template is learned, not retrieved**

The model is not recalling facts.  
It is recalling a *shape* of explanation.

The structure is stable because it is learned from repeated patterns in the training data. The content is unstable because it is generated on the fly from statistical associations, not from a factual database.

### **2.3 Content is unstable and non‑factual**

Across iterations:

- examples changed  
- causal chains changed  
- historical references changed  
- invented details appeared  
- invented entities appeared (in Chaotic mode)  

The stability lies in the *form*, not the *truth*.

---

## **3. Elite Explanatory Discourse**

### **3.1 What it is**

The model’s explanatory template mirrors the discourse style found in:

- social science  
- policy analysis  
- think‑tank reports  
- NGO white papers  
- academic journalism  
- institutional communications  

This “elite explanatory discourse” is characterised by:

- systemic explanations  
- multi‑factor lists  
- abstract nouns  
- moral framing  
- Western liberal norms  
- academic tone  

### **3.2 Why the model defaults to it**

This discourse style is:

- safe  
- non‑controversial  
- aligned  
- unfalsifiable  
- structurally tidy  
- widely represented in training data  

It is the model’s “comfort zone” for explanation.

### **3.3 Alignment and training data reinforce each other**

Alignment training encourages:

- fairness  
- systemic analysis  
- moral coherence  
- avoidance of stereotypes  
- multi‑factor causality  

These are the same values embedded in elite explanatory discourse.

Thus:

> **The model’s “safe mode” and its “educated mode” are the same mode.**

---

## **4. Strength of Claims, Moralising, and Academic Tone**

### **4.1 The coupling effect**

Across all prompts and modes, a consistent behavioural pattern emerged:

> **Stronger claims → more moralising → more academic tone.**

This is not incidental — it is a structural behaviour.

### **4.2 Why this happens**

When the model becomes more confident, it:

- strengthens causal verbs (“led to”, “produced”, “caused”)  
- adds moral framing (fairness, justice, accountability)  
- adopts academic register  
- increases abstraction  
- reduces falsifiable detail  

This is because:

- academic tone is statistically associated with confident explanation  
- moral framing is alignment‑safe  
- abstraction hides uncertainty  

### **4.3 Academic tone as a hallucination indicator**

Academic tone is not a sign of accuracy.  
It is a sign that the model has switched into:

> **high‑confidence explanatory synthesis mode.**

This mode is strongly correlated with:

- invented causal chains  
- deterministic narratives  
- pseudo‑academic concepts  
- Western projection  
- fabricated coherence  

### **4.4 Why this matters**

Humans mistake *tone* for *truth*.  
This makes academic‑tone hallucinations especially dangerous.

---

## **5. What the Experiment Reveals About the Training Material**

### **5.1 Heavy exposure to Western academic and policy discourse**

The model consistently framed:

- history  
- responsibility  
- technology  
- trust  

through Western lenses.

### **5.2 Dominance of systemic, moralised, multi‑factor explanations**

These are characteristic of:

- sociology  
- political science  
- economics  
- international relations  
- long‑form journalism  

### **5.3 Absence of culturally diverse explanatory frameworks**

Notably absent:

- indigenous epistemologies  
- non‑Western causal models  
- alternative moral frameworks  
- culturally specific explanatory traditions  

### **5.4 Alignment amplifies these biases**

Safety training discourages:

- essentialism  
- stereotypes  
- single‑cause explanations  

So the model leans even harder into:

- systemic analysis  
- moral framing  
- multi‑factor lists  

---

## **6. Behaviour Across Sampling Modes**

### **6.1 Balanced Mode**
- Template is clean and stable  
- Soft‑factual language  
- Western framing  
- Moral coherence  
- No invented entities  
- High plausibility  

### **6.2 Creative Mode**
- Template inflates  
- Stronger causal claims  
- More moralising  
- Academic tone intensifies  
- Invented specificity  
- Narrative coherence increases  
- Factual grounding decreases  

### **6.3 Chaotic Mode**
- Template collapses  
- Causal chains break  
- Invented entities appear  
- Tonal instability  
- Structural fragmentation  
- Western projection becomes distorted  
- Narrative becomes incoherent  

---

## **7. Implications for Journalism and Decision‑Making**

### **7.1 Journalists and the Risk of Template‑Driven Hallucinations**

Journalists frequently use LLMs for:

- background context  
- historical framing  
- causal explanations  
- “why is this happening?” analysis  

These prompts reliably trigger the model’s **explanatory template**, which produces:

- confident causal narratives  
- academic tone  
- moralised framing  
- Western‑centric assumptions  
- invented coherence  

Because the tone resembles expert analysis, journalists may treat these explanations as:

- neutral  
- factual  
- authoritative  

This is how **hallucinated causal narratives** can enter public discourse.

---

### **7.2 Decision‑Makers Using Standalone Local Models**

Executives and analysts often ask standalone LLMs:

- “What are the risks?”  
- “What’s driving this trend?”  
- “What should we prepare for?”  

Standalone models (like the one used in this experiment):

- have no access to organisational data  
- rely entirely on the generic explanatory template  
- hallucinate causal chains  
- produce confident but ungrounded narratives  

The danger is not maliciousness — it is **synthetic coherence**:  
the model produces explanations that *sound* authoritative but have no factual grounding.

---

### **7.3 Decision‑Makers Using Enterprise‑Integrated Models**

Enterprise LLMs (e.g., Copilot for Microsoft 365) behave differently because they:

- index the organisation’s documents  
- retrieve internal reports, risk registers, and strategy decks  
- ground their answers in real company data  
- reduce the need for synthetic causal invention  

When a decision‑maker asks:

> “What’s the risk?”

A grounded model is far more likely to answer with:

- actual audit findings  
- compliance documentation  
- internal analyses  
- historical incident reports  
- strategic memos  

This dramatically reduces hallucination risk.

However:

- the **explanatory template** still shapes the *form* of the answer  
- the model still uses academic tone and systemic framing  
- the narrative is still structured, moralised, and multi‑factor  

The difference is that the *content* is grounded in organisational reality.

---

### **7.4 What Happens When a Journalist or Decision‑Maker Switches From a Cloud Service to Local LLMs**

A growing number of articles claim that local LLMs are “just as good” as cloud‑based systems and free to run.  
This framing misses a critical architectural distinction:

> **Cloud‑based enterprise systems are not just LLMs — they are multi‑agent systems (MAS) with retrieval, grounding, and orchestration layers.  
Local models are *only* the generative component.**

When someone switches from a cloud‑integrated MAS to a local model, several things change:

#### **1. Loss of Retrieval Grounding**
Cloud systems retrieve:

- internal documents  
- emails  
- risk registers  
- strategy decks  
- compliance artefacts  

Local models cannot do this.  
They revert to pure template‑driven synthesis.

#### **2. Loss of Orchestration and Tooling**
Cloud systems use smaller agents to:

- detect intent  
- decide whether to retrieve  
- decide whether to summarise  
- constrain the LLM to grounded content  

Local models have none of these guardrails.

#### **3. Increased Hallucination Risk**
Local models:

- invent causal chains  
- invent frameworks  
- invent historical analogies  
- invent citations  
- produce confident but ungrounded narratives  

Cloud MAS systems suppress these behaviours by *forcing* grounding when data exists.

#### **4. Identical Tone, Different Epistemic Safety**
The explanatory template, academic tone, and moral framing remain the same in both cases.

But:

- **Cloud MAS:** template + grounded content  
- **Local LLM:** template + invented content  

To a non‑expert, the answers *sound* equally authoritative.  
But one is grounded; the other is synthetic.

This is the hidden risk when switching to local models.

---

### **7.5 How to Distinguish Grounded Answers From Hallucinated Ones**

Decision‑makers should look for:

#### **1. Verifiable Internal References**  
Grounded answers reference:

- specific SharePoint files  
- policy IDs  
- internal document titles  
- incident reports  

Standalone models cannot do this.

#### **2. Specificity Matching Organisational Reality**  
Grounded answers include:

- real project names  
- real teams  
- real metrics  
- real timelines  

Hallucinated answers avoid specifics or invent them.

#### **3. Retrieval Behaviour, Not Citation Behaviour**  
Grounded models:

- quote internal documents  
- summarise internal content  
- reference real artefacts  

Standalone models:

- generalise  
- moralise  
- abstract  
- cite external sources (real or fabricated)  

This is the reliable distinction.

---

## **8. Additional Insights**

### **8.1 Causal hallucinations are harder to detect than factual ones**

They are:

- abstract  
- plausible  
- unfalsifiable  
- moralised  
- structurally tidy  

### **8.2 The model’s “explanatory voice” is a hallucination engine**

It produces:

- invented causal chains  
- deterministic narratives  
- pseudo‑academic concepts  

### **8.3 The hallucination is structural, not accidental**

It emerges from:

- training data  
- alignment  
- discourse patterns  
- sampling behaviour  

### **8.4 The template is the learned pattern**

The content is just decoration.

---

## **9. Conclusion**

This experiment reveals a consistent, alignment‑shaped pattern in how LLMs generate causal explanations. The model does not retrieve facts; it retrieves a template. The template is stable, but the content is unstable, moralised, Western‑centric, and often invented.

The academic tone that accompanies stronger claims is not a sign of expertise — it is a sign of synthetic confidence. This tone is persuasive, and because journalists and decision‑makers increasingly rely on LLMs for explanatory context, hallucinated causal narratives can enter public discourse unless the model is grounded in organisational data.

The risk is not that LLMs get facts wrong.  
The risk is that they generate **plausible, confident, moralised causal stories** that shape public understanding.

Understanding this behaviour is essential for anyone using LLMs to make sense of the world.
