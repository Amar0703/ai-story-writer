# src/coherence_checker.py
from sentence_transformers import SentenceTransformer, util

_model = None

def _load_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def coherence_score(story_text: str) -> float:
    """
    Rough coherence check by averaging cosine similarity between consecutive sentences.
    Score in [0,1] — higher is more coherent.
    """
    import re
    sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', story_text) if s.strip()]
    if len(sents) < 2:
        return 1.0
    model = _load_model()
    embeddings = model.encode(sents, convert_to_tensor=True)
    sims = []
    for i in range(len(sents)-1):
        sims.append(util.cos_sim(embeddings[i], embeddings[i+1]).item())
    return float(sum(sims)/len(sims))
