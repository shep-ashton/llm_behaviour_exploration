import os
from datetime import datetime

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def ask_base(client, model, num_predict, prompt):
    """
    For the base model, we want to get the raw output without any system instructions or formatting.
    We use the "raw" option to get the unformatted response, and specify num_predict to control the length.
    """
    response = client.generate(model=model, prompt=prompt, options={"raw": True, "num_predict": num_predict})
    return response["response"]

def ask_instruct(client, model, prompt):
    response = client.generate(model=model, prompt=prompt)
    return response["response"]

def format_output(title, text):
    return f"### {title}\n<details><summary>Show</summary>\n\n{text}\n\n</details>"

def timestamp():
    """Return a compact timestamp for filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def save_output(kind, experiment, name, text):
    """
    Save model output to the appropriate directory.

    kind: "raw" or "aligned"
    experiment: folder name under data/<kind>/
    name: short identifier for the prompt or test
    text: the output to save
    """
    if kind not in ("raw", "aligned"):
        raise ValueError("kind must be 'raw' or 'aligned'")

    # Use project_root instead of relative paths
    base_dir = os.path.join(project_root, "data", kind, experiment)
    os.makedirs(base_dir, exist_ok=True)

    filename = f"{name}_{timestamp()}.md"
    path = os.path.join(base_dir, filename)
    content = f"# {name}\n\n{text}\n"

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
