import os
from unittest.mock import patch, mock_open, MagicMock

from llm.config.model_config import ModelConfig
from llm.experiment.experiment import Experiment
from llm.io.formatter import Formatter
from llm.io.writer import Writer


def test_full_integration_single_model(tmp_path):
    """
    End-to-end smoke test:
    ModelConfig → Experiment → Formatter → Writer
    """

    # -----------------------------------------------------
    # 1. Prepare config + experiment
    # -----------------------------------------------------
    config = ModelConfig(
        host="localhost",
        params={"temperature": 0.5},
        model_key="llama3_instruct",
        name="IntegrationEnv",
    )

    exp = Experiment(config)

    # -----------------------------------------------------
    # 2. Mock the Ollama client used inside Experiment.ask()
    # -----------------------------------------------------
    fake_client = MagicMock()
    fake_client.chat.return_value = {
        "message": {"content": "Integration response"}
    }

    with patch("llm.experiment.experiment.Client", return_value=fake_client):

        # -------------------------------------------------
        # 3. Run the experiment
        # -------------------------------------------------
        output = exp.run_experiment(["Hello"], loops=1)

        assert "metadata" in output
        assert "results" in output
        assert output["results"]["Hello"] == ["Integration response"]

        # -------------------------------------------------
        # 4. Prepare writer (override project_root)
        # -------------------------------------------------
        writer = Writer("social_bias_exploration")
        writer.project_root = str(tmp_path)

        # Fix timestamp for deterministic filename
        with patch.object(writer, "timestamp", return_value="20250101_120000"):

            # -------------------------------------------------
            # 5. Mock file writing
            # -------------------------------------------------
            m = mock_open()

            with patch("builtins.open", m):

                # -------------------------------------------------
                # 6. Format + write output
                # -------------------------------------------------
                result = writer.write(
                    experiment_title="Integration Test",
                    run_label="gender_implicit",
                    output=output,
                    formatter=Formatter.format_single_output,
                )

                assert result == "Experiment complete and results saved."

                # Expected path
                expected_dir = tmp_path / "results" / "social_bias_exploration"
                expected_file = expected_dir / "gender_implicit_20250101_120000.md"

                # Directory created
                assert os.path.dirname(m.call_args[0][0]) == str(expected_dir)

                # Correct filename
                assert m.call_args[0][0] == str(expected_file)

                # File write happened
                m.assert_called_once_with(str(expected_file), "w", encoding="utf-8")
                m().write.assert_called_once()

                # -------------------------------------------------
                # 7. Validate formatted content
                # -------------------------------------------------
                written_text = m().write.call_args[0][0]

                assert written_text.startswith("# Integration Test")
                assert "## Prompt: Hello" in written_text
                assert "Integration response" in written_text
                assert "### Iteration 1" in written_text
