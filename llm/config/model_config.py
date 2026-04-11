from .sampling_profiles import SAMPLING_PROFILES

class ModelConfig:

    MODEL_REGISTRY = {
        "llama3_base": {"name": "llama3:text", "type": "completion"},
        "llama3_instruct": {"name": "llama3", "type": "chat"},
    }


    def __init__(self, host: str, params: dict, model_key: str, models: dict = None, raw: bool = False, name: str = None):
        self.host = host
        self.params = params
        self.model_key = model_key
        self.models = models or self.MODEL_REGISTRY
        self.raw = raw
        self.name = name


    def get_model_name(self) -> str:
        return self.models[self.model_key]["name"]


    def is_chat_model(self):
        return self.models[self.model_key]["type"] == "chat"


    def with_overrides(self, **overrides):
        # Start with a copy of existing params
        new_params = dict(self.params)

        # Apply overrides to params (except top-level keys)
        for key, value in overrides.items():
            if key in ("model_key", "raw", "name"):
                continue

            if value is None:
                # Remove the key entirely
                new_params.pop(key, None)
            else:
                # Override or add the key
                new_params[key] = value

        # Build the new environment
        return ModelConfig(
            host=self.host,
            params=new_params,
            model_key=overrides.get("model_key", self.model_key),
            models=self.models,
            raw=overrides.get("raw", self.raw),
            name=overrides.get("name", self.name),
        )


    def describe(self) -> dict:
        return {
            "environment_name": self.name,
            "host": self.host,
            "model_key": self.model_key,
            "model_name": self.get_model_name(),
            "raw_mode": self.raw,
            "params": self.params,
        }



    def apply_sampling_profile(self, profile: dict):
        """
        Return a new ModelConfig with the given sampling profile applied.
        The profile is a dict from SAMPLING_PROFILES.
        """

        # Copy so we can mutate safely
        translated = dict(profile)

        # Translate model-agnostic "response_length" into model-specific params
        if "response_length" in translated:
            response_length = translated.pop("response_length")

            if self.is_chat_model():
                translated["max_tokens"] = response_length
            else:
                translated["num_predict"] = response_length

        # Raw mode is the inverse of chat model
        translated["raw"] = not self.is_chat_model()

        # Apply overrides and return a new ModelConfig
        return self.with_overrides(**translated)

