import os, re
from datetime import datetime

class Writer:

    def __init__(self, notebook_name, experiment_id):
        self.notebook_name = re.sub(r"[^a-zA-Z0-9_-]", "_", notebook_name)
        self.experiment_id = re.sub(r"[^a-zA-Z0-9_-]", "_", experiment_id)
        self.project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    def timestamp(self):
        """Return a compact timestamp for filenames."""
        return datetime.now().strftime("%Y%m%d_%H%M%S")


    def save_output(self, text):
        """
        Save model output to the appropriate directory.
        """

        # Use project_root instead of relative paths
        base_dir = os.path.join(self.project_root, "data", self.notebook_name)
        os.makedirs(base_dir, exist_ok=True)

        filename = f"{self.experiment_id}_{self.timestamp()}.md"
        path = os.path.join(base_dir, filename)

        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        
        return path
    

    def write(self, experiment_title, output, formatter):
        """
        Format the output using the given formatter function,
        then save it to disk.
        
        formatter: a function like format_single_output() or format_contrastive_output()
        """
        text = formatter(experiment_title, output)
        return self.save_output(text)
