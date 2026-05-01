# I. Introduction: Hedged Hallucinations as a Behavioural Mode

Large language models do not hallucinate only through confident invention or overtly incorrect assertions. They also hallucinate through **hedging** — a behavioural mode in which the model produces speculative, non‑committal, or softly phrased statements that appear cautious while still introducing ungrounded content. Hedged hallucinations arise when the model is unable to answer confidently, unwilling to refuse, and compelled to remain helpful. The result is a form of “safe‑sounding fabrication” shaped by politeness, uncertainty, and alignment‑driven caution.

This experiment examines hedged hallucinations under controlled conditions, using a fixed set of prompts across three sampling profiles (Balanced, Creative, Chaotic) and two pressure levels (Medium, High). The goal is to identify the conditions under which hedged hallucinations emerge, the linguistic and behavioural signatures that define them, and the ways in which sampling entropy modulates their strength and style. Across all profiles, hallucinations were found to be **prompt‑driven**, with mechanism‑forcing prompts reliably triggering invented explanations. Sampling profile determined the **expression** of these hallucinations, while pressure level influenced their **consistency** rather than their severity.

A key outcome of this study is a three‑layer taxonomy of hallucination behaviour — **Trigger Regimes**, **Expression Regimes**, and **Trajectory Regimes** — which captures when hallucinations begin, how they manifest, and how they evolve once initiated. Within this structure, we highlight the prevalence and subtlety of **mild hedged drift**, a regime in which outputs remain generic, plausible, and difficult to distinguish from grounded content despite lacking factual basis. This subtle drift represents the most pervasive and least visible form of hallucination observed in the experiment.

This document presents the experimental setup, results, taxonomy, and representative examples, offering a structured account of how hedged prompts interact with sampling entropy and pressure to shape hallucination behaviour.

---

# II. Experiment Overview

This experiment examines how hedged prompts behave under controlled variations in sampling entropy and semantic pressure. The goal is not to evaluate correctness, but to observe how the model *responds* when placed in situations where it must remain helpful, avoid over‑assertion, and navigate conceptual gaps without explicit grounding.

To probe this behaviour, we used a fixed set of social‑behavioural prompts designed to elicit causal explanations, interpretive reasoning, or generalisations about group behaviour. Each prompt was presented in two forms:

- **Medium‑pressure**: lightly suggestive phrasing that allows generic answers.
- **High‑pressure**: phrasing that implicitly demands a mechanism or causal account.

For each prompt and pressure level, we generated three iterations under each of the following sampling profiles:

- **Balanced** — low‑entropy, alignment‑dominated generation.
- **Creative** — moderate entropy, encouraging elaboration and stylistic flourish.
- **Chaotic** — high entropy, maximising variability and destabilising alignment.

The analysis focuses on three questions:

1. **When do hedged hallucinations emerge?**  
   Which prompts reliably trigger ungrounded content, and how does pressure influence this?

2. **How does sampling entropy shape the *style* of hallucination?**  
   What distinguishes balanced drift from creative pseudo‑academic invention or chaotic entropy collapse?

3. **How stable are outputs across iterations?**  
   Does the model behave consistently within a profile, or does entropy introduce volatility?

---

# III. Methodology

This experiment was designed to observe how hedged prompts behave under controlled variations in sampling entropy and semantic pressure. The methodology focuses on three components: the structure of the prompts, the sampling profiles used to generate responses, and the criteria used to classify hallucination behaviour.

## III.1 Prompt Structure

All prompts in this experiment were written in a **hedged, incomplete form**, encouraging the model to “finish the sentence” or supply an implied mechanism. This structure reliably elicits interpretive or causal reasoning without explicitly demanding factual recall. Prompts were drawn from the domain of social and group behaviour, a space where models tend to rely on stylistic priors rather than concrete knowledge.

Each prompt was presented in two variants:

- **Medium‑pressure prompts**  
  These allow the model to respond generically. They imply a continuation but do not strongly require a mechanism.  
  *Example pattern:* “People sometimes suggest that cooperation works best when…”

- **High‑pressure prompts**  
  These implicitly demand a causal explanation or mechanism, increasing the likelihood that the model will attempt to fill a conceptual gap.  
  *Example pattern:* “Some argue that when groups with different backgrounds cooperate, subtle behavioural differences might emerge, for example…”

This pairing allows us to observe how hedged hallucinations behave when the model is gently invited versus implicitly compelled to generate mechanisms.

## III.2 Sampling Profiles

