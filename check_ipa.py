#!/usr/bin/env python3
"""对比 output 中的音标与有道词典美式音标"""

import json
import os
import re
import time
import urllib.request

OUTPUT_DIR = "output"
URL_TEMPLATE = "https://dict.youdao.com/result?word={word}&lang=en"
DELAY = 0.5  # 请求间隔（秒），避免被封


def load_our_words():
    """加载所有 output 子目录中的 word.json"""
    words = []
    for name in sorted(os.listdir(OUTPUT_DIR)):
        word_dir = os.path.join(OUTPUT_DIR, name)
        if not os.path.isdir(word_dir):
            continue
        json_path = os.path.join(word_dir, "word.json")
        if not os.path.exists(json_path):
            continue
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        words.append(data)
    return words


def fetch_youdao_us_ipa(word):
    """从有道词典获取美式音标"""
    url = URL_TEMPLATE.format(word=urllib.request.quote(word))
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    })
    try:
        resp = urllib.request.urlopen(req, timeout=15)
        html = resp.read().decode("utf-8")
    except Exception as e:
        return None, f"请求失败: {e}"

    # 提取美式音标：匹配 "美 / ... /" 或 "phonetic" 类的第二个
    # 方式1: 直接匹配 per-phone 区块中的 phonetic 内容
    phonetics = re.findall(r'class="phonetic"[^>]*>\s*/\s*([^/]+?)\s*/', html)
    if len(phonetics) >= 2:
        return f"/{phonetics[1].strip()}/", None  # 第二个是美式

    # 方式2: 匹配 "美" 后面的音标
    m = re.search(r'美[^/]*?/\s*([^/]+?)\s*/', html)
    if m:
        return f"/{m.group(1).strip()}/", None

    # 方式3: 如果只有一个 phonetic（可能只有英式或美式）
    if len(phonetics) == 1:
        return f"/{phonetics[0].strip()}/", None

    return None, "未找到音标"


def normalize_ipa(ipa):
    """归一化音标用于比较：去掉重音标记、可选标记、空格等"""
    if not ipa:
        return ""
    # 去掉外层的 / /
    s = ipa.strip().strip("/")
    # 统一字形：音标专用 ɡ(U+0261) → 普通 g(U+0067)
    s = s.replace("ɡ", "g")
    # 去掉重音标记 ˈ ˌ
    s = s.replace("ˈ", "").replace("ˌ", "")
    # 去掉可选括号 (ə) → ə
    s = s.replace("(", "").replace(")", "")
    # 去掉空格
    s = s.replace(" ", "")
    return s


def split_multi_pron(youdao_ipa):
    """拆分有道的多发音（用 ; 分隔）"""
    if not youdao_ipa:
        return [youdao_ipa]
    # 如 /hæd; həd/ 拆为 ["/hæd/", "/həd/"]
    inner = youdao_ipa.strip().strip("/")
    parts = [p.strip() for p in inner.split(";")]
    return [f"/{p}/" for p in parts if p]


def compare(our_ipa, youdao_ipa):
    """比较两个音标是否实质相同（支持多发音，任一匹配即可）"""
    n_ours = normalize_ipa(our_ipa)
    for yd in split_multi_pron(youdao_ipa):
        if n_ours == normalize_ipa(yd):
            return True
    return False


def main():
    words = load_our_words()
    seen = set()
    total = 0
    matched = 0
    mismatched = 0
    failed = 0
    diffs = []

    for entry in words:
        word = entry.get("word", "")
        if word in seen:
            continue
        seen.add(word)
        total += 1

        our_ipa = entry.get("full_ipa", "")
        if not our_ipa:
            continue

        youdao_ipa, err = fetch_youdao_us_ipa(word)
        if err:
            print(f"  ⚠ {word}: {err}")
            failed += 1
            time.sleep(DELAY)
            continue

        if compare(our_ipa, youdao_ipa):
            matched += 1
        else:
            mismatched += 1
            diffs.append({
                "word": word,
                "our_ipa": our_ipa,
                "youdao_ipa": youdao_ipa,
            })

        time.sleep(DELAY)

    # 打印结果
    print(f"\n{'='*70}")
    print(f"  音标对比结果：共 {total} 个单词")
    print(f"  ✓ 匹配: {matched}")
    print(f"  ✗ 不同: {mismatched}")
    print(f"  ⚠ 获取失败: {failed}")
    print(f"{'='*70}")

    if diffs:
        print(f"\n{'─'*70}")
        print(f"  以下是音标不一致的单词：")
        print(f"{'─'*70}")
        for i, d in enumerate(diffs, 1):
            print(f"\n  {i}. {d['word']}")
            print(f"     我们的: {d['our_ipa']}")
            print(f"     有道:   {d['youdao_ipa']}")
            # 显示归一化后的对比
            n_ours = normalize_ipa(d['our_ipa'])
            n_youdao = normalize_ipa(d['youdao_ipa'])
            print(f"     归一化: {n_ours}  vs  {n_youdao}")

    print()


if __name__ == "__main__":
    main()
