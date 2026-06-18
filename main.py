# main.py V5
import os
import json
import pandas as pd

from phonics.cmu_dict import get_phones
from phonics.aligner import align_word
from phonics.phoneme_mapper import phoneme_to_ipa
from phonics.syllable import split_syllables
from phonics.arpabet import phones_to_full_ipa
from tts.azure_tts import synthesize_segment

OUTPUT_DIR = "output"

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_whole_audio(word, out_dir):
    output_file = os.path.join(out_dir, "whole.mp3")
    synthesize_segment(word, ipa=None, output_file=output_file)

def generate_segment_audio(segments, out_dir):
    for idx, seg in enumerate(segments):
        if seg.get("silent"):
            continue
        filename = f"{idx:02d}_{seg['grapheme']}.mp3"
        synthesize_segment(seg["grapheme"], ipa=seg.get("ipa",""), output_file=os.path.join(out_dir, filename))

def process_word(word):
    word = word.strip().lower()
    if not word:
        return

    phones = get_phones(word)
    if not phones:
        print(f"[SKIP] {word} not in CMUDict")
        return

    alignment = align_word(word, phones)
    if alignment is None:
        print(f"[WARN] alignment failed: {word}")
        return
    segments_out = []

    for item in alignment["segments"]:
        phoneme = item.get("phoneme","")
        ipa = ""
        if isinstance(phoneme, list):
            ipa = "".join([phoneme_to_ipa(p) for p in phoneme])
        elif phoneme:
            ipa = phoneme_to_ipa(phoneme)
        # 可选音素用括号包裹
        if item.get("optional"):
            if item.get("optional_prefix"):
                # 前 N 个音素可选
                count = item["optional_prefix"]
                opt_ipa = "".join([phoneme_to_ipa(p) for p in phoneme[:count]])
                rest_ipa = "".join([phoneme_to_ipa(p) for p in phoneme[count:]])
                ipa = f"({opt_ipa}){rest_ipa}"
            elif item.get("optional_phoneme_at") is not None:
                # 中间某个音素可选（如 cl→[K,AH0,L] 的 AH0）
                k = item["optional_phoneme_at"]
                ipa_parts = [phoneme_to_ipa(p) for p in phoneme]
                ipa_parts[k] = f"({ipa_parts[k]})"
                ipa = "".join(ipa_parts)
            else:
                ipa = f"({ipa})"
        segments_out.append({
            "grapheme": item["grapheme"],
            "phoneme": phoneme,
            "ipa": ipa,
            "silent": item.get("silent",False),
            "optional": item.get("optional",False)
        })

    syllables = split_syllables(phones)

    # 计算可选音素在 phones 列表中的索引
    optional_indices = set()
    pi = 0
    for item in alignment["segments"]:
        ph = item.get("phoneme", [])
        if isinstance(ph, list):
            n = len(ph)
            if item.get("optional"):
                if item.get("optional_phoneme_at") is not None:
                    k = item["optional_phoneme_at"]
                    optional_indices.add(pi + k)
                else:
                    prefix = item.get("optional_prefix", n)
                    for k in range(min(prefix, n)):
                        optional_indices.add(pi + k)
            pi += n
        # silent 段没有对应 phoneme，不消耗 pi

    full_ipa = phones_to_full_ipa(phones, optional_indices)

    out_dir = os.path.join(OUTPUT_DIR, word)
    ensure_dir(out_dir)

    data = {
        "word": word,
        "phones": phones,
        "full_ipa": full_ipa,
        "syllables": syllables,
        "segments": segments_out,
        "rules": alignment["rules"]
    }

    with open(os.path.join(out_dir,"word.json"), "w", encoding="utf-8") as f:
        json.dump(data,f, ensure_ascii=False, indent=2)

    # generate_segment_audio(segments_out, out_dir)
    # generate_whole_audio(word, out_dir)

    print(f"[OK] {word}")

def main():
    df = pd.read_csv("words.csv")
    words = df["word"].dropna().tolist()
    print(f"Processing {len(words)} words...")
    for idx, w in enumerate(words,1):
        print(f"[{idx}/{len(words)}] {w}")
        process_word(w)
    print("Done.")

if __name__ == "__main__":
    main()