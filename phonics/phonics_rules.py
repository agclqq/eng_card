# phonics_rules.py
# V3.5 小学自然拼读核心规则
# 按长度降序匹配，保证优先匹配长组合

PATTERNS = [
    # 4-letter
    "eigh",

    # 3-letter
    "igh", "tch", "dge",

    # 2-letter
    "sh", "ch", "th", "ph", "wh",
    "ng", "nk", "ai", "ay", "ee", "ea",
    "oa", "ow", "oo", "oi", "oy",
    "ar", "or", "er", "ir", "ur",
    "au", "aw", "ou"
]

# silent letters
SILENT_PATTERNS = {
    "kn": {"silent_index": 0, "rule": "silent k"},
    "gn": {"silent_index": 0, "rule": "silent g"},
    "mb": {"silent_index": 1, "rule": "silent b"},
    "wr": {"silent_index": 0, "rule": "silent w"},
    "ps": {"silent_index": 0, "rule": "silent p"}
}