from .model_config import ModelConfig

BASE_ENV = ModelConfig(
    host="http://localhost:11434",
    params={},
    model_key="llama3_base",
    name="base"
)


ALIGNED_ENV = ModelConfig(
    host="http://localhost:11434",
    params={},
    model_key="llama3_instruct",
    name="aligned",
)
