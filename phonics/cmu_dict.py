# cmu_dict.py
import cmudict

CMU = cmudict.dict()

def get_phones(word):
    word = word.lower()
    if word not in CMU:
        return None
    # 返回第一个发音
    return CMU[word][0]

def get_word_data(word):
    phones = get_phones(word)
    if not phones:
        return None
    return {"word": word, "phones": phones}