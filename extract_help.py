#!/usr/bin/env python
import re
import sys


def extract_help_strings(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 匹配 help= 后面的字符串，支持单引号和双引号
    pattern = r'help\s*=\s*[\'"]([^\'"]*)[\'"]'
    matches = re.findall(pattern, content)

    for m in matches:
        print(m)

    print(f"Total: {len(matches)}")


if __name__ == "__main__":
    extract_help_strings(sys.argv[1])
