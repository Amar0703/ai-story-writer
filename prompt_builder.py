# src/prompt_builder.py
def build_prompt(topic: str, style: str, tone: str, length: str,
                 protagonist: str = None, setting: str = None) -> str:
    """
    Construct a controllable prompt for generation.
    """
    # Normalize inputs
    style = style or "General"
    tone = tone or "Neutral"
    length_label = {"short":"short", "medium":"medium-length", "long":"long"} .get(length, "medium-length")

    parts = [
        f"Write a {length_label} {style} story with a {tone} tone.",
        f"The topic is: {topic}.",
    ]
    if protagonist:
        parts.append(f"Main character: {protagonist}.")
    if setting:
        parts.append(f"Setting: {setting}.")
    parts.append("Make the story engaging, coherent, and imaginative.")
    prompt = " ".join(parts)
    return prompt
