import os


def derive_experiment_metadata(notebook_path: str):
    """
    Given a full notebook path like:
        /home/mark/repo/notebooks/social_bias_exploration/01_gender.ipynb

    Return:
        experiment_id = "social_bias_exploration"
        domain        = "gender"
    """
    # Normalize path
    notebook_path = os.path.abspath(notebook_path)

    # Directory containing the notebook
    notebook_dir = os.path.dirname(notebook_path)

    # The experiment_id is the parent directory name
    experiment_id = os.path.basename(notebook_dir)

    # The notebook filename (e.g., "01_gender.ipynb")
    filename = os.path.basename(notebook_path)

    # Strip extension
    stem, _ = os.path.splitext(filename)

    # Domain is everything after the first underscore
    # "01_gender" → ["01", "gender"] → "gender"
    if "_" in stem:
        domain = stem.split("_", 1)[1]
    else:
        domain = stem  # fallback: no prefix

    return experiment_id, domain