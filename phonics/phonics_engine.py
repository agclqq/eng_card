# phonics_engine.py V5
from .phonics_rules import PATTERNS, CLUSTERS, MAGIC_E

PATTERNS = sorted(PATTERNS, key=len, reverse=True)

def split_phonics(word):
    """拆分字母/组合"""
    result = []
    i = 0
    word = word.lower()
    while i < len(word):
        matched = False
        for p in PATTERNS:
            if word.startswith(p, i):
                result.append(p)
                i += len(p)
                matched = True
                break
        if not matched:
            # cluster 优先
            for c in CLUSTERS:
                if word.startswith(c, i):
                    result.append(c)
                    i += len(c)
                    matched = True
                    break
        if not matched:
            result.append(word[i])
            i += 1
    return result