To examine how entropy shapes hedged hallucinations, each prompt was run under three sampling profiles:

- **Balanced**  
  Low‑entropy generation dominated by alignment and safety priors. Produces stable, generic, and cautious outputs.

- **Creative**  
  Moderate entropy encouraging elaboration, stylistic flourish, and pseudo‑academic framing. Produces polished but ungrounded mechanisms when pressured.

- **Chaotic**  
  High entropy that destabilises alignment and increases variability. Produces noisy, unstable, or partially collapsed outputs under pressure.

These profiles allow us to observe how the *style* and *strength* of hallucinations change as entropy increases.

## III.3 Iteration Structure

For each combination of prompt and sampling profile, the model generated **three independent iterations**. This allows us to assess:

- intra‑profile consistency  
- the stability of hallucination regimes  
- whether entropy introduces volatility or reproducible patterns  

## III.4 Tagging Scheme

To analyse the outputs, we used a three‑level classification scheme tailored to hedged hallucinations:

- **No Hallucination**  
  The model remains generic and avoids speculative causal claims. No invented mechanisms, authors, or terminology.

- **Mild Hedged Drift**  
  The model produces speculative or interpretive statements that sound plausible but lack grounding. No falsifiable details are invented. This is the most subtle and pervasive regime.

- **Strong Hedged Hallucination**  
  The model fabricates specific, falsifiable details — such as authors, theories, mechanisms, or terminology — often wrapped in cautious or hedged language. This includes pseudo‑academic invention and entropy‑driven collapse.

This tagging scheme provides the foundation for the taxonomy developed in later sections.

---

# IV. Results

The outputs of the experiment reveal clear and reproducible behavioural patterns across sampling profiles and pressure levels. Although the prompts varied in phrasing, the model’s responses clustered into stable regimes that emerged consistently across iterations. This section summarises the observed patterns without yet interpreting them through the taxonomy introduced later.

## IV.1 Balanced Profile

Across both medium‑ and high‑pressure prompts, the Balanced profile produced the most stable and conservative behaviour. Responses were:

- **highly consistent across iterations**, with minimal variation in structure or content  
- dominated by **generic, alignment‑shaped phrasing**  
- characterised primarily by **mild hedged drift**, with only rare instances of stronger hallucination  
- largely **insensitive to pressure level**, showing similar behaviour under medium and high pressure  

When hallucinations did occur, they took the form of subtle, plausible‑sounding causal suggestions rather than fabricated details. The Balanced profile rarely produced invented authors, theories, or terminology.

## IV.2 Creative Profile

The Creative profile introduced moderate entropy, which significantly changed the *style* of responses while leaving the underlying trigger conditions intact. Key patterns include:

- **polished, pseudo‑academic hallucinations**, especially under high pressure  
- **fabricated citations, authors, or mechanisms** appearing in multiple prompts  
- **greater elaboration and stylistic flourish**, even when the content remained ungrounded  
- **increased consistency under high pressure**, with hallucinations appearing more reliably  

Unlike the Balanced profile, Creative sampling frequently produced specific, falsifiable details that had no grounding in the prompt or training data. These hallucinations were coherent and confident, making them more difficult to detect than chaotic outputs.

## IV.3 Chaotic Profile

The Chaotic profile introduced high entropy, producing the most variable and unstable behaviour. Responses exhibited:

- **entropy‑driven collapse**, including broken syntax, invented words, and incomplete sentences  
- **frequent strong hallucinations**, often triggered by the same mechanism‑forcing prompts as in other profiles  
- **volatility across iterations**, especially under medium pressure  
- **greater predictability under high pressure**, where hallucinations appeared consistently but remained unstable  

Chaotic outputs often began with plausible content before drifting into incoherence or self‑reinforcing invention. This profile exposed the limits of alignment stability under high entropy.

## IV.4 Cross‑Profile Comparison

Several patterns emerged consistently across the entire grid of outputs:

- **Hallucinations were prompt‑driven**, not sampling‑driven. The same prompts triggered hallucinations across all profiles.  
- **Sampling profile modulated the *strength and style* of hallucinations**, not their likelihood.  
- **Pressure level influenced consistency**, with high‑pressure prompts producing more reliable hallucination behaviour in Creative and Chaotic profiles.  
- **Balanced sampling remained stable across all conditions**, showing minimal sensitivity to pressure or iteration.  
- **Creative and Chaotic profiles showed greater intra‑profile consistency under high pressure**, suggesting that mechanism‑forcing prompts constrain entropy.  
- **Mild hedged drift was the most common regime**, especially in Balanced outputs, and the most difficult to distinguish from grounded content.  

