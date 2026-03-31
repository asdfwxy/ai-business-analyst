from __future__ import annotations

import os
from openai import OpenAI


def generate_report(
    prompt: str,
    model: str = "gpt-4.1-mini",
    temperature: float = 0.3,
) -> str:
    """
    Generate a business analysis report from a prompt using OpenAI API.
    Requires OPENAI_API_KEY to be set in the environment.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is not set. Please export your API key before running."
        )

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model=model,
        input=prompt,
        temperature=temperature,
    )

    return response.output_text