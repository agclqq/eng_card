from .phonics_engine import split_phonics


def align_word(
        word,
        phones):

    graphemes = split_phonics(
        word.lower()
    )

    if len(graphemes) == len(phones):

        result = []

        for g, p in zip(
                graphemes,
                phones):

            result.append({
                "grapheme": g,
                "phoneme": p
            })

        return result

    return None