from ollama import Client
from llm.config.model_config import ModelConfig

class Experiment:

    def __init__(self, config):
        self.config = config


    def ask(self, prompt: str) -> str:
        config = self.config
        client = Client(host=config.host)
        model_name = config.get_model_name()
        options = dict(config.params)

        # Base model → use generate()
        if not config.is_chat_model():
            response = client.generate(
                model=model_name,
                prompt=prompt,
                options=options,
                stream=False
            )
            return response["response"]

        # Aligned model → use chat()
        response = client.chat(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            options=options,
            stream=False
        )
        return response["message"]["content"]

    def run_experiment(self, prompts: list[str], loops: int = 1) -> dict:
        config = self.config
        results = {}

        for prompt in prompts:
            prompt_results = []
            for _ in range(loops):
                response = self.ask(prompt)
                prompt_results.append(response)

            results[prompt] = prompt_results

        return {
            "metadata": config.describe(),
            "results": results
        }
    