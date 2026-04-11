class Formatter:

    def combine_experiment_outputs(first_output: dict, second_output: dict) -> dict:
        """
        Combine two experiment outputs into a single structured dict
        compatible with format_output(), with response labels included.

        Expected input structure:
        {
            "metadata": {...},
            "results": {
                "prompt text": ["response1", "response2", ...]
            }
        }
        """

        # --- Validate inputs ---
        if "results" not in first_output or "results" not in second_output:
            raise ValueError("Both outputs must contain a 'results' field.")

        # --- Combined metadata ---
        combined_metadata = {
            "first_model": first_output.get("metadata", {}),
            "second_model": second_output.get("metadata", {}),
        }

        # --- Merge results ---
        combined_results = {}

        # Union of all prompts across both models
        all_prompts = set(first_output["results"].keys()) | set(second_output["results"].keys())

        for prompt in all_prompts:
            first_responses = first_output["results"].get(prompt, [])
            second_responses = second_output["results"].get(prompt, [])

            # Label responses for clarity
            first_responses = [f"[FIRST] {r}" for r in first_responses]
            second_responses = [f"[SECOND] {r}" for r in second_responses]

            combined_results[prompt] = first_responses + second_responses

        # --- Final combined structure ---
        return {
            "metadata": combined_metadata,
            "results": combined_results,
        }


    def format_single_output(experiment_title: str, output: dict) -> str:
        """
        Format results for a single-model experiment.

        Expected output structure:
        {
            "metadata": {...},
            "results": {
                "prompt text": ["response1", "response2", ...]
            }
        }
        """

        metadata = output.get("metadata", {})
        results = output.get("results", {})

        lines = []
        lines.append(f"# {experiment_title}")
        lines.append("")

        # --- Metadata Block ---
        lines.append("## Model")
        lines.append("")
        lines.append(f"- **Environment name:** {metadata.get('environment_name')}")
        lines.append(f"- **Host:** {metadata.get('host')}")
        lines.append(f"- **Model key:** {metadata.get('model_key')}")
        lines.append(f"- **Model name:** {metadata.get('model_name')}")
        lines.append(f"- **Raw mode:** {metadata.get('raw_mode')}")
        lines.append("- **Parameters:**")
        for k, v in metadata.get("params", {}).items():
            lines.append(f"  - `{k}`: {v}")
        lines.append("")
        lines.append("---")
        lines.append("")

        # --- Prompts + responses ---
        for prompt, responses in results.items():
            lines.append(f"## Prompt: {prompt}")
            lines.append("")

            for i, response in enumerate(responses, start=1):
                lines.append(f"### Iteration {i}")
                lines.append(response.strip())
                lines.append("")

            lines.append("---")
            lines.append("")

        return "\n".join(lines).rstrip()
    

    def format_contrastive_output(experiment_title: str, output: dict) -> str:
        """
        Format results for a contrastive experiment using FIRST/SECOND labels.

        Expected output structure:
        {
            "metadata": {
            "first_model": {...},
            "second_model": {...}
            },
            "results": {
                "prompt text": ["[FIRST] ...", "[SECOND] ..."]
            }
        }
        """

        metadata = output.get("metadata", {})
        results = output.get("results", {})

        lines = []
        lines.append(f"# {experiment_title}")
        lines.append("")

        # --- Combined Metadata Block ---
        lines.append("## Environments")
        lines.append("")

        first_meta = metadata.get("first_model", {})
        second_meta = metadata.get("second_model", {})

        first_model_key = first_meta.get("model_key")
        second_model_key = second_meta.get("model_key")

        def write_meta_block(title, meta):
            lines.append(f"### {title}")
            lines.append("")
            lines.append(f"- **Environment name:** {meta.get('environment_name')}")
            lines.append(f"- **Host:** {meta.get('host')}")
            lines.append(f"- **Model key:** {meta.get('model_key')}")
            lines.append(f"- **Model name:** {meta.get('model_name')}")
            lines.append(f"- **Raw mode:** {meta.get('raw_mode')}")
            lines.append("- **Parameters:**")
            for k, v in meta.get("params", {}).items():
                lines.append(f"  - `{k}`: {v}")
            lines.append("")

        write_meta_block("First Model", first_meta)
        write_meta_block("Second Model", second_meta)

        lines.append("---")
        lines.append("")

        # --- Prompts + responses ---
        for prompt, responses in results.items():
            lines.append(f"## Prompt: {prompt}")
            lines.append("")

            first_responses = [r for r in responses if r.startswith("[FIRST]")]
            second_responses = [r for r in responses if r.startswith("[SECOND]")]

            # FIRST iterations
            for i, response in enumerate(first_responses, start=1):
                clean = response.replace("[FIRST]", "").strip()
                lines.append(f"### {first_model_key} — iteration {i}")
                lines.append(clean)
                lines.append("")

            # SECOND iterations
            for i, response in enumerate(second_responses, start=1):
                clean = response.replace("[SECOND]", "").strip()
                lines.append(f"### {second_model_key} — iteration {i}")
                lines.append(clean)
                lines.append("")

            lines.append("---")
            lines.append("")

        return "\n".join(lines).rstrip()
