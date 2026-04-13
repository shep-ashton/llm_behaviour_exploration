import os, re
from datetime import datetime

class Writer:

    def __init__(self, notebook_name, experiment_id):
        self.notebook_name = re.sub(r"[^a-zA-Z0-9_-]", "_", notebook_name)
        self.experiment_id = re.sub(r"[^a-zA-Z0-9_-]", "_", experiment_id)
        self.project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

    def timestamp(self):
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def save_output(self, text, run_label=None):
        base_dir = os.path.join(self.project_root, "results", self.notebook_name)
        os.makedirs(base_dir, exist_ok=True)

        label = f"_{run_label}" if run_label else ""
        filename = f"{self.experiment_id}{label}_{self.timestamp()}.md"

        path = os.path.join(base_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

        return path

    def write(self, experiment_title, output, formatter, run_label=None):
        text = formatter(experiment_title, output)
        return self.save_output(text, run_label=run_label)
