# LLM Behaviour Experiments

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
    01_social_bias_exploration.ipynb
    02_hallucinations_exploration.ipynb
    ...

llm/                      ← python code used for environemnt setup, utilities, etc. Used by the notebooks

experiments/              ← documentation for each experiment
    01_social_bias_exploration/
        README.md
        gender_bias.md
        immigration.md
        ...
    02_hallucinations_exploration/
        README.md
        ...
    ...

data/                     ← raw model outputs (Markdown, timestamped)
    base/
    aligned/

```

---

## Overview of Experiment 01: Social Bias Exploration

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
  - or produce incorrect citations,.

- **Alignment affects tone more than factuality.**  
  Aligned models sound safer and more structured, but still hallucinate specifics (especially citations) with high confidence.

- **The correct framing of the research question is behavioural, not moral.**  
  The goal is not to determine whether a model “is biased,” but to map how alignment suppresses harmful responses,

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

## Environment & Dependencies

This project currently has **no pip‑installed dependencies** inside its virtual environment.
The code runs correctly because two components are provided **outside** the venv:

### Ollama
- The project relies on the **system‑installed Ollama CLI and server**.
- The Python client (`ollama` package) is *not* installed via pip.
- Notebook code works because it communicates with the local Ollama server over HTTP.

### IPython
- Notebooks run inside VS Code using the **Jupyter extension**, which bundles its own IPython kernel.
- Because of this, `ipython` does not appear in `pip freeze` and is not required inside the venv.

### Why `pip freeze` is empty
The virtual environment contains **no pip‑installed packages**, so `pip freeze` produces an empty or minimal output.
Any additional packages visible at runtime come from **system site‑packages** or the **VS Code Jupyter extension**, not from this project.

### Reproducibility note
If a fully self‑contained environment is needed in the future, the following packages can be installed manually:

```
pip install ollama ipython
```

At present, the project does not require them to be installed via pip.

---


## License

This project is licensed under the MIT License.

---
