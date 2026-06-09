# phoneme_mapper.py
from .arpabet import arpabet_to_ipa

def phoneme_to_ipa(phoneme):
    if isinstance(phoneme, list):
        return "".join([arpabet_to_ipa(p) for p in phoneme])
    elif phoneme:
        return arpabet_to_ipa(phoneme)
    else:
        return ""