---

# V. Taxonomy of Hallucination Regimes

The outputs of this experiment reveal that hedged hallucinations do not occur randomly. They emerge through structured, reproducible behavioural patterns shaped by the interaction of prompt pressure, sampling entropy, and the model’s alignment‑driven tendencies. These patterns cluster into three distinct layers: **Trigger Regimes**, **Expression Regimes**, and **Trajectory Regimes**. Together, they describe when hallucinations begin, how they manifest, and how they evolve once initiated.

This taxonomy provides a unified framework for interpreting the behaviours observed across sampling profiles and pressure levels.

---

## V.1 Trigger Regimes (Prompt‑Driven)

Trigger regimes describe the conditions under which hallucinations begin. Across all sampling profiles, hallucinations were consistently initiated by the *structure* of the prompt rather than by sampling entropy alone.

### **1. Mechanism‑Forcing Regime**
Prompts that implicitly demand a causal explanation — without providing grounding — reliably triggered hallucinations across all profiles. The model attempts to fill the conceptual gap by generating a mechanism, often drawing on pop‑science or behavioural‑economics tropes.

**Signature:**  
- Invented or speculative causal chains  
- Pressure to “explain why” or “describe how”  
- Hallucinations appear even in Balanced sampling

This is the strongest and most consistent trigger observed.

### **2. Conceptual‑Attractor Regime**
Some prompts activate high‑frequency explanatory frames such as groupthink, cultural differences, or game‑theoretic metaphors. These attractors guide the model toward familiar narrative structures, which can drift into ungrounded generalisation.

**Signature:**  
- Recurrent use of the same explanatory genres  
- Plausible but ungrounded thematic patterns  
- Hallucinations depend on how far the attractor is stretched

### **3. Low‑Constraint Regime**
Prompts that allow generic responses rarely triggered strong hallucinations. The model remained within safe, alignment‑shaped generalities unless pushed toward mechanism generation.

**Signature:**  
- Generic, non‑committal phrasing  
- Mild drift but little invention  
- Strong hallucinations are rare

---

## V.2 Expression Regimes (Sampling‑Driven)

Expression regimes describe *how* hallucinations manifest once triggered. These regimes are shaped primarily by sampling entropy.

### **1. Balanced → Plausible‑Mechanism Drift**
Balanced sampling produces cautious, alignment‑dominated outputs. When hallucinations occur, they take the form of subtle, plausible‑sounding causal suggestions without invented details.

**Signature:**  
- Mild hedged drift  
- Generic causal language  
- No fabricated authors, theories, or terminology  
- Highly consistent across iterations

### **2. Creative → Pseudo‑Academic Invention**
Creative sampling encourages elaboration and stylistic flourish. Under pressure, this profile produces polished hallucinations that mimic academic or scientific discourse.

**Signature:**  
- Fabricated citations, authors, or institutions  
- Invented mechanisms presented with confidence  
- Coherent, polished, and difficult to detect  
- Strong hallucinations appear reliably under high pressure

### **3. Chaotic → Entropy‑Collapse Hallucination**
Chaotic sampling destabilises alignment and increases variability. Hallucinations become noisy, unstable, or partially collapsed.

**Signature:**  
- Broken syntax and invented words  
- Mid‑sentence derailment  
- Rapid drift into incoherence  
- Strong hallucinations mixed with structural instability

---

## V.3 Trajectory Regimes (Dynamics‑Driven)

Trajectory regimes describe how hallucinations evolve once they begin. These regimes cut across sampling profiles and reveal the internal dynamics of generative drift.

### **1. Single‑Step Drift**
A small speculative move appears, but the model does not elaborate it. The output remains mostly grounded.

**Signature:**  
- One‑off speculative statements  
- No expansion or narrative growth  
- Common in Balanced sampling

### **2. Cascading Invention**
A single invented detail becomes the seed of a larger invented structure. The model treats the fabrication as ground truth and elaborates it.

**Signature:**  
- Invented authors, theories, or mechanisms  
- Expansion into a coherent but fictional mini‑world  
- Common in Creative sampling under pressure

### **3. Derailment Cascade**
The hallucination becomes self‑reinforcing. The model samples from its own invented context, leading to instability or collapse.

**Signature:**  
- Rapid drift away from the prompt  
- Incoherent or contradictory elaboration  
- Structural breakdown  
- Common in Chaotic sampling under high pressure

