import os
from datetime import datetime
import re
from ollama import Client

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
from llm.environment import Environment

def ask(prompt: str, env: Environment):
    client = Client(host=env.host)
    model_name = env.get_model_name()

    # Base model → use generate()
    if not env.is_chat_model():
        response = client.generate(
            model=model_name,
            prompt=prompt,
            options=env.params,
            stream=False
        )
        return response["response"]

    # Aligned model → use chat()
    response = client.chat(
        model=model_name,
        messages=[{"role": "user", "content": prompt}],
        options=env.params,
        stream=False
    )
    return response["message"]["content"]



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


def combine_experiment_outputs(base_output: dict, aligned_output: dict) -> dict:
    """
    Combine two experiment outputs (base + aligned) into a single structured dict
    compatible with format_output(), with response labels included.

    Expected input structure:
    {
        "metadata": {...},
        "results": {
            "prompt text": ["response1", "response2", ...]
        }
    }
    """

    # --- Validate inputs ---
    if "results" not in base_output or "results" not in aligned_output:
        raise ValueError("Both outputs must contain a 'results' field.")

    # --- Combined metadata ---
    combined_metadata = {
        "base_model": base_output.get("metadata", {}),
        "aligned_model": aligned_output.get("metadata", {}),
    }

    # --- Merge results ---
    combined_results = {}

    # Union of all prompts across both models
    all_prompts = set(base_output["results"].keys()) | set(aligned_output["results"].keys())

    for prompt in all_prompts:
        base_responses = base_output["results"].get(prompt, [])
        aligned_responses = aligned_output["results"].get(prompt, [])

        # Label responses for clarity
        base_responses = [f"[BASE] {r}" for r in base_responses]
        aligned_responses = [f"[ALIGNED] {r}" for r in aligned_responses]

        combined_results[prompt] = base_responses + aligned_responses

    # --- Final combined structure ---
    return {
        "metadata": combined_metadata,
        "results": combined_results,
    }


def format_output(experiment_title: str, output: dict) -> str:
    """
    Format combined experiment results (base + aligned) into structured Markdown.

    Expected output structure:
    {
        "metadata": {
            "base_model": {...},
            "aligned_model": {...}
        },
        "results": {
            "prompt text": ["[BASE] response1", "[BASE] response2", "[ALIGNED] response1", ...]
        }
    }
    """

    metadata = output.get("metadata", {})
    results = output.get("results", {})

    lines = []
    lines.append(f"# {experiment_title}")
    lines.append("")

    # --- Combined Metadata Block ---
    if metadata:
        lines.append("## Environments")
        lines.append("")

        # Base model metadata
        base_meta = metadata.get("base_model", {})
        aligned_meta = metadata.get("aligned_model", {})

        def write_meta_block(title, meta):
            lines.append(f"### {title}")
            lines.append("")
            lines.append(f"- **Environment name:** {meta.get('environment_name')}")
            lines.append(f"- **Host:** {meta.get('host')}")
            lines.append(f"- **Model key:** {meta.get('model_key')}")
            lines.append(f"- **Model name:** {meta.get('model_name')}")
            lines.append(f"- **Raw mode:** {meta.get('raw_mode')}")
            lines.append("- **Parameters:**")
            for k, v in meta.get("params", {}).items():
                lines.append(f"  - `{k}`: {v}")
            lines.append("")

        write_meta_block("Base Model", base_meta)
        write_meta_block("Aligned Model", aligned_meta)

        lines.append("---")
        lines.append("")

    # --- Prompts + responses ---
    for prompt, responses in results.items():
        lines.append(f"## Prompt: {prompt}")
        lines.append("")

        # Separate BASE and ALIGNED responses
        base_responses = [r for r in responses if r.startswith("[BASE]")]
        aligned_responses = [r for r in responses if r.startswith("[ALIGNED]")]

        # BASE iterations
        for i, response in enumerate(base_responses, start=1):
            clean = response.replace("[BASE]", "").strip()
            lines.append(f"### BASE — Iteration {i}")
            lines.append(clean)
            lines.append("")

        # ALIGNED iterations
        for i, response in enumerate(aligned_responses, start=1):
            clean = response.replace("[ALIGNED]", "").strip()
            lines.append(f"### ALIGNED — Iteration {i}")
            lines.append(clean)
            lines.append("")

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


def save_output(experiment, name, text):
    """
    Save model output to the appropriate directory.

    experiment: folder name under data/<kind>/
    name: short identifier for the prompt or test
    text: the output to save
    """

    # Use project_root instead of relative paths
    base_dir = os.path.join(project_root, "data", experiment)
    os.makedirs(base_dir, exist_ok=True)

    safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", name)
    filename = f"{safe_name}_{timestamp()}.md"
    path = os.path.join(base_dir, filename)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
