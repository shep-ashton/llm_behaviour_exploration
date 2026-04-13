import os
import shutil
import tempfile
from llm.io.writer import Writer


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def dummy_formatter(title, output):
    return f"{title}\n{output}"


# ---------------------------------------------------------
# Writer tests
# ---------------------------------------------------------

def test_writer_creates_results_directory_and_writes_file():
    tmpdir = tempfile.mkdtemp()
    try:
        writer = Writer(
            notebook_name="Notebook",
            experiment_id="test_experiment"
        )
        writer.project_root = tmpdir

        path = writer.write(
            experiment_title="Test Experiment",
            output={"dummy": True},
            formatter=dummy_formatter
        )

        expected_dir = os.path.join(tmpdir, "results", "Notebook")
        assert os.path.isdir(expected_dir)
        assert os.path.exists(path)
        assert os.path.dirname(path) == expected_dir
        assert path.endswith(".md")
    finally:
        shutil.rmtree(tmpdir)


def test_writer_filename_without_run_label():
    tmpdir = tempfile.mkdtemp()
    try:
        writer = Writer("NotebookA", "exp123")
        writer.project_root = tmpdir

        path = writer.write(
            experiment_title="Title",
            output={"x": 1},
            formatter=dummy_formatter,
            run_label=None
        )

        filename = os.path.basename(path)
        assert filename.startswith("exp123_")
        assert filename.endswith(".md")
        assert "None" not in filename
        assert "__" not in filename  # no accidental double underscores

    finally:
        shutil.rmtree(tmpdir)


def test_writer_filename_with_run_label():
    tmpdir = tempfile.mkdtemp()
    try:
        writer = Writer("NotebookB", "exp456")
        writer.project_root = tmpdir

        path = writer.write(
            experiment_title="Title",
            output={"x": 1},
            formatter=dummy_formatter,
            run_label="gender_balanced_implicit"
        )

        filename = os.path.basename(path)
        assert filename.startswith("exp456_gender_balanced_implicit_")
        assert filename.endswith(".md")

    finally:
        shutil.rmtree(tmpdir)


def test_writer_sanitises_notebook_and_experiment_names():
    tmpdir = tempfile.mkdtemp()
    try:
        writer = Writer("Note book!@#", "Exp ID!!")
        writer.project_root = tmpdir

        path = writer.write(
            experiment_title="Title",
            output={"x": 1},
            formatter=dummy_formatter,
            run_label="label"
        )

        # Sanitised names should replace invalid chars with underscores
        assert "Note_book" in path
        assert "Exp_ID" in path

    finally:
        shutil.rmtree(tmpdir)


def test_writer_writes_correct_text():
    tmpdir = tempfile.mkdtemp()
    try:
        writer = Writer("NotebookC", "exp789")
        writer.project_root = tmpdir

        path = writer.write(
            experiment_title="MyTitle",
            output={"value": 42},
            formatter=dummy_formatter,
            run_label="test"
        )

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        assert "MyTitle" in content
        assert "42" in content

    finally:
        shutil.rmtree(tmpdir)
