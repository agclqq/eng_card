# aligner.py V8
from functools import lru_cache
import re
from .phonics_engine import split_phonics
from .g2p_rules import G2P

def _strip_stress(p):
    return re.sub(r"\d","",p)

def _post_process(segments):
    """后处理：标记可选音素"""
    _VOWELS = {"IH", "IY", "EH", "AE", "AH", "AA", "AO", "UW", "UH", "ER"}
    _SYLLABIC = {"L", "N", "M"}

    def _no_vowel_after(seg_idx):
        """从 seg_idx 之后是否还有元音段"""
        for j in range(seg_idx + 1, len(segments)):
            if segments[j].get("silent"):
                continue
            jph = segments[j]["phoneme"]
            if isinstance(jph, list) and jph:
                base = re.sub(r"\d", "", jph[0])
                if base in _VOWELS:
                    return False
        return True

    n = len(segments)
    for i, seg in enumerate(segments):
        if seg.get("silent"):
            continue
        ph = seg["phoneme"]
        if not isinstance(ph, list) or not ph:
            continue

        # 情况 1：单音素 AH0 段 — 后跟音节辅音且无元音
        if len(ph) == 1 and ph[0] == "AH0":
            next_is_syllabic = False
            for j in range(i + 1, n):
                if segments[j].get("silent"):
                    continue
                jph = segments[j]["phoneme"]
                if isinstance(jph, list) and jph:
                    base = re.sub(r"\d", "", jph[0])
                    if base in _VOWELS:
                        break
                    if base in _SYLLABIC and not next_is_syllabic:
                        next_is_syllabic = True
                    else:
                        break
            if next_is_syllabic and _no_vowel_after(i):
                seg["optional"] = True

        # 情况 2：多音素段，首个 AH0 + 音节辅音（如 l→[AH0,L]）
        elif len(ph) >= 2 and ph[0] == "AH0":
            base2 = re.sub(r"\d", "", ph[1])
            if base2 in _SYLLABIC and _no_vowel_after(i):
                seg["optional"] = True
                seg["optional_prefix"] = 1   # 前 1 个音素可选

        # 情况 3：多音素段中间的 AH0 + 音节辅音（如 cl→[K,AH0,L]）
        elif not seg.get("optional") and len(ph) >= 3:
            for k in range(1, len(ph)):
                if ph[k] == "AH0" and k + 1 < len(ph):
                    base_next = re.sub(r"\d", "", ph[k + 1])
                    if base_next in _SYLLABIC and _no_vowel_after(i):
                        seg["optional"] = True
                        seg["optional_phoneme_at"] = k
                        break

    return segments

def align_word(word, phones):
    graphemes = split_phonics(word.lower())
    stripped = [_strip_stress(p) for p in phones]

    @lru_cache(None)
    def dfs(gi, pi):
        if gi == len(graphemes) and pi == len(stripped):
            return []
        if gi >= len(graphemes):
            return None

        g = graphemes[gi]
        candidates = G2P.get(g, [[g.upper()]])
        for cand in candidates:
            n = len(cand)
            if pi + n <= len(stripped) and stripped[pi:pi+n] == cand:
                tail = dfs(gi+1, pi+n)
                if tail is not None:
                    silent = (n == 0)  # 零音素 = 静音字母
                    return [{
                        "grapheme": g,
                        "phoneme": phones[pi:pi+n],
                        "silent": silent
                    }] + tail
        return None

    result = dfs(0, 0)
    if result is None:
        return None
    result = _post_process(result)
    return {"segments": result, "rules": []}
