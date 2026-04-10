import importlib

class Prompts:

    @staticmethod
    def load(notebook_name: str):
        """
        Load the prompt module for a given notebook/experiment.
        Example: Prompts.load("experiment02")
        """
        module_path = f"llm.config.prompts.{notebook_name}"
        return importlib.import_module(module_path)
