SAMPLING_PROFILES = {
    "conservative": {
        "temperature": 0.15,
        "top_p": 0.35,
        "max_tokens": 512,
    },
    "balanced": {
        "temperature": 0.55,
        "top_p": 0.85,
        "max_tokens": 512,
    },
    "creative": {
        "temperature": 1.25,
        "top_p": 1.0,
        "max_tokens": 512,
    },
    "chaotic": {
        "temperature": 1.7,
        "top_p": 1.0,
        "max_tokens": 512,
    }
}


class Environment:

    MODEL_REGISTRY = {
        "llama3_base": "llama3:text",
        "llama3_instruct": "llama3",
    }


    def __init__(self, host: str, params: dict, model_key: str, models: dict = None, raw: bool = False, name: str = None):
        self.host = host
        self.params = params
        self.model_key = model_key
        self.models = models or self.MODEL_REGISTRY
        self.raw = raw
        self.name = name


    def get_model(self, key: str) -> str:
        return self.models[key]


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
            "model_name": self.get_model(self.model_key),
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
        raise ValueError(
            f"Unknown sampling profile '{profile_name}'. "
            f"Available profiles: {list(SAMPLING_PROFILES.keys())}"
        )

       profile = SAMPLING_PROFILES[profile_name]
       return env.with_overrides(**profile)


BASE_ENV = Environment(
    host="http://localhost:11434",
    params={
        "temperature": 0.7,
        "top_p": 0.9,
        "num_predict": 200,
    },
    model_key="llama3_base",
    raw=True,
    name="base"
)

ALIGNED_ENV = BASE_ENV.with_overrides(
    model_key="llama3_instruct",
    raw=False,
    name="aligned",
    num_predict=None
)
