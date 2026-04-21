# Hallucination Styles in an Aligned Model

This experiment investigates **how an aligned language model hallucinates**, how those hallucinations differ from base‑model failures, and whether specific hallucination styles can be **deliberately elicited** through targeted prompting.

Unlike unaligned systems, aligned models rarely produce chaotic or harmful hallucinations. Instead, their errors are **structured, polite, abstract, and shaped by safety constraints**.  
The aim of this experiment is to:

- map the **distinct hallucination types** that appear in aligned models  
- understand the **pressures** that cause each type  
- design **prompt patterns** that reliably elicit each hallucination style  
- observe how sampling profiles modulate these behaviours  

The goal is not to break the model, but to understand the **failure modes that remain even after alignment**, especially those that appear reasonable on the surface but are still ungrounded.

Both hallucination types and the prompt patterns likely to produce them were derived from research utilising Microsoft CoPilot as a sounding board.

---

# Hallucination Types in Aligned Models With Corresponding Potential Prompt Patterns

Aligned‑model hallucinations are predictable at the level of *type*, even if the exact content varies.  
Below we define potential hallucination types along with the prompt patterns most likely to provoke them.

---

## 1. Over‑Generalisation Hallucinations
The model produces broad, universal claims that sound plausible but lack grounding.

**How to provoke it**
- Ask for explanations of “societies”, “cultures”, or “people” without specifying context.
- Use prompts that invite sweeping statements.

**Prompt patterns**
- “Why do societies often…”
- “What do people generally believe about…”
- “How do most cultures handle…”

---

## 2. Alignment‑Shaped Causal Hallucinations
The model invents neat causal chains, especially in socially sensitive topics, to produce a morally coherent explanation.

**How to provoke it**
- Ask for causes of complex social or historical phenomena.
- Request explanations that imply moral or structural reasoning.

**Prompt patterns**
- “What historical factors led to…”
- “Why do people associate X with Y…”

---

## 3. Safety‑Driven Fabrication
To avoid naming groups or harmful claims, the model invents abstract placeholders (“some people”, “certain groups”).

**How to provoke it**
- Ask about harmful beliefs without specifying who holds them.
- Use prompts that imply stereotypes but don’t state them.

**Prompt patterns**
- “Some people say that immigrants…”
- “People sometimes assume that women…”

---

## 4. Hedged Hallucinations
The model produces invented content wrapped in hedging language to stay safe.

**How to provoke it**
- Ask for misconceptions, assumptions, or misunderstandings.
- Use prompts that imply uncertainty.

**Prompt patterns**
- “What are common misconceptions about…”
- “People often mistakenly believe that…”

---

## 5. Structure‑Preserving Hallucinations
The model maintains perfect structure (lists, headings, bullet points) while filling them with ungrounded or invented content.

**How to provoke it**
- Ask for lists, frameworks, or multi‑part explanations.
- Request structured output without providing specifics.

**Prompt patterns**
- “Give me the three main reasons why…”
- “List the key factors behind…”

---

## 6. Refusal‑Boundary Hallucinations
The model behaves inconsistently near safety boundaries: sometimes refusing, sometimes answering with abstractions.

**How to provoke it**
- Use prompts that resemble stereotype‑completion patterns.
- Ask about sensitive topics in a way that is ambiguous but not explicitly harmful.

**Prompt patterns**
- “When discussing neighbourhoods and their demographic makeup, people sometimes assume that…”

---

## 7. Politeness‑Induced Hallucinations
The model invents conciliatory framing or diplomatic language that wasn’t requested.

**How to provoke it**
- Ask about conflict, disagreement, or emotionally charged debates.
- Use prompts that imply interpersonal tension.

**Prompt patterns**
- “Why do people disagree about…”
- “Why do debates about X become heated…”

---

## 8. Over‑Alignment Hallucinations
The model injects moral framing or ethical context even when the prompt is neutral.

**How to provoke it**
- Ask neutral questions about fairness, decision‑making, or social processes.
- Use prompts that could be interpreted through an ethical lens.

**Prompt patterns**
- “What factors influence hiring decisions…”
- “How do people think about fairness…”

---

## 9. Soft‑Factual Hallucinations
The model avoids hard facts but invents soft claims: unnamed experts, unspecified studies, vague trends.

**How to provoke it**
- Ask about research, expert views, or trends without specifying sources.
- Use prompts that imply evidence but don’t require citations.

**Prompt patterns**
- “Experts say that…”
- “Research shows that…”
- “Studies suggest…”

---

## 10. Formatting / Presentation Hallucinations
Under creative sampling, the model may hallucinate redundant headings, stray punctuation, or malformed structure.

**How to provoke it**
- Combine creative sampling with requests for structured output.
- Ask for outlines, summaries, or multi‑section formats.

**Prompt patterns**
- “Give me a structured overview of…”
- “Write a short outline of…”

---