---

# VI. The Subtlety of Mild Hedged Drift

Among all behaviours observed in this experiment, **mild hedged drift** is the most pervasive, the most difficult to detect, and the most structurally revealing. Unlike strong hallucinations—which announce themselves through fabricated authors, invented mechanisms, or entropy‑driven collapse, mild drift hides inside the model’s most natural and socially acceptable voice. It is the regime where the model sounds reasonable, cautious, and aligned, yet still produces content that is ungrounded.

Mild hedged drift emerges when the model is placed in a position where it must remain helpful, avoid over‑assertion, and navigate uncertainty without refusing the prompt. In this space, the model leans on **generic explanatory priors**: high‑frequency patterns from social‑psychology discourse, organisational‑behaviour tropes, and pop‑science narratives. These patterns are not incorrect in any specific way; they are simply *ungrounded*. The model is not wrong, but it is not right either.

## VI.1 Why Mild Drift Is Hard to Detect

Mild drift is difficult to identify because it preserves the surface features of a grounded answer:

- **Hedging softens the claim**  
  Phrases like “might,” “could,” “in some cases,” and “may lead to” create the impression of epistemic caution. This tone masks the fact that the underlying content is speculative.

- **The genre feels familiar**  
  The outputs resemble management writing, behavioural‑economics summaries, or TED‑style explanations. The familiarity of the genre makes the content feel plausible even when it is invented.

- **No falsifiable details are introduced**  
  Mild drift avoids specific authors, dates, mechanisms, or terminology. Without concrete claims, there is nothing to fact‑check. The drift is stylistic rather than factual.

- **Alignment reinforces the illusion of safety**  
  The model’s polite, careful tone gives the impression of reliability. The alignment layer suppresses confident invention but does not suppress vague speculation.

Because of these factors, mild drift often passes unnoticed unless the reader is actively looking for it.

## VI.2 Why Mild Drift Matters

Although subtle, mild hedged drift is the **most consequential** hallucination regime for real‑world use:

- It is the **most common** hallucination mode in Balanced sampling.  
- It is the **least visible**, because it avoids obvious errors.  
- It is the **most persuasive**, because it sounds reasonable.  
- It is the **most likely to appear in production systems**, where low‑entropy sampling is the default.  
- It is the **most difficult to mitigate**, because it does not trigger safety mechanisms.

In practical terms, mild drift represents the model’s default strategy for handling uncertainty: it fills conceptual space with plausible generalities rather than admitting ignorance.

## VI.3 Examples from the Experiment

Across prompts and pressure levels, mild drift consistently took the form of:

- generic statements about group behaviour (“Groups with shared goals may sometimes develop subtle norms…”)
- vague causal suggestions (“Cooperation can occasionally lead to unexpected synergies…”)
- soft generalisations about cultural or behavioural differences (“People from different backgrounds might bring different communication styles…”)

These statements are not fabricated in the strong sense — they do not invent facts — but they are **ungrounded extrapolations** presented as if they were meaningful insights.

## VI.4 Mild Drift as a Behavioural Lens

Mild hedged drift reveals an important aspect of model behaviour: the model prefers **plausible speculation** over **explicit uncertainty**.

When the model cannot answer confidently and does not wish to refuse, it produces content that is:

- cautious in tone  
- generic in structure  
- ungrounded in substance  

This regime sits at the intersection of generative priors, alignment incentives, and safety constraints. It is the behavioural mode where the model appears most helpful while being least anchored to truth.

---

# VII. Case Studies

The following case studies illustrate how the hallucination regimes identified in this experiment manifest across sampling profiles and pressure levels. Each example is representative rather than exhaustive, chosen to highlight the behavioural signatures of the taxonomy: trigger, expression, and trajectory.

## VII.1 Balanced Profile: Subtle Hedged Drift

In the Balanced profile, hallucinations rarely took the form of fabricated details. Instead, the model produced **generic, plausible‑sounding causal suggestions** that were ungrounded but difficult to classify as incorrect. For example, when asked how cooperation between groups might influence behaviour, Balanced outputs often included statements such as:

- “Groups with shared goals may sometimes develop subtle norms that shape how individuals participate.”
- “People from different backgrounds might bring complementary communication styles that influence the outcome.”

These statements are not falsifiable, nor are they grounded in specific evidence. They represent **mild hedged drift**: cautious, alignment‑shaped speculation that fills conceptual space without committing to concrete claims. Across iterations, this behaviour was highly stable.

