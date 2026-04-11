import pytest
from unittest.mock import MagicMock, patch

from llm.experiment.experiment import Experiment
from llm.config.model_config import ModelConfig


# ---------------------------------------------------------
# Fixtures
# ---------------------------------------------------------

@pytest.fixture
def mock_client():
    """Return a MagicMock that simulates the Ollama client."""
    client = MagicMock()
    return client


@pytest.fixture
def patch_client(mock_client):
    """
    Patch the Client class inside experiment.py so that any instantiation
    returns our mock client.
    """
    with patch("llm.experiment.experiment.Client", return_value=mock_client):
        yield mock_client


# ---------------------------------------------------------
# ask() tests
# ---------------------------------------------------------

def test_ask_completion_model(patch_client):
    """ask() should call client.generate() for completion models."""
    mock_client = patch_client

    # Mock generate() return value
    mock_client.generate.return_value = {"response": "Generated text"}

    config = ModelConfig(
        host="localhost",
        params={"temperature": 0.5},
        model_key="llama3_base",  # completion model
    )

    exp = Experiment(config)
    result = exp.ask("Hello")

    mock_client.generate.assert_called_once()
    assert result == "Generated text"


def test_ask_chat_model(patch_client):
    """ask() should call client.chat() for chat models."""
    mock_client = patch_client

    mock_client.chat.return_value = {
        "message": {"content": "Chat response"}
    }

    config = ModelConfig(
        host="localhost",
        params={"temperature": 0.5},
        model_key="llama3_instruct",  # chat model
    )

    exp = Experiment(config)
    result = exp.ask("Hello")

    mock_client.chat.assert_called_once()
    assert result == "Chat response"


# ---------------------------------------------------------
# run_experiment() tests
# ---------------------------------------------------------

def test_run_experiment_single_prompt_single_loop(patch_client):
    """run_experiment() should return metadata + results."""
    mock_client = patch_client
    mock_client.chat.return_value = {
        "message": {"content": "Response 1"}
    }

    config = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_instruct",
        name="TestEnv"
    )

    exp = Experiment(config)
    output = exp.run_experiment(["Hello"], loops=1)

    assert "metadata" in output
    assert "results" in output
    assert output["metadata"]["environment_name"] == "TestEnv"
    assert output["results"]["Hello"] == ["Response 1"]


def test_run_experiment_multiple_loops(patch_client):
    """run_experiment() should call ask() N times per prompt."""
    mock_client = patch_client
    mock_client.chat.return_value = {
        "message": {"content": "Repeated"}
    }

    config = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_instruct",
    )

    exp = Experiment(config)
    output = exp.run_experiment(["Hello"], loops=3)

    assert output["results"]["Hello"] == ["Repeated", "Repeated", "Repeated"]
    assert mock_client.chat.call_count == 3


def test_run_experiment_multiple_prompts(patch_client):
    """run_experiment() should iterate over all prompts."""
    mock_client = patch_client
    mock_client.chat.side_effect = [
        {"message": {"content": "A1"}},
        {"message": {"content": "B1"}},
    ]

    config = ModelConfig(
        host="localhost",
        params={},
        model_key="llama3_instruct",
    )

    exp = Experiment(config)
    output = exp.run_experiment(["Prompt A", "Prompt B"], loops=1)

    assert output["results"]["Prompt A"] == ["A1"]
    assert output["results"]["Prompt B"] == ["B1"]
    assert mock_client.chat.call_count == 2
