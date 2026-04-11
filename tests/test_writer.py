import os
from unittest.mock import MagicMock, mock_open, patch

from llm.io.writer import Writer


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def fixed_timestamp():
    return "20250101_120000"


# ---------------------------------------------------------
# Writer.__init__
# ---------------------------------------------------------

def test_writer_sanitises_names():
    w = Writer("My Notebook!*", "Exp#1")

    assert w.notebook_name == "My_Notebook__"
    assert w.experiment_id == "Exp_1"


# ---------------------------------------------------------
# save_output
# ---------------------------------------------------------

def test_save_output_creates_directory_and_writes_file(tmp_path):
    writer = Writer("Notebook", "Exp1")
    writer.project_root = str(tmp_path)

    m = mock_open()

    with patch.object(writer, "timestamp", return_value=fixed_timestamp()), \
         patch("os.makedirs") as mock_makedirs, \
         patch("builtins.open", m):

        path = writer.save_output("Hello world")

        expected_dir = tmp_path / "data" / "Notebook"
        expected_file = expected_dir / "Exp1_20250101_120000.md"

        mock_makedirs.assert_called_once_with(str(expected_dir), exist_ok=True)
        m.assert_called_once_with(str(expected_file), "w", encoding="utf-8")
        m().write.assert_called_once_with("Hello world")

        assert path == str(expected_file)


# ---------------------------------------------------------
# write()
# ---------------------------------------------------------

def test_write_calls_formatter_and_save_output(tmp_path):
    writer = Writer("Notebook", "Exp1")
    writer.project_root = str(tmp_path)

    # Fake formatter
    formatter = MagicMock(return_value="FORMATTED_TEXT")

    with patch.object(writer, "save_output", return_value="PATH") as mock_save:
        result = writer.write("Title", {"a": 1}, formatter)

        # Formatter called correctly
        formatter.assert_called_once_with("Title", {"a": 1})

        # save_output called with formatter output
        mock_save.assert_called_once_with("FORMATTED_TEXT")

        # write() returns save_output result
        assert result == "PATH"
