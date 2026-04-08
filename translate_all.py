#!/usr/bin/env python
"""
使用googletrans翻译sqlmap中的字符串
"""

import re
import sys
import time
from googletrans import Translator

translator = Translator()


def translate_text(text, src="en", dest="zh-cn"):
    try:
        if not text.strip():
            return text
        # 跳过纯占位符
        if re.match(r"^%[sd]$", text.strip()):
            return text
        # 跳过格式字符串中的占位符
        if "%" in text and re.search(r"%[sd]", text):
            # 保持占位符不变，只翻译周围文本
            # 简单处理：整体翻译
            pass
        time.sleep(0.1)  # 避免速率限制
        result = translator.translate(text, src=src, dest=dest)
        return result.text
    except Exception as e:
        print(f"翻译失败: {text[:50]}... 错误: {e}")
        return text


def translate_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 匹配双引号字符串
    def replace_double(match):
        text = match.group(1)
        # 跳过可能包含代码的字符串
        if re.search(
            r"\b(import|from|class|def|print|return|if|else|for|while)\b", text
        ):
            return '"' + text + '"'
        translated = translate_text(text)
        return '"' + translated + '"'

    # 匹配单引号字符串
    def replace_single(match):
        text = match.group(1)
        if re.search(
            r"\b(import|from|class|def|print|return|if|else|for|while)\b", text
        ):
            return "'" + text + "'"
        translated = translate_text(text)
        return "'" + translated + "'"

    # 替换双引号字符串（不包括转义引号）
    pattern_double = r"\"([^\"\\]*(\\.[^\"\\]*)*)\""
    # 替换单引号字符串
    pattern_single = r"'([^'\\]*(\\.[^'\\]*)*)'"

    # 先处理双引号
    new_content = re.sub(pattern_double, replace_double, content)
    # 再处理单引号
    new_content = re.sub(pattern_single, replace_single, new_content)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"已翻译 {filename}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        translate_file(sys.argv[1])
    else:
        print("用法: python translate_all.py <文件路径>")
