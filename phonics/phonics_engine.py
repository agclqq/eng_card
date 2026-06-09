# phonics_engine.py
from .phonics_rules import PATTERNS

# 按长度降序匹配
PATTERNS = sorted(PATTERNS, key=len, reverse=True)

def split_phonics(word):
    """
    贪婪匹配 phonics patterns
    """
    result = []
    i = 0
    while i < len(word):
        matched = False
        for p in PATTERNS:
            if word.startswith(p, i):
                result.append(p)
                i += len(p)
                matched = True
                break
        if not matched:
            result.append(word[i])
            i += 1
    return result