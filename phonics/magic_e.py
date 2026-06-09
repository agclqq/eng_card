VOWELS = {
    "a",
    "e",
    "i",
    "o",
    "u"
}


def is_magic_e(word):

    if len(word) < 3:
        return False

    if not word.endswith("e"):
        return False

    if word[-2] in VOWELS:
        return False

    if word[-3] not in VOWELS:
        return False

    return True