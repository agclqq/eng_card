# aligner.py
from .phonics_engine import split_phonics
from .phonics_rules import SILENT_PATTERNS

def _apply_silent_rules(graphemes):
    result = []
    rules = []
    i = 0

    while i < len(graphemes):
        # check 2-letter silent pattern
        if i < len(graphemes) - 1:
            pair = graphemes[i] + graphemes[i + 1]
            if pair in SILENT_PATTERNS:
                cfg = SILENT_PATTERNS[pair]
                rules.append(cfg["rule"])
                silent_idx = cfg["silent_index"]
                result.append({
                    "grapheme": graphemes[i],
                    "phoneme": "" if silent_idx == 0 else "",
                    "silent": silent_idx == 0
                })
                result.append({
                    "grapheme": graphemes[i + 1],
                    "phoneme": "" if silent_idx == 1 else "",
                    "silent": silent_idx == 1
                })
                i += 2
                continue

        # 默认非 silent
        result.append({
            "grapheme": graphemes[i],
            "phoneme": "",
            "silent": False
        })
        i += 1

    return result, rules

def align_word(word, phones):
    graphemes = split_phonics(word.lower())
    graphemes, rules = _apply_silent_rules(graphemes)

    result = []
    p_idx = 0

    for g in graphemes:
        if g["silent"]:
            result.append(g)
            continue

        # 特殊 multi-phoneme mapping
        if g["grapheme"] in ["ng", "nk"]:
            n = 2 if g["grapheme"] == "nk" and p_idx+1 < len(phones) else 1
            result.append({
                "grapheme": g["grapheme"],
                "phoneme": phones[p_idx:p_idx+n],
                "silent": False
            })
            p_idx += n
            continue

        # normal
        if p_idx >= len(phones):
            # 允许剩余 phonemes unmatched
            result.append({
                "grapheme": g["grapheme"],
                "phoneme": "",
                "silent": False
            })
        else:
            result.append({
                "grapheme": g["grapheme"],
                "phoneme": phones[p_idx],
                "silent": False
            })
            p_idx += 1

    return {"segments": result, "rules": rules}