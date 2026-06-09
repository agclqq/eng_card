from .phonics_rules import PATTERNS

PATTERNS = sorted(
    PATTERNS,
    key=len,
    reverse=True
)

def split_phonics(word):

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
