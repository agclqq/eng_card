# main.py
import os
import json
import pandas as pd
from phonics.cmu_dict import get_phones
from phonics.aligner import align_word
from phonics.phoneme_mapper import phoneme_to_ipa
from tts.azure_tts import synthesize_segment
from config import VOICE

OUTPUT_DIR = "output"

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def process_word(word):
    word = word.strip().lower()
    if not word:
        return
    phones = get_phones(word)
    if not phones:
        print(f"[SKIP] {word} not in CMUDict")
        return

    alignment = align_word(word, phones)
    if not alignment:
        print(f"[WARN] alignment failed: {word}")
        return

    segments = []
    for item in alignment["segments"]:
        phoneme = item.get("phoneme", "")
        ipa = phoneme_to_ipa(phoneme)
        segments.append({
            "grapheme": item["grapheme"],
            "phoneme": phoneme,
            "ipa": ipa,
            "silent": item["silent"]
        })

    out_dir = os.path.join(OUTPUT_DIR, word)
    ensure_dir(out_dir)
    # main.py (续)
    data = {
        "word": word,
        "phones": phones,
        "rules": alignment["rules"],
        "segments": segments
    }

    # 保存 JSON
    json_path = os.path.join(out_dir, "word.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 可选生成音频
    # generate_segment_audio(segments, out_dir)
    # generate_whole_audio(word, out_dir)

    print(f"[OK] {word}")


def main():
    df = pd.read_csv("words.csv")
    words = df["word"].dropna().tolist()
    total = len(words)
    print(f"Processing {total} words...")

    for idx, word in enumerate(words, start=1):
        print(f"[{idx}/{total}] {word}")
        process_word(word)

    print("Done.")


if __name__ == "__main__":
    main()