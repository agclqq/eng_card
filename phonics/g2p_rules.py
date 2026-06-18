# g2p_rules.py V6
# 每个图素(grapheme)到 CMU 音素(phoneme)的候选映射
# [] 表示静音(零音素)，必须放在候选列表最后

G2P = {
    # ── 单字母元音 ──
    #   每个元音列出常见发音，[]（静音）放最后
    "a": [["AE"], ["AH"], ["EY"], ["AA"], ["AO"], ["IH"], []],       # IH=orange/village/language, []=静音
    "e": [["EH"], ["IY"], ["AH"], ["IH"], []],           # [] = 静音 e (magic-e / -ed 等)
    "i": [["IH"], ["AY"], ["AH"], ["IY"], ["CH"], []],          # CH=question, []=静音
    "o": [["AA"], ["OW"], ["AO"], ["AH"], ["UW"], ["UH"], ["IH"], ["ER"], ["W", "AH"], []],  # W+AH=one, UH=woman, IH=women, ER=colonel, []=静音
    "u": [["AH"], ["UW"], ["UH"], ["IH"], ["Y"], ["Y", "UW"], ["W"], []],  # UH=sugar, Y+UW=cute/usually, W=queen

    # ── 单字母辅音 ──
    #   某些辅音加 []（静音）用于双辅音 / 静音字母场景，放最后
    "b": [["B"], []],                                      # [] = 静音 b (mb 结尾)
    "c": [["K"], ["S"], ["SH"], []],                           # SH=-cious, []=muscle/receipt
    "d": [["D"], ["T"], ["JH"], ["D", "T"], []],                  # T=-ed清音后, JH=soldier, D+T=sandwich, []=grandparents
    "f": [["F"], []],                                        # [] = 双写 ff (giraffe/coffee)
    "g": [["G"], ["JH"], ["F"], []],                            # JH=ginger, F=enough/laugh, []=naughty/gh
    "h": [["HH"], []],                                  # [] = 静音 h (naughty/gh)
    "j": [["JH"]],
    "k": [["K"]],
    "l": [["L"], ["AH", "L"], []],                       # AH+L=音节化 l (noodles/little)
    "m": [["M"]],
    "n": [["N"], ["NG"], []],                                # NG=uncle, [] = 双写 nn
    "p": [["P"], []],                                        # [] = 静音 p (receipt)
    "q": [["K"], ["K", "W"]],                                    # K+W=question
    "r": [["R"], ["ER"], []],                              # [] = 静音 r (learn 等 er 已含 r)
    "s": [["S"], ["Z"], ["ZH"], ["SH"], []],                        # ZH=pleasure/usually, SH=sugar, []=island/listen
    "t": [["T"], ["CH"], ["SH"], []],                            # CH=nature, SH=nation, []=listen/castle
    "v": [["V"]],
    "w": [["W"], []],                                      # [] = 静音 w (少数场景)
    "x": [["K", "S"]],
    "y": [["Y"], ["IY"], ["IH"], ["AY"]],
    "z": [["Z"]],

    # ── 双字母辅音图素(digraphs) ──
    "ph": [["F"]],
    "sh": [["SH"]],
    "ch": [["CH"], ["K"], ["K", "W"], ["T", "CH"], ["SH"]],   # K=school, K+W=choir, T+CH=sandwich, SH=machine
    "th": [["TH"], ["DH"]],
    "ng": [["NG"], ["N", "JH"], ["NG", "G"]],                   # N+JH=orange, NG+G=language
    "nk": [["NG", "K"]],
    "wh": [["W"], ["HH"], ["HH", "W"]],                    # HH=who/whose

    # ── 静音字母组合 ──
    "kn": [["N"]],                                          # 静音 k
    "wr": [["R"]],                                          # 静音 w
    "gn": [["N"]],                                          # 静音 g (词首)
    "mb": [["M"]],                                          # 静音 b (词尾)

    # ── 辅音丛(clusters) ──
    "br": [["B", "R"]], "dr": [["D", "R"]], "tr": [["T", "R"]],
    "pl": [["P", "L"], ["P", "AH", "L"]], "pr": [["P", "R"]], "cl": [["K", "L"], ["K", "AH", "L"], ["AH", "L"]],
    "cr": [["K", "R"]], "gl": [["G", "L"]], "gr": [["G", "R"]],
    "fl": [["F", "L"]], "fr": [["F", "R"]], "bl": [["B", "L"], ["B", "AH", "L"], ["B"]],
    "tw": [["T", "W"], ["T"]],                                  # T=two(静音w)
    "st": [["S", "T"], ["S"]],                                  # S=listen/castle(静音t)
    "sp": [["S", "P"]], "sk": [["S", "K"]],
    "sl": [["S", "L"], ["S"], ["L"]],                            # L=island, S=slender
    "sm": [["S", "M"]], "sn": [["S", "N"]],
    "sw": [["S", "W"], ["S"]],                            # S=answer (静音 w)

    # ── 元音图素(vowel patterns) ──
    "ea": [["IY"], ["EH"], ["EY"], ["IH"], ["Y"], ["ER"]],        # IH=really, ER=learn
    "ee": [["IY"]],
    "oa": [["OW"]],
    "ai": [["EY"], ["EH"], ["AH"]],                            # EH=hair, AH=curtain/mountain
    "ay": [["EY"], ["IY"]],                                # IY 用于星期名 -day 变体
    "igh": [["AY"]],
    "oo": [["UW"], ["UH"], ["AH"], ["AO"]],                    # AH=blood, AO=door
    "oi": [["OY"], ["AY"]],                                    # AY=choir
    "oy": [["OY"]],
    "ow": [["OW"], ["AW"]],                                # OW=know, AW=now
    "ou": [["AW"], ["AH"], ["UW"], ["AO"], ["OW"], ["AA"], []],  # OW=though, AA=bought, []=-cious
    "ar": [["AA", "R"], ["EH", "R"], ["ER"]],                  # AA+R=car, EH+R=care, ER=sugar
    "or": [["AO", "R"], ["ER"]],                            # AO+R=for, ER=word/homework
    "er": [["ER"], ["EH", "R"], ["R"]],                    # ER=her, EH+R=there, R=every
    "ir": [["ER"]],                                         # bird/dirty
    "ur": [["ER"]],                                         # burn/Thursday
    "au": [["AO"], ["AE"]],                                # AE=aunt
    "aw": [["AO"]],                                         # saw

    # ── 三/四字母图素 ──
    "tch": [["CH"]],                                        # watch
    "dge": [["JH"]],                                        # bridge
    "eigh": [["EY"], ["AY"]],                                   # EY=eight/weight, AY=height
}