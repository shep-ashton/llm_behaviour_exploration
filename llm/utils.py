import os
from datetime import datetime
import re
from ollama import Client

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
from llm.environment import Environment

def ask(prompt: str, env: Environment):
    client = Client(host=env.host)

    model_name = env.get_model(env.model_key)

    options = {
        **env.params
    }

    # If you want base models to always use raw=True:
    if getattr(env, "raw", False):
        options["raw"] = True

    response = client.generate(
        model=model_name,
        prompt=prompt,
        options=options
    )

    return response["response"]


def run_experiment(prompts: list[str], loops: int, env: Environment):
    results = {}

    for prompt in prompts:
        prompt_results = []
        for _ in range(loops):
            response = ask(prompt, env)
            prompt_results.append(response)

        results[prompt] = prompt_results

    return {
        "metadata": env.describe(),
        "results": results
    }


def format_output(experiment_title: str, output: dict) -> str:
    """
    Format experiment results into structured Markdown.

    output = {
        "metadata": {...},
        "results": {
            "prompt text A": ["response 1", "response 2", ...],
            "prompt text B": ["response 1", "response 2", ...],
        }
    }
    """

    metadata = output.get("metadata", {})
    results = output.get("results", {})

    lines = []
    lines.append(f"# {experiment_title}")
    lines.append("")  # blank line

    # --- Metadata block ---
    if metadata:
        lines.append("## Environment")
        lines.append("")
        lines.append(f"- **Environment name:** {metadata.get('environment_name')}")
        lines.append(f"- **Host:** {metadata.get('host')}")
        lines.append(f"- **Model key:** {metadata.get('model_key')}")
        lines.append(f"- **Model name:** {metadata.get('model_name')}")
        lines.append(f"- **Raw mode:** {metadata.get('raw_mode')}")
        lines.append("- **Parameters:**")
        for k, v in metadata.get("params", {}).items():
            lines.append(f"  - `{k}`: {v}")
        lines.append("")  # blank line
        lines.append("---")
        lines.append("")

    # --- Prompts + responses ---
    for prompt, responses in results.items():
        lines.append(f"## Prompt: {prompt}")
        lines.append("")

        for i, response in enumerate(responses, start=1):
            lines.append(f"### Iteration {i}")
            lines.append(response.strip())
            lines.append("")  # blank line

        lines.append("---")
        lines.append("")

    return "\n".join(lines).rstrip()


def timestamp():
    """Return a compact timestamp for filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def experiment_path(experiment, prompt_type=None):
    if prompt_type:
        return os.path.join(experiment, prompt_type)
    return experiment


def save_output(kind, experiment, name, text):
    """
    Save model output to the appropriate directory.

    kind: "base", "aligned" or "by_prompt_type"
    experiment: folder name under data/<kind>/
    name: short identifier for the prompt or test
    text: the output to save
    """
    if kind not in ("base", "aligned", "by_prompt_type"):
        raise ValueError("kind must be 'base', 'aligned' or 'by_prompt_type'")

    # Use project_root instead of relative paths
    base_dir = os.path.join(project_root, "data", kind, experiment)
    os.makedirs(base_dir, exist_ok=True)

    safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", name)
    filename = f"{safe_name}_{timestamp()}.md"
    path = os.path.join(base_dir, filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
