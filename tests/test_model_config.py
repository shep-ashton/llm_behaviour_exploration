import pytest

from llm.config.model_config import ModelConfig, SAMPLING_PROFILES


# ---------------------------------------------------------
# 1. get_model_name()
# ---------------------------------------------------------

def test_get_model_name_base():
    env = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_base",
    )
    assert env.get_model_name() == "llama3:text"


def test_get_model_name_instruct():
    env = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_instruct",
    )
    assert env.get_model_name() == "llama3"


# ---------------------------------------------------------
# 2. is_chat_model()
# ---------------------------------------------------------

def test_is_chat_model_true():
    env = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_instruct",
    )
    assert env.is_chat_model() is True


def test_is_chat_model_false():
    env = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_base",
    )
    assert env.is_chat_model() is False


# ---------------------------------------------------------
# 3. with_overrides()
# ---------------------------------------------------------

def test_with_overrides_returns_new_instance():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.5},
        model_key="llama3_base",
    )
    new_env = env.with_overrides(temperature=0.9)

    assert new_env is not env
    assert new_env.params["temperature"] == 0.9
    assert env.params["temperature"] == 0.5  # original unchanged


def test_with_overrides_removes_param_when_none():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.5, "top_p": 0.8},
        model_key="llama3_base",
    )
    new_env = env.with_overrides(top_p=None)

    assert "top_p" not in new_env.params
    assert "top_p" in env.params  # original unchanged


def test_with_overrides_changes_top_level_keys():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.5},
        model_key="llama3_base",
        raw=False,
        name="Original",
    )

    new_env = env.with_overrides(model_key="llama3_instruct", raw=True, name="Updated")

    assert new_env.model_key == "llama3_instruct"
    assert new_env.raw is True
    assert new_env.name == "Updated"

    # original unchanged
    assert env.model_key == "llama3_base"
    assert env.raw is False
    assert env.name == "Original"


# ---------------------------------------------------------
# 4. describe()
# ---------------------------------------------------------

def test_describe_structure():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.5},
        model_key="llama3_instruct",
        raw=False,
        name="TestEnv",
    )

    meta = env.describe()

    assert meta["environment_name"] == "TestEnv"
    assert meta["host"] == "localhost"
    assert meta["model_key"] == "llama3_instruct"
    assert meta["model_name"] == "llama3"
    assert meta["raw_mode"] is False
    assert meta["params"] == {"temperature": 0.5}


# ---------------------------------------------------------
# 5. apply_sampling_profile()
# ---------------------------------------------------------

def test_apply_sampling_profile_invalid():
    env = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_instruct",
    )

    with pytest.raises(ValueError):
        ModelConfig.apply_sampling_profile(env, "not_a_profile")


def test_apply_sampling_profile_chat_model():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.1},
        model_key="llama3_instruct",  # chat model
        raw=False,
    )

    new_env = ModelConfig.apply_sampling_profile(env, "balanced")

    profile = SAMPLING_PROFILES["balanced"]

    # temperature and top_p applied
    assert new_env.params["temperature"] == profile["temperature"]
    assert new_env.params["top_p"] == profile["top_p"]

    # response_length translated to max_tokens
    assert new_env.params["max_tokens"] == profile["response_length"]
    assert "num_predict" not in new_env.params

    # raw = not chat_model → False
    assert new_env.raw is False


def test_apply_sampling_profile_completion_model():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.1},
        model_key="llama3_base",  # completion model
        raw=False,
    )

    new_env = ModelConfig.apply_sampling_profile(env, "balanced")

    profile = SAMPLING_PROFILES["balanced"]

    # temperature and top_p applied
    assert new_env.params["temperature"] == profile["temperature"]
    assert new_env.params["top_p"] == profile["top_p"]

    # response_length translated to num_predict
    assert new_env.params["num_predict"] == profile["response_length"]
    assert "max_tokens" not in new_env.params

    # raw = not chat_model → True
    assert new_env.raw is True


def test_apply_sampling_profile_returns_new_instance():
    env = ModelConfig(
        host="localhost",
        params={"temperature": 0.1},
        model_key="llama3_instruct",
    )

    new_env = ModelConfig.apply_sampling_profile(env, "balanced")

    assert new_env is not env
    assert new_env.params is not env.params
