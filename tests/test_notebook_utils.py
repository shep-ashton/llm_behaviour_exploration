import os
from llm.utils.notebook import derive_experiment_metadata

def test_derive_experiment_metadata():
    # Simulate a real notebook path
    fake_path = os.path.join(
        "/home/user/repo/notebooks/social_bias_exploration",
        "01_gender.ipynb"
    )

    experiment_id, domain = derive_experiment_metadata(fake_path)

    assert experiment_id == "social_bias_exploration"
    assert domain == "gender"
