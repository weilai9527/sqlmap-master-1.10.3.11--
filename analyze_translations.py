#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
分析未翻译的英文消息
"""

import re
import os


def extract_english_messages(filename):
    """提取文件中的英文消息"""
    if not os.path.exists(filename):
        print(f"文件不存在: {filename}")
        return []

    with open(filename, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # 消息变量模式
    patterns = [
        r'(infoMsg|errMsg|warnMsg|debugMsg|msg)\s*=\s*"([^"]*)"',
        r"(infoMsg|errMsg|warnMsg|debugMsg|msg)\s*=\s*'([^']*)'",
    ]

    messages = []
    for pattern in patterns:
        matches = re.findall(pattern, content)
        for msg_type, msg_text in matches:
            messages.append((msg_type, msg_text))

    return messages


def is_english_text(text):
    """简单判断是否为英文文本（包含英文字母）"""
    # 排除空字符串和纯占位符
    if not text or text.strip() == "":
        return False

    # 检查是否包含英文字母
    if re.search(r"[a-zA-Z]", text):
        # 排除技术术语和代码片段
        code_keywords = [
            "import",
            "def ",
            "class ",
            "return ",
            "if ",
            "else ",
            "for ",
            "while ",
            "try:",
            "except ",
        ]
        if any(keyword in text for keyword in code_keywords):
            return False
        return True
    return False


def analyze_file(filename):
    """分析文件中的翻译情况"""
    print(f"\n分析文件: {filename}")
    messages = extract_english_messages(filename)

    print(f"总消息数: {len(messages)}")

    english_messages = []
    for msg_type, msg_text in messages:
        if is_english_text(msg_text):
            english_messages.append((msg_type, msg_text))

    print(f"英文消息数: {len(english_messages)}")

    # 显示一些典型的英文消息
    print("\n示例英文消息:")
    for i, (msg_type, msg_text) in enumerate(english_messages[:15]):
        if len(msg_text) > 80:
            display_text = msg_text[:77] + "..."
        else:
            display_text = msg_text
        print(f"  {i + 1:2}. {msg_type}: {display_text}")

    return english_messages


def main():
    files_to_analyze = [
        "lib/controller/checks.py",
        "lib/controller/controller.py",
        "lib/core/common.py",
        "lib/core/option.py",
        "lib/request/connect.py",
    ]

    print("=== 分析未翻译消息 ===")

    all_english = []
    for file in files_to_analyze:
        english_msgs = analyze_file(file)
        all_english.extend(english_msgs)

    print(f"\n=== 总结 ===")
    print(f"总共找到 {len(all_english)} 个英文消息需要翻译")

    # 提取常见的英文短语用于翻译字典
    print("\n常见英文短语（建议添加到翻译字典）:")
    phrases = {}
    for _, text in all_english:
        # 简单分词（按空格和标点）
        words = re.split(r"[ ,.:;!?()\[\]{}\\\/\-\+\*]", text)
        for word in words:
            word = word.strip()
            if len(word) > 3 and re.search(r"[a-zA-Z]", word):
                phrases[word] = phrases.get(word, 0) + 1

    # 按频率排序
    sorted_phrases = sorted(phrases.items(), key=lambda x: x[1], reverse=True)
    for word, freq in sorted_phrases[:30]:
        print(f"  '{word}': {freq}次")


if __name__ == "__main__":
    main()
