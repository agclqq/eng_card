import os
import json
import pandas as pd

from phonics.cmu_dict import get_phones
from phonics.aligner import align_word
from phonics.phoneme_mapper import phoneme_to_ipa

from phonics.arpabet import phones_to_ipa
from tts.azure_tts import synthesize_segment
from tts.azure_tts import (
    synthesize_ipa,
    synthesize_segment
)

from config import VOICE


# =========================
# 输出目录
# =========================
OUTPUT_DIR = "output"


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


# =========================
# 生成整词音频
# =========================
def generate_whole_audio(word, out_dir):
    output_file = os.path.join(out_dir, "whole.mp3")

    synthesize_segment(
        text=word,
        ipa=None,
        output_file=output_file
    )


# =========================
# 生成 segments 音频
# =========================
def generate_segment_audio(word, segments, out_dir):

    for idx, seg in enumerate(segments):

        filename = f"{idx:02d}_{seg['grapheme']}.mp3"
        output_file = os.path.join(out_dir, filename)

        synthesize_segment(
            text=seg["grapheme"],
            ipa=seg["ipa"],
            output_file=output_file
        )


# =========================
# 单词处理核心逻辑
# =========================
def process_word(word):

    word = word.strip().lower()

    if not word:
        return

    phones = get_phones(word)

    if not phones:
        print(f"[SKIP] {word} not in CMUDict")
        return

    # ===== V2 核心：对齐 =====
    alignment = align_word(word, phones)

    if not alignment:
        print(f"[WARN] alignment failed: {word}")
        return

    # ===== 构造 segments =====
    segments = []
    for item in alignment:
        segments.append({
            "grapheme": item["grapheme"],
            "phoneme": item["phoneme"],
            "ipa": phoneme_to_ipa(item["phoneme"])
        })

    # ===== 输出目录 =====
    out_dir = os.path.join(OUTPUT_DIR, word)
    ensure_dir(out_dir)

    # ===== JSON =====
    data = {
        "word": word,
        "phones": phones,
        "segments": segments
    }

    json_path = os.path.join(out_dir, "word.json")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # ===== 生成音频 =====
    generate_segment_audio(word, segments, out_dir)
    generate_whole_audio(word, out_dir)

    print(f"[OK] {word}")


# =========================
# 批量入口
# =========================
def main():

    df = pd.read_csv("words.csv")

    words = df["word"].dropna().tolist()

    for word in words:
        process_word(word)


if __name__ == "__main__":
    main()