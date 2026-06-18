# phonics_rules.py V6
# 长度降序规则，保证优先匹配长组合

PATTERNS = [
    # 4-letter
    "eigh",

    # 3-letter
    "igh", "tch", "dge",

    # 2-letter digraphs & vowel patterns
    "sh", "ch", "th", "ph", "wh",
    "ng", "nk", "ai", "ay", "ee", "ea",
    "oa", "ow", "oo", "oi", "oy",
    "ar", "or", "er", "ir", "ur",
    "au", "aw", "ou",

    # 2-letter silent patterns
    "kn", "wr", "gn", "mb",
]

# clusters 常用发音组合
CLUSTERS = [
    "bl","br","cl","cr","dr","fl","fr","gl","gr",
    "pl","pr","tr","tw","sl","sm","sn","sp","st","sw","sk"
]

# magic E endings
MAGIC_E = ["ake", "ame", "ime", "ide", "oke", "ute", "ate", "ite", "ote"]