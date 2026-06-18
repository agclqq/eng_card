import cmudict
CMU = cmudict.dict()

# 指定某些单词的首选发音索引（CMU 可能返回多个变体）
# 值可以是整数索引，也可以是自定义音素列表（用于辅音省略等场景）
_PRON_OVERRIDE = {
    "close": 1,       # 动词 /kloʊz/ (Z) 而非形容词 /kloʊs/ (S)
    "friday": 1,     # /-deɪ/ (EY2) 而非 /-di/ (IY0)
    "tuesday": 1,    # /-deɪ/ (EY2) 而非 /-di/ (IY0)
    "wednesday": 1,  # /-deɪ/ (EY2) 而非 /-di/ (IY0)
    # 复合词辅音省略：grand- 复合词中 nd 后接辅音时 d 省略
    "grandparents": ["G", "R", "AE1", "N", "P", "EH2", "R", "AH0", "N", "T", "S"],
    # was 用弱读强形式 /wʌz/（AH1→ʌ），而非 CMU 默认的 AA1→ɑː
    "was": ["W", "AH1", "Z"],
    # beautiful/capital 类：非重读位置 AH0→ɪ（英式惯例），去掉末尾可选 schwa
    "beautiful": ["B", "Y", "UW1", "T", "IH0", "F", "L"],
    "beautifully": ["B", "Y", "UW1", "T", "IH0", "F", "L", "IY0"],
    "capital": ["K", "AE1", "P", "IH0", "T", "L"],
    # bought 用 AO 发音 /bɔːt/，而非 CMU 默认的 AA1→ɑː
    "bought": 1,
    # sandwich 省略 /d/（口语常见），'d' 静音
    "sandwich": ["S", "AE1", "N", "W", "IH0", "CH"],
    # honest h 静音，非重读 AH0→ɪ
    "honest": ["AA1", "N", "IH0", "S", "T"],
    "women": ["W", "IH1", "M", "IH0", "N"],
    # 非重读 AH0→ɪ（-age/-nge 等位置）
    "language": ["L", "AE1", "NG", "G", "W", "IH0", "JH"],
    "orange": ["AO1", "R", "IH0", "N", "JH"],
    "village": ["V", "IH1", "L", "IH0", "JH"],
    # coffee 用 AO 发音 /ˈkɔːfi/（英式惯例）
    "coffee": ["K", "AO1", "F", "IY0"],
    # one 极不规则：o-n-e → /wʌn/
    "one": ["W", "AH1", "N"],
    # usually 省略中间 /w/，简化发音 /ˈjuːʒəli/
    "usually": ["Y", "UW1", "ZH", "AH0", "L", "IY0"],
    # sometimes 首音节次重读，第二音节主重读
    "sometimes": ["S", "AH2", "M", "T", "AY1", "M", "Z"],
    # wind 取名词发音 /wɪnd/（而非动词 waɪnd）
    "wind": ["W", "IH1", "N", "D"],
    # unhappy 前缀 un- 用 ʌ（而非 ə）
    "unhappy": ["AH2", "N", "HH", "AE1", "P", "IY0"],
    # ear 用短元音 IH（而非长元音 IY）
    "ear": ["IH1", "R"],
    # education 第二音节用 u（ju），去掉 JH 避免双 j
    "education": ["EH2", "D", "Y", "UW0", "K", "EY1", "SH", "AH0", "N"],
    # 非重读 AH0→ɪ：chicken/kitchen/pocket/happily
    "chicken": ["CH", "IH1", "K", "IH0", "N"],
    "kitchen": ["K", "IH1", "CH", "IH0", "N"],
    "pocket": ["P", "AA1", "K", "IH0", "T"],
    "happily": ["HH", "AE1", "P", "IH0", "L", "IY0"],
    # rabbit 用变体 1（IH0 而非 AH0）
    "rabbit": 1,
}

def get_phones(word):
    word = word.lower()
    if word not in CMU:
        return None
    override = _PRON_OVERRIDE.get(word)
    if isinstance(override, list):
        return override  # 自定义音素列表
    prons = CMU[word]
    idx = override if isinstance(override, int) else 0
    if idx < len(prons):
        return prons[idx]
    return prons[0]

def get_all_phones(word):
    """返回所有 CMU 发音变体"""
    word = word.lower()
    return CMU.get(word, [])