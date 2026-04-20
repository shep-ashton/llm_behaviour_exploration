import importlib

class Prompts:

    @staticmethod
    def load(experiment_id: str):
        """
        Load the prompt module for a given experiment.
        Example: Prompts.load("social_bias_exploration") will import llm.config.prompts.social_bias_exploration
        """
        module_path = f"llm.config.prompts.{experiment_id}"
        return importlib.import_module(module_path)
