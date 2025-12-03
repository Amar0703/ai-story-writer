# src/polish_story.py
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

# a simple T5 paraphrase approach
PARAPHRASE_MODEL = "Vamsi/T5_Paraphrase_Paws"  # works with "paraphrase: " prefix

def paraphrase_text(text: str, num_return_sequences: int = 1, max_length: int = 256):
    model = AutoModelForSeq2SeqLM.from_pretrained(PARAPHRASE_MODEL)
    tokenizer = AutoTokenizer.from_pretrained(PARAPHRASE_MODEL)
    input_text = "paraphrase: " + text
    inputs = tokenizer.encode(input_text, return_tensors="pt", max_length=512, truncation=True)
    outputs = model.generate(
        inputs,
        max_length=max_length,
        num_return_sequences=num_return_sequences,
        do_sample=True,
        top_k=50,
        top_p=0.95,
        temperature=0.9
    )
    results = [tokenizer.decode(o, skip_special_tokens=True, clean_up_tokenization_spaces=True) for o in outputs]
    # return first paraphrase (or original if result empty)
    return results[0] if results else text
