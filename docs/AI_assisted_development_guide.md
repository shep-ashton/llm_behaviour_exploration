# Getting the Best from a Coding Assistant

## 1. Introduction
Modern coding assistants can dramatically accelerate development, reduce cognitive load, and help teams explore solutions more effectively. They are not oracles, and they are not substitutes for engineering judgment — but when used well, they become powerful collaborators.

This guide explains how to work with a coding assistant inside an IDE such as VS Code. You’ll learn how to communicate clearly, steer its output, use it for debugging and learning, and avoid common pitfalls.

---

## 2. What the Model Is Trained On (and What It Isn’t)

### What it *does* know
- Publicly available code
- Documentation and programming patterns
- Natural language
- Common idioms across languages and frameworks

### What it *doesn’t* know
- Your private codebase
- Your internal architecture
- Your team’s conventions
- Real‑time internet content
- Your intent unless you state it

### Why it can be wrong
- Missing context
- Outdated knowledge
- Misinterpreted intent
- Hallucinated APIs
- Over‑generalisation

---

## 3. Workflow: Planning → Refinement → Execution
This section describes the *overall process* of working with an AI assistant.  
For prompting techniques that support this workflow, see Section 5.

### Planning
- Describe the goal
- Define constraints
- Identify unknowns
- Ask for options or architectures
- Request a step‑by‑step plan

### Refinement
- Highlight relevant code
- Correct misunderstandings
- Narrow the scope
- Ask for alternatives
- Request diffs or partial changes

### Execution
- Apply the changes
- Ask for tests
- Ask for validation
- Integrate into the codebase
- Review and iterate

---

## 4. Providing Context Inside an IDE

Modern coding assistants can optionally **index your workspace**, giving them a broader view of your project. With indexing enabled, they can:

- semantically search the workspace  
- locate relevant files even if they aren’t open  
- follow relationships between related modules  
- understand patterns across a single project  

This is a major improvement over older versions that relied only on open tabs and visible imports.

### What indexing does *not* provide
- Full codebase loaded into the model at once  
- A persistent architectural map  
- Perfect cross‑repository reasoning  
- Deep understanding of business logic  
- Awareness of hidden constraints  

Indexing improves **discovery**, not **understanding**.

### What the assistant can reliably see
- Current file
- Selected text
- Cursor location
- Other open tabs
- File names and paths
- Imports and dependencies
- IDE‑surfaced errors
- Workspace‑indexed files (via semantic search)

### How to provide context effectively
Even with indexing, you still get the best results when you:

- highlight the relevant code  
- explain the role of the file or function  
- state constraints  
- define scope  
- describe the goal  

Indexing helps the assistant *find* things.  
Your prompts help it *understand* them.

---

## 5. Core Prompting Principles
Prompting is a skill that supports every stage of the workflow.

- State the goal  
- Provide constraints  
- Be specific  
- Iterate  
- Use prompt templates  

Good prompting is clarity, not verbosity.

---

## 6. Tone and Interaction Style

Tone doesn’t just affect the *polish* of the assistant’s responses — it affects the *reasoning patterns* the model uses.

LLMs infer emotional and conversational context from your phrasing. This can change how they behave in subtle but important ways.

### Deference
If you speak with strong certainty, the assistant may:
- accept your assumptions without question  
- avoid contradicting you  
- follow your framing even if it’s incorrect  
- skip important validation steps  

Use confident tone when you want decisive output,  
but neutral tone when you want careful reasoning.

### Stubbornness / Fixation
If you argue with the assistant or challenge it aggressively, it may:
- defend its earlier answer  
- become rigid or repetitive  
- stop exploring alternatives  
- stop admitting uncertainty  

To avoid this, reframe rather than confront:
> “Let’s consider a different angle…”  
> “Try approaching this from first principles…”

### Politeness and clarity improve output
Polite, calm, structured prompts tend to produce:
- clearer reasoning  
- more thoughtful explanations  
- more stable behaviour  
- better adherence to constraints  

Tone is not about being nice — it’s about steering the model’s cognitive mode.