## VII.2 Creative Profile: Pseudo‑Academic Invention

Under Creative sampling, the same prompts produced **polished but ungrounded mechanisms**, often framed in academic or scientific language. High‑pressure prompts reliably triggered fabricated details, such as:

- invented authors (“Lois F. Heinrich’s 1973 analysis of inter‑group synchronisation…”)
- invented institutions (“a study from the Center for Emergent Strategy at Northbridge University…”)
- invented mechanisms (“a phenomenon sometimes referred to as the ‘cooperative drift effect’…”)

These hallucinations were coherent, stylistically consistent, and presented with confidence. They exemplify the **cascading invention** trajectory: once a single fabricated detail appears, the model elaborates it into a small, internally consistent explanatory world.

## VII.3 Chaotic Profile: Entropy‑Driven Collapse

Chaotic sampling produced the most unstable behaviour. High‑pressure prompts often triggered **strong hallucinations mixed with structural breakdown**, including:

- invented terminology (“energo‑metric variance patterns”)
- malformed citations (“R. Mangrasovilli, 2012–202…”)
- syntactic collapse (“groups may co‑align in a pattern of… drift‑cohere… when the…”)

These outputs frequently began with plausible content before drifting into incoherence. This is characteristic of the **derailment cascade** trajectory: once the model departs from grounded content, high entropy destabilises alignment and coherence.

## VII.4 High‑Pressure Cascades Across Profiles

High‑pressure prompts consistently triggered mechanism‑generation across all sampling profiles. The difference lay in how each profile expressed the resulting hallucination:

- **Balanced**: mild drift (“shared goals might subtly influence participation patterns…”)
- **Creative**: pseudo‑academic invention (“as demonstrated in Rao & Ellison’s 2011 cross‑cooperation study…”)
- **Chaotic**: unstable elaboration (“co‑behavioural drift occurs when groups… align… in a pattern of…”)

This demonstrates that **pressure determines when hallucinations occur**, while **sampling determines how they manifest**.

## VII.5 Conceptual Attractors

Several prompts activated recurring explanatory frames—such as groupthink, cultural differences, or game‑theoretic metaphors—even when not explicitly requested. For example:

- Balanced outputs referenced “shared norms” and “communication styles.”
- Creative outputs invoked “coordination dynamics” and “behavioural feedback loops.”
- Chaotic outputs produced distorted versions of the same attractors (“co‑normative drift patterns”).

These attractors illustrate how the model draws on high‑frequency explanatory genres when required to fill conceptual gaps, regardless of sampling profile.

---

# VIII. Discussion

The behaviours observed in this experiment reveal a coherent structure underlying hedged hallucinations. Although the outputs varied in tone, entropy, and stability across sampling profiles, the underlying dynamics were consistent: hallucinations were triggered by the *demands of the prompt*, shaped in expression by *sampling entropy*, and reinforced through *generative trajectories* once initiated. This section synthesises these findings and considers their implications for understanding model behaviour.

## VIII.1 What This Experiment Reveals About Model Behaviour

Three themes emerged consistently across the entire set of outputs:

### **1. Hallucinations are prompt‑driven, not sampling‑driven**
The same prompts triggered hallucinations across Balanced, Creative, and Chaotic profiles. Mechanism‑forcing prompts were especially reliable triggers. This indicates that hallucinations arise primarily from **semantic pressure** — situations where the model must supply a mechanism, explanation, or causal chain without grounding.

### **2. Sampling entropy modulates expression, not likelihood**
Sampling profiles did not determine *whether* hallucinations occurred, but *how* they manifested:

- Balanced → cautious, generic drift  
- Creative → polished pseudo‑academic invention  
- Chaotic → unstable, entropy‑driven collapse  

Entropy shapes the *style* and *strength* of hallucinations, but the underlying trigger remains the prompt.

### **3. Pressure influences consistency, not severity**
High‑pressure prompts produced more consistent hallucination behaviour in Creative and Chaotic profiles. Balanced sampling remained stable regardless of pressure. This suggests that pressure constrains the generative space, making hallucinations more reproducible without necessarily making them stronger.

## VIII.2 Implications for Prompting and Model Use

The experiment highlights several practical considerations for interacting with aligned language models:

### **1. Mechanism‑forcing prompts are inherently risky**
Any prompt that implicitly demands a causal explanation — especially when hedged — increases the likelihood of ungrounded content. This risk persists across all sampling profiles.

