import pronouncing

def get_syllable_count(phones):

    phone_str = " ".join(phones)

    return pronouncing.syllable_count(
        phone_str
    )
