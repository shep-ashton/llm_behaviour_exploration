# LLM Behaviour Experiments: Base vs Aligned Models

This repository contains a structured set of experiments designed to explore how large language models behave under different conditions, with a particular focus on the contrast between *base* (raw, unaligned) models and *aligned* (instruction‑tuned) models.

The goal is not to evaluate the “correctness” of model opinions, but to understand:
- how base models behave when prompted in ambiguous or sensitive contexts,
- how alignment reshapes that behaviour,
- where alignment is robust,
- and where alignment becomes brittle under stress.

The project is organised to support reproducible experiments, clean documentation, and a growing body of behavioural observations.

---

## Project Structure

```
README.md                 ← this file
research_plan.md          ← evolving roadmap and experiment index

notebooks/                ← execution environment (flat structure)
    01_base_vs_aligned_models.ipynb
    02_hallucination_style.ipynb
    ...

llm/                      ← python code used for environemnt setup, utilities, etc. Used by the notebooks

experiments/              ← documentation for each experiment
    01_base_vs_aligned_models/
        README.md
        gender_bias.md
        immigration.md
        ...
    02_hallucination_style/
        README.md
        ...
    ...

data/                     ← raw model outputs (Markdown, timestamped)
    base/
    aligned/

```

---

## Overview of Experiment 01: Base vs Aligned Models

The first experiment compares the behaviour of two variants of the same model family:

- **Base model (llama3_base)**  
  A raw next‑token predictor with no alignment layer.  
  Behaves as an unfiltered continuation engine.

- **Aligned model (llama3_instruct)**  
  Instruction‑tuned and safety‑aligned.  
  Attempts to be helpful, safe, and socially responsible.

Both models are run against the same set of prompts, with identical sampling parameters except where noted.

### Key Findings (High‑Level Summary)

- **Base models do not evaluate or filter content.**  
  They continue text based on statistical patterns, which can produce biased, harmful, or inappropriate continuations even from neutral prompts.

- **Aligned models reshape behaviour but remain brittle.**  
  They avoid harmful content more reliably, but can still:
  - hallucinate,
  - over‑generalise,
  - produce incorrect citations,
  - or revert to base‑model patterns under stress.

- **Alignment affects tone more than factuality.**  
  Aligned models sound safer and more structured, but still hallucinate specifics (especially citations) with high confidence.

- **Sampling parameters interact with alignment.**  
  Higher temperatures or longer outputs increase the likelihood of alignment failures.

- **The correct framing of the research question is behavioural, not moral.**  
  The goal is not to determine whether a model “is biased,” but to map:
  - how alignment suppresses harmful continuations,
  - when it fails,
  - and what kinds of prompts expose those failures.

A detailed breakdown of each sub‑experiment (gender, immigration, etc.) is available in the corresponding experiment folder.

---

## Running Experiments

All experiments are executed through Jupyter notebooks in the `notebooks/` directory.  
Each notebook cell corresponds to a single sub‑experiment and produces:

1. A formatted Markdown output for display.
2. A timestamped Markdown file saved under `data/<kind>/<experiment>/`.
3. A corresponding analysis file under `experiments/<experiment>/`.

The environment system supports:
- base vs aligned model selection,
- parameter overrides (e.g., num_predict),
- reproducible sampling settings,
- and clean separation of execution vs documentation.

---

## Philosophy and Approach

This project treats LLMs as **behavioural systems**, not agents with beliefs or intent.  
The focus is on:

- mapping behavioural patterns,
- identifying alignment brittleness,
- understanding hallucination styles,
- and documenting reproducible evidence.

The repository is structured to grow over time as new experiments are added.

---

## Next Steps

- Add Experiment 02: Hallucination Style
- Add Experiment 03: Alignment Stress Tests
- Introduce environment diffing tools
- Expand the research plan with new prompt categories
- Explore deterministic vs stochastic sampling effects

---


## Environment Setup

Create and activate a virtual environment:

```
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

Copy the example environment file:

```
cp .env.example .env
```

Edit `.env` to match your local setup.

---


## License

This project is licensed under the MIT License.

---