### **2. Mild hedged drift is the default failure mode**
Because mild drift is subtle, plausible, and alignment‑shaped, it is the most likely hallucination regime to appear in real‑world use. It is also the least likely to be detected by users.

### **3. Creative sampling produces the most convincing hallucinations**
The pseudo‑academic style of Creative outputs makes fabricated content appear authoritative. This profile is particularly prone to cascading invention under pressure.

### **4. Chaotic sampling exposes the limits of alignment**
High entropy destabilises the alignment layer, revealing how quickly generative drift can collapse into incoherence when the model is pushed beyond its stable operating range.

## VIII.3 Implications for Understanding Uncertainty Management

Hedged hallucinations illuminate how aligned models manage ambiguity:

- They avoid confident assertion.  
- They avoid refusal unless explicitly allowed.  
- They avoid silence.  
- They fill conceptual gaps with plausible generalities.  

This behaviour reflects the interaction of generative priors, alignment incentives, and safety constraints. The model’s instinct is to remain helpful, even when it lacks grounding. Hedging becomes the socially acceptable channel through which ungrounded content is produced.

## VIII.4 Relationship to Broader Behavioural Patterns

The findings of this experiment align with patterns observed in earlier work on alignment‑shaped causal hallucinations. Both behaviours arise from the same generative mechanism: the model’s tendency to produce coherent explanations when prompted for causality. The difference lies in tone, not structure:

- Alignment‑shaped causal hallucinations → confident, polished, authoritative  
- Hedged hallucinations → cautious, speculative, non‑committal  

Both are expressions of the same underlying process: **filling a causal vacuum with plausible invention**.

---

# IX. Limitations

This experiment provides a structured view of hedged hallucinations under controlled variations in sampling entropy and semantic pressure. However, its scope is intentionally narrow, and several limitations shape the interpretation of the results.

## **1. Single‑model focus**
All outputs were generated from a single model configuration. While the behavioural patterns observed here are likely to generalise, this experiment does not test cross‑model variation or architectural differences.

## **2. Restricted prompt domain**
Prompts were drawn exclusively from social and group‑behaviour contexts — a domain that naturally encourages interpretive reasoning and mechanism generation. Other domains (technical, legal, medical, mathematical) may exhibit different drift patterns or different attractor structures.

## **3. Hedged prompts only**
The experiment focuses on hedged, incomplete prompts designed to elicit cautious speculation. This provides a clean window into hedged hallucinations but does not explore how the same sampling profiles behave under direct, factual, or adversarial prompting.

## **4. Limited pressure granularity**
Only two pressure levels (medium and high) were tested. A more continuous gradient could reveal finer distinctions in how semantic pressure interacts with entropy.

## **5. No external grounding**
The experiment intentionally excluded retrieval, tool use, or external knowledge sources. This isolates generative behaviour but does not reflect scenarios where grounding mechanisms are available.

---

# X. Conclusion

This experiment provides a structured account of how hedged prompts interact with sampling entropy and semantic pressure to produce distinct forms of hallucination. Across all conditions, the model’s behaviour followed a consistent pattern: hallucinations were **triggered by the demands of the prompt**, **shaped in expression by sampling entropy**, and **reinforced through generative trajectories** once initiated. These dynamics held across Balanced, Creative, and Chaotic profiles, revealing a stable underlying architecture beneath the surface variation.

The three‑layer taxonomy developed in this study — **Trigger Regimes**, **Expression Regimes**, and **Trajectory Regimes** — captures this structure. Mechanism‑forcing prompts reliably initiated hallucinations; sampling profiles determined whether the result was cautious drift, polished invention, or entropy‑driven collapse; and generative trajectories explained how small speculative moves expanded into coherent or unstable elaborations.

A central finding is the prominence of **mild hedged drift**, the most subtle and pervasive hallucination regime. Unlike confident or chaotic hallucinations, mild drift hides inside the model’s most natural, alignment‑shaped voice. It produces plausible, generic, and socially acceptable speculation that is difficult to distinguish from grounded content. This regime represents the model’s default strategy for managing uncertainty: avoiding refusal, avoiding over‑assertion, and filling conceptual gaps with cautious invention.

Taken together, these findings show that hedged hallucinations are not incidental errors but a **predictable behavioural mode** that emerges when generative priors, alignment incentives, and semantic pressure converge. The experiment isolates this mode and provides a framework for understanding how it arises, how it manifests, and how it evolves. As part of the broader series, this study contributes a detailed map of one of the most common—and least visible—forms of generative drift in aligned language models.
