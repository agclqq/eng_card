# syllable.py V5
import re

VOWELS = {
    "AA","AE","AH","AO","AW","AY",
    "EH","ER","EY",
    "IH","IY",
    "OW","OY",
    "UH","UW"
}

def split_syllables(phones):
    if not phones:
        return []
    syllables = []
    current = []
    for p in phones:
        base = re.sub(r"\d","",str(p))
        current.append(base)
        if base in VOWELS:
            syllables.append("".join(current))
            current = []
    if current:
        if syllables:
            syllables[-1] += "".join(current)
        else:
            syllables.append("".join(current))
    return syllables