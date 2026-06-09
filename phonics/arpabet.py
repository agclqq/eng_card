import re

ARPABET_TO_IPA = {
    "AA": "ɑ",
    "AE": "æ",
    "AH": "ʌ",
    "AO": "ɔ",
    "AW": "aʊ",
    "AY": "aɪ",

    "EH": "e",
    "ER": "ər",
    "EY": "eɪ",

    "IH": "ɪ",
    "IY": "iː",

    "OW": "oʊ",
    "OY": "ɔɪ",

    "UH": "ʊ",
    "UW": "uː",

    "B": "b",
    "CH": "tʃ",
    "D": "d",
    "DH": "ð",
    "F": "f",
    "G": "g",
    "HH": "h",
    "JH": "dʒ",
    "K": "k",
    "L": "l",
    "M": "m",
    "N": "n",
    "NG": "ŋ",
    "P": "p",
    "R": "r",
    "S": "s",
    "SH": "ʃ",
    "T": "t",
    "TH": "θ",
    "V": "v",
    "W": "w",
    "Y": "j",
    "Z": "z",
    "ZH": "ʒ"
}

def arpabet_to_ipa(phone):
    base = re.sub(r"\d", "", phone)
    return ARPABET_TO_IPA.get(base, base.lower())

def phones_to_ipa(phones):
    return "".join(
        arpabet_to_ipa(p)
        for p in phones
    )

def phone_stress(phone):

    m = re.search(
        r'(\d)',
        phone
    )

    if not m:
        return 0

    return int(m.group(1))