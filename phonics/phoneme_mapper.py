from .arpabet import arpabet_to_ipa

def phoneme_to_ipa(phoneme):
    """
    支持 string 或 list
    """
    if isinstance(phoneme, list):
        return "".join(arpabet_to_ipa(p) for p in phoneme)
    elif phoneme:
        return arpabet_to_ipa(phoneme)
    else:
        return ""