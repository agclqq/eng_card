import re

ARPABET_TO_IPA = {
    # 短元音（无论是否重读，不加 ː）
    "AE": "æ", "EH": "e", "IH": "ɪ", "UH": "ʊ",
    # 双元音（固有长度，不加 ː）
    "AW": "aʊ", "AY": "aɪ", "EY": "eɪ", "OW": "oʊ", "OY": "ɔɪ",
    # r 控制元音（已移入 _LONG_MONOPHTHONGS 做重音感知）
    # 辅音
    "B": "b", "CH": "tʃ", "D": "d", "DH": "ð", "F": "f", "G": "g",
    "HH": "h", "JH": "dʒ", "K": "k", "L": "l", "M": "m", "N": "n",
    "NG": "ŋ", "P": "p", "R": "r", "S": "s", "SH": "ʃ", "T": "t",
    "TH": "θ", "V": "v", "W": "w", "Y": "j", "Z": "z", "ZH": "ʒ",
}

# 长单元音：重读(1/2)带 ː，非重读(0)不带 ː
_LONG_MONOPHTHONGS = {
    "IY": ("i", "iː"),   # i / iː
    "UW": ("u", "uː"),   # u / uː
    "AA": ("ɑ", "ɑː"),   # ɑ / ɑː
    "AO": ("ɔ", "ɔː"),   # ɔ / ɔː
    "AH": ("ə", "ʌ"),   # ə(schwa) / ʌ
    "ER": ("ər", "ɜːr"), # ər / ɜːr  (r-controlled)
}

def arpabet_to_ipa(phone):
    s = str(phone)
    base = re.sub(r"\d", "", s)
    # 长单元音：重音感知
    if base in _LONG_MONOPHTHONGS:
        unstressed, stressed = _LONG_MONOPHTHONGS[base]
        return stressed if not s.endswith("0") else unstressed
    return ARPABET_TO_IPA.get(base, base.lower())


# 元音基名集合（用于判断音素是否为元音）
_VOWEL_BASES = {"AA", "AE", "AH", "AO", "AW", "AY",
               "EH", "ER", "EY", "IH", "IY",
               "OW", "OY", "UH", "UW"}


def phones_to_full_ipa(phones, optional_indices=None):
    """将 CMU 音素列表转换为带重音标记的完整 IPA 字符串。

    optional_indices: 可选音素的索引集合（在输出中用括号包裹）
    重音标记 ˈ/ˌ 放在重读元音所在音节的声母辅音前。
    """
    if optional_indices is None:
        optional_indices = set()

    # 构建音素信息列表
    toks = []
    for i, p in enumerate(phones):
        base = re.sub(r"\d", "", p)
        stress = p[-1] if p[-1:].isdigit() else None
        toks.append({
            "ipa": arpabet_to_ipa(p),
            "stress": stress,
            "is_vowel": base in _VOWEL_BASES,
            "is_optional": i in optional_indices,
        })

    # 为主重音元音找到声母辅音起始位置，在其前面插入重音标记
    # 注：英文教学中通常只标注主重音 ˈ，不标次重音 ˌ
    for i, tok in enumerate(toks):
        if tok["is_vowel"] and tok["stress"] == "1":
            # 主重音：回到前一个元音之前的所有辅音（完整声母）
            onset = i
            for j in range(i - 1, -1, -1):
                if not toks[j]["is_vowel"]:
                    onset = j
                else:
                    break
            toks[onset].setdefault("pre", "")
            toks[onset]["pre"] = "ˈ" + toks[onset]["pre"]

    # 自动检测可选 schwa：AH0 + 音节辅音(L/N/M) 且其后无元音
    _SYLLABIC = {"L", "N", "M"}
    for i in range(len(toks)):
        if toks[i]["is_optional"]:
            continue
        base_i = re.sub(r"\d", "", phones[i])
        if base_i == "AH" and phones[i].endswith("0") and i + 1 < len(toks):
            next_base = re.sub(r"\d", "", phones[i + 1])
            if next_base in _SYLLABIC:
                has_vowel_after = any(toks[j]["is_vowel"] for j in range(i + 2, len(toks)))
                if not has_vowel_after:
                    toks[i]["is_optional"] = True

    # 拼接结果
    parts = []
    for tok in toks:
        if tok.get("pre"):
            parts.append(tok["pre"])
        s = tok["ipa"]
        if tok["is_optional"]:
            s = f"({s})"
        parts.append(s)

    return "/" + "".join(parts) + "/"