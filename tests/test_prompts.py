import pytest
from unittest.mock import patch, MagicMock

from llm.config.prompts import Prompts


# ---------------------------------------------------------
# Successful load
# ---------------------------------------------------------

def test_prompts_load_success():
    fake_module = MagicMock()

    # Patch importlib.import_module so it returns our fake module
    with patch("llm.config.prompts.importlib.import_module", return_value=fake_module) as mock_import:
        module = Prompts.load("experiment02")

        # Correct module returned
        assert module is fake_module

        # Correct import path used
        mock_import.assert_called_once_with("llm.config.prompts.experiment02")


# ---------------------------------------------------------
# Missing module
# ---------------------------------------------------------

def test_prompts_load_missing_module():
    # Patch importlib.import_module to raise ModuleNotFoundError
    with patch("llm.config.prompts.importlib.import_module", side_effect=ModuleNotFoundError):
        with pytest.raises(ModuleNotFoundError):
            Prompts.load("does_not_exist")


# ---------------------------------------------------------
# Ensures notebook_name is passed through unchanged
# ---------------------------------------------------------

def test_prompts_load_uses_exact_notebook_name():
    fake_module = MagicMock()

    with patch("llm.config.prompts.importlib.import_module", return_value=fake_module) as mock_import:
        Prompts.load("my_custom_notebook")

        mock_import.assert_called_once_with("llm.config.prompts.my_custom_notebook")
