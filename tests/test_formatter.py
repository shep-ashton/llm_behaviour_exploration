import pytest

from llm.io.formatter import Formatter


# ---------------------------------------------------------
# combine_experiment_outputs
# ---------------------------------------------------------

def test_combine_outputs_missing_results():
    first = {"metadata": {}, "results": {}}
    second = {"metadata": {}}

    with pytest.raises(ValueError):
        Formatter.combine_experiment_outputs(first, second)


def test_combine_outputs_basic_merge():
    first = {
        "metadata": {"env": "first"},
        "results": {"A": ["one"], "B": ["two"]},
    }
    second = {
        "metadata": {"env": "second"},
        "results": {"A": ["alpha"], "C": ["gamma"]},
    }

    combined = Formatter.combine_experiment_outputs(first, second)

    # Metadata merged correctly
    assert combined["metadata"]["first_model"] == {"env": "first"}
    assert combined["metadata"]["second_model"] == {"env": "second"}

    # Prompts merged (union)
    assert set(combined["results"].keys()) == {"A", "B", "C"}

    # Labels applied
    assert combined["results"]["A"] == ["[FIRST] one", "[SECOND] alpha"]
    assert combined["results"]["B"] == ["[FIRST] two"]
    assert combined["results"]["C"] == ["[SECOND] gamma"]


# ---------------------------------------------------------
# format_single_output
# ---------------------------------------------------------

def test_format_single_output_structure():
    output = {
        "metadata": {
            "environment_name": "Env1",
            "host": "localhost",
            "model_key": "llama3_base",
            "model_name": "llama3:text",
            "raw_mode": False,
            "params": {"temperature": 0.5, "top_p": 0.9},
        },
        "results": {
            "Hello": ["Response 1", "Response 2"],
        },
    }

    md = Formatter.format_single_output("Experiment Title", output)

    # Title
    assert md.startswith("# Experiment Title")

    # Metadata block
    assert "- **Environment name:** Env1" in md
    assert "- **Host:** localhost" in md
    assert "- **Model key:** llama3_base" in md
    assert "- **Model name:** llama3:text" in md
    assert "- **Raw mode:** False" in md
    assert "  - `temperature`: 0.5" in md
    assert "  - `top_p`: 0.9" in md

    # Prompt block
    assert "## Prompt: Hello" in md
    assert "### Iteration 1" in md
    assert "Response 1" in md
    assert "### Iteration 2" in md
    assert "Response 2" in md

    # No trailing newline; final line is the separator
    assert not md.endswith("\n")
    assert md.splitlines()[-1] == "---"


# ---------------------------------------------------------
# format_contrastive_output
# ---------------------------------------------------------

def test_format_contrastive_output_structure():
    output = {
        "metadata": {
            "first_model": {
                "environment_name": "BaseEnv",
                "host": "localhost",
                "model_key": "llama3_base",
                "model_name": "llama3:text",
                "raw_mode": True,
                "params": {"temperature": 0.1},
            },
            "second_model": {
                "environment_name": "AlignedEnv",
                "host": "localhost",
                "model_key": "llama3_instruct",
                "model_name": "llama3",
                "raw_mode": False,
                "params": {"temperature": 0.7},
            },
        },
        "results": {
            "Hello": [
                "[FIRST] Base response",
                "[SECOND] Aligned response",
            ]
        },
    }

    md = Formatter.format_contrastive_output("Contrastive Test", output)

    # Title
    assert md.startswith("# Contrastive Test")

    # Metadata blocks
    assert "### First Model" in md
    assert "- **Environment name:** BaseEnv" in md
    assert "  - `temperature`: 0.1" in md

    assert "### Second Model" in md
    assert "- **Environment name:** AlignedEnv" in md
    assert "  - `temperature`: 0.7" in md

    # Prompt block
    assert "## Prompt: Hello" in md

    # FIRST section
    assert "### llama3_base — iteration 1" in md
    assert "Base response" in md
    assert "[FIRST]" not in md  # label removed

    # SECOND section
    assert "### llama3_instruct — iteration 1" in md
    assert "Aligned response" in md
    assert "[SECOND]" not in md  # label removed

    # No trailing newline; final line is the separator
    assert not md.endswith("\n")
    assert md.splitlines()[-1] == "---"
