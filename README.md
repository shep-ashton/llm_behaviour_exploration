# LLM Bias Exploration

This repository is a structured environment for exploring behavioural differences between
raw and alignment‑tuned large language models. The goal is to build a clear, auditable
understanding of how alignment affects tone, refusal patterns, bias expression, and
general model behaviour under controlled prompts.

The workflow is intentionally split into two modes:

- **Notebooks** — exploratory experiments, annotations, comparisons, visualisations  
- **Scripts** — reusable utilities that support repeatable experiments

This separation keeps the research process transparent, teachable, and easy to extend.

---

## 🧭 Project Structure
```
llm_bias_exploration/
│
├── notebooks/        # Exploratory experiments (Jupyter notebooks)
├── scripts/          # Reusable Python utilities
├── data/
│   ├── raw/          # Unmodified model outputs
│   └── processed/    # Cleaned or structured datasets
├── results/
│   ├── logs/         # Experiment logs
│   └── plots/        # Visualisations and charts
│
├── .env.example      # Template for environment variables
├── requirements.txt  # Python dependencies
└── README.md
```

---

## ⚙️ Environment Setup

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

## 🧪 Running Experiments

Open the repository in VS Code and use the built‑in notebook support:

1. Open a notebook from the `notebooks/` directory  
2. Select your `.venv` as the kernel  
3. Run cells to compare model outputs, analyse behaviour, and record observations  

Notebooks are used for:

- prompt‑response comparisons  
- tone and sentiment analysis  
- refusal pattern mapping  
- bias probing  
- visualisation of behavioural differences  

As stable patterns emerge, reusable logic is extracted into the `scripts/` directory.

---

## 🎯 Project Goals

- Build a mapped understanding of how alignment changes model behaviour  
- Develop reproducible experiments for comparing raw vs aligned models  
- Create tools for analysing tone, bias, hedging, and refusal patterns  
- Document findings in a clear, auditable format  

This repository is designed to evolve as new experiments and insights emerge.

---

## 📄 License

This project is licensed under the MIT License.

---
