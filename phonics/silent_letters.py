# silent_letters.py V5
# 常见 silent patterns
SILENT_PATTERNS = {
    # knife, know
    "kn": {"silent_index": 0, "rule": "silent_k"},
    # write, wrong
    "wr": {"silent_index": 0, "rule": "silent_w"},
    # lamb, comb
    "mb": {"silent_index": 1, "rule": "silent_b"},
    # gnome
    "gn": {"silent_index": 0, "rule": "silent_g"},
    # psychology
    "ps": {"silent_index": 0, "rule": "silent_p"}
}