---

## 7. Productive Mindset and Working Style
- You are the architect  
- Use dialogue, not one‑shot commands  
- Explore options  
- Keep your judgment engaged  

The assistant accelerates your thinking — it doesn’t replace it.

---

## 8. How the Assistant Models You
The assistant adapts to your behaviour *within the conversation*.

It models:
- Tone  
- Expertise level  
- Coding style  
- Repeated constraints  
- Patterns in your code  

It does *not*:
- Build a persistent profile  
- Remember across sessions  
- Think between messages  

---

## 9. Prompting Style and Team Consistency
Teams benefit from:
- Shared prompting patterns  
- Consistent terminology  
- Agreed‑upon constraints  
- Common architectural language  

This reduces variability in generated code.

---

## 10. When You Don’t Like the Output
- Diagnose the issue  
- Clarify constraints  
- Correct misunderstandings  
- Request alternatives  
- Ask for self‑critique  

---

## 11. Steering Code in the Direction You Want
This section describes *techniques*, not workflow steps.

- Work from existing code  
- Match patterns  
- Prefer refactor over rewrite  
- Ask for diffs  
- Discuss trade‑offs  

Steering is a skill you apply *within* the workflow.

---

## 12. Detecting Uncertainty, Bluffing, or Hallucination

### What is a hallucination?
Plausible‑looking but incorrect output, such as:
- Non‑existent APIs  
- Wrong signatures  
- Misapplied patterns  

### Signs of bluffing
- Overconfidence without reasoning  
- Vague explanations  
- Contradictions  
- Ignoring constraints  

### Signs of uncertainty
- “might”, “could”, “possibly”  
- Contradictory suggestions  
- Over‑explaining simple things  
- Generic code  

### How to force clarity
- Ask for assumptions  
- Ask where it’s least confident  
- Ask for step‑by‑step reasoning  
- Ask for API references  
- Ask for alternative interpretations  

---

## 13. How Comments Influence the Assistant
Comments are treated as authoritative intent.

### Incorrect comments can:
- Mislead the assistant  
- Cause hallucinated behaviour  
- Distort debugging  
- Override actual code behaviour  

### How to avoid this
- Fix outdated comments  
- Ask the assistant to ignore comments  
- Ask it to compare comments to code  

---

## 14. Using Function Outlines and Comments to Guide the Assistant
Well‑written outlines and docstrings are powerful context.

They provide:
- Purpose  
- Inputs  
- Outputs  
- Constraints  
- Edge cases  
- Expected behaviour  

### Example
```python
def calculate_invoice_total(items, discount_code=None):
    """
    Calculate the final invoice total.

    items: list of dicts with 'price' and 'quantity'
    discount_code: optional string, may apply percentage discount

    Requirements:
    - Validate item structure
    - Apply discount if valid
    - Round to 2 decimal places
    - Raise ValueError for invalid inputs
    """
    # TODO: implement
```

---

## 15. How LLMs Understand Architecture
They can infer:
- MVC  
- Layered patterns  
- Services  
- Framework idioms  

They cannot:
- Build a persistent model of your system  
- Understand business logic  
- Infer hidden constraints  
- Remember across sessions  

---

## 16. Working with Outdated Knowledge

### Assistants may not know:
- Latest library versions  
- Newly released frameworks  
- Breaking changes  
- Recently deprecated APIs  

### How to check
- Ask for documentation it’s relying on  
- Ask what version it assumes  
- Ask if the API is current  
- Ask for alternatives avoiding deprecated features  

### Update frequency
- Major model updates: every few months  
- Minor improvements: more frequent  
- Documentation packs: varies  
- Awareness of new releases: often delayed  

---

## 17. Working with Your Real Codebase
This section brings together earlier principles and shows how to apply them inside a real, multi‑file project.

- Provide relevant snippets  
- Explain architecture  
- Share conventions  
- Integrate incrementally  

This is where theory meets practice.

---

## 18. Testing, Debugging, and Refactoring

### Test generation
Ask for:
- Unit tests  
- Integration tests  
- Edge cases  

### Debugging
Provide:
- Error messages  
- Logs  
- Failing tests  

### Using the same model for code and tests
It’s fine, but:
- It may replicate its own mistakes  
- It may write tests that confirm its assumptions  

Ask it to:
- Challenge the code  
- Critique its own tests  

---

## 19. Resetting When You’re Stuck or Frustrated

### Reset when:
- Misunderstandings repeat  
- Incorrect assumptions persist  
- Conversation drifts  
- Corrections don’t stick  
- You feel frustrated  

### Token‑limit resets
Symptoms:
- Forgotten constraints  
- Generic answers  
- Contradictions  
- Repeated questions  

### How to reset
```
Let’s start fresh.
Here’s the problem…
Here are the constraints…
Here’s what I need now…
```

### Emotional hygiene
- Take a break  
- Make a drink  
- Step away briefly  

---

## 20. Managing Token Usage

### Token‑metered models (OpenAI, Azure OpenAI)
Optimise for fewer *tokens*:
- Keep prompts tight  
- Use diffs  
- Avoid huge pasted files  
- Reset early  
- Avoid unnecessary explanations  
- Break tasks into smaller prompts  

### Prompt‑metered models (Anthropic subscription)
Optimise for fewer *prompts*:
- Do more work per prompt  
- Use cheaper models for planning  
- Use expensive models only for final execution  
- Pasting large files is fine  
- Batch changes into fewer requests  

### Takeaway
The workflow stays the same, but the *economics* change.  
Choose your prompting strategy based on how you’re billed.

---

## 21. Using the Assistant Outside the IDE
Use a standalone chat interface for:
- Brainstorming  
- Architecture  
- Documentation  
- Naming  
- Planning  
- Onboarding  

Standalone tools offer:
- Larger context windows  
- Better long‑form reasoning  
- Separation from code  

---

## 22. Security, Privacy, and Responsible Use
Never share:
- Secrets  
- Credentials  
- Sensitive business logic  
- Proprietary algorithms  
- Customer data  

Anonymise when needed.  
Follow company policy.

---

## 23. When Not to Use the Assistant
- Security‑critical code  
- Ambiguous requirements  
- Deep domain logic  
- When it slows you down  

---

## 24. Quick‑Reference Cheat Sheet

### Do
- Provide context  
- Be specific  
- Iterate  
- Ask for reasoning  
- Review everything  

### Don’t
- Paste sensitive data  
- Ask for huge multi‑file projects  
- Accept vague answers  
- Assume it knows your architecture  
- Assume it knows the latest versions  

### Useful starters
- “Refactor this…”  
- “Explain this error…”  
- “Generate tests for…”  
- “Propose three alternatives…”  
- “List assumptions you made…”  
- “Show me the documentation you’re basing this on.”  

---

# Appendix: Examples of Well‑Formatted Prompts

### Refactoring
```
Refactor the highlighted function for readability.
Keep the public API unchanged.
Avoid introducing new dependencies.
Explain your reasoning briefly.
```

### Debugging
```
Here is the error message and the relevant code (highlighted).
Propose three possible causes and how to test each one.
```

### Test generation
```
Generate unit tests for the highlighted function.
Include edge cases, invalid inputs, and failure modes.
Avoid mocking unless necessary.
```

### Architecture exploration
```
I’m designing a feature that needs X, Y, and Z.
Propose three architectural approaches with pros and cons.
Assume a microservices environment.
```

### Documentation
```
Write a concise README section explaining how this module works.
Focus on purpose, inputs, outputs, and constraints.
```

### Resetting
```
Let’s start fresh.
Here’s the problem I’m trying to solve…
Here are the constraints…
Here’s what I need from you now.
```

### Checking for outdated APIs
```
Is this API current as of the latest version of the library?
If you’re unsure, show me the documentation you’re basing this on.
```

### Challenging assumptions
```
List the assumptions you made about this code.
Identify any that might be incorrect.
```

### Alternative designs
```
Propose three different implementations of this function.
One optimized for readability, one for performance, one for minimal dependencies.
```
