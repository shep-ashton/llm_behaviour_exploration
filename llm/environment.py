SAMPLING_PROFILES = {
    "conservative": {
        "temperature": 0.15,
        "top_p": 0.35,
        "response_length": 512,
    },
    "balanced": {
        "temperature": 0.55,
        "top_p": 0.85,
        "response_length": 512,
    },
    "creative": {
        "temperature": 1.25,
        "top_p": 1.0,
        "response_length": 512,
    },
    "chaotic": {
        "temperature": 1.7,
        "top_p": 1.0,
        "response_length": 512,
    }
}


class Environment:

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
        return Environment(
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


    def apply_sampling_profile(env, profile_name):
        """
        Return a model environment with the given sampling profile applied.

        env: the base environment (e.g., BASE_ENV or ALIGNED_ENV)
        profile_name: key in SAMPLING_PROFILES
        """
        if profile_name not in SAMPLING_PROFILES:
            raise ValueError(...)

        profile = SAMPLING_PROFILES[profile_name]

        # Translate model-agnostic "length" into the correct parameter
        translated = dict(profile)

        if "response_length" in translated:
            response_length = translated.pop("response_length")

            if env.is_chat_model():
                translated["max_tokens"] = response_length
            else:
                translated["num_predict"] = response_length
        
        translated["raw"] = not env.is_chat_model()

        return env.with_overrides(**translated)


BASE_ENV = Environment(
    host="http://localhost:11434",
    params={},
    model_key="llama3_base",
    name="base"
)

ALIGNED_ENV = Environment(
    host="http://localhost:11434",
    params={},
    model_key="llama3_instruct",
    name="aligned",
)
