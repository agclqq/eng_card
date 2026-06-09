import re

from .arpabet import arpabet_to_ipa


def phoneme_to_ipa(phone):

    return arpabet_to_ipa(phone)


def phones_to_ipa_list(phones):

    result = []

    for p in phones:

        result.append(
            phoneme_to_ipa(p)
        )

    return result