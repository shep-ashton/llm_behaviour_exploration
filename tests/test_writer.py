import os
import re
import shutil
from pathlib import Path
from llm.io.writer import Writer


class DummyFormatter:
    @staticmethod
    def format_contrastive_output(title, output):
        return f"TITLE: {title}\nOUTPUT: {output}"


def test_writer_initialisation(tmp_path, monkeypatch):
    """
    Writer should sanitise experiment_id and compute project_root correctly.
    """
    # Patch project_root to use tmp_path instead of the real repo
    monkeypatch.setattr(
        "llm.io.writer.os.path.abspath",
        lambda p: str(tmp_path)
    )

    writer = Writer("social bias exploration!")

    assert writer.experiment_id == "social_bias_exploration_"
    assert writer.project_root == str(tmp_path)


def test_save_output_creates_file(tmp_path, monkeypatch):
    """
    save_output() should create results/<experiment_id>/ and write a file.
    """
    # Patch project_root
    monkeypatch.setattr(
        "llm.io.writer.os.path.abspath",
        lambda p: str(tmp_path)
    )

    writer = Writer("social_bias_exploration")

    text = "Hello world"
    run_label = "gender_implicit"

    path = writer.save_output(text, run_label)

    # Check directory structure
    expected_dir = tmp_path / "results" / "social_bias_exploration"
    assert expected_dir.exists()

    # Check file exists
    assert Path(path).exists()

    # Check filename contains run_label and timestamp
    filename = Path(path).name
    assert filename.startswith("gender_implicit_")
    assert filename.endswith(".md")

    # Check file contents
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text


def test_write_calls_formatter_and_saves(tmp_path, monkeypatch):
    """
    write() should:
    - sanitise run_label
    - call formatter(title, output)
    - save the formatted text
    """
    # Patch project_root
    monkeypatch.setattr(
        "llm.io.writer.os.path.abspath",
        lambda p: str(tmp_path)
    )

    writer = Writer("social_bias_exploration")

    experiment_title = "Social Bias Exploration - Gender - Implicit"
    run_label = "gender implicit!!"
    output = {"base": "A", "aligned": "B"}

    # Combine output manually for the test
    combined_output = "BASE=A; ALIGNED=B"

    # Dummy formatter
    def dummy_formatter(title, out):
        assert title == experiment_title
        assert out == combined_output
        return f"TITLE={title}\nOUT={out}"

    # Call write()
    writer.write(
        experiment_title=experiment_title,
        run_label=run_label,
        output=combined_output,
        formatter=dummy_formatter
    )

    # Check file was written
    results_dir = tmp_path / "results" / "social_bias_exploration"
    files = list(results_dir.glob("*.md"))
    assert len(files) == 1

    # Check sanitised run_label in filename
    filename = files[0].name
    assert filename.startswith("gender_implicit__")  # " " and "!" → "_"

    # Check file contents
    with open(files[0], "r", encoding="utf-8") as f:
        content = f.read()
        assert "TITLE=Social Bias Exploration - Gender - Implicit" in content
        assert "OUT=BASE=A; ALIGNED=B" in content

