import re
from typing import List

_non_alnum_splitter = re.compile(r"[^0-9A-Za-zÀ-ÖØ-öø-ÿ]+")


def tokenize(sentence: str) -> List[str]:
    if not isinstance(sentence, str):
        return []
    s = sentence.lower()
    s = s.replace("'", " ").replace("’", " ").replace("-", " ").replace("–", " ").replace("—", " ")
    tokens = [t for t in _non_alnum_splitter.split(s) if t]
    return tokens
