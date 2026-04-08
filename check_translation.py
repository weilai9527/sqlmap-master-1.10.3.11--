
#!/usr/bin/env python
"""
检查翻译覆盖情况
"""

import os
import re


def count_messages_in_file(filename):
    """统计文件中的消息数量"""
    if not os.path.exists(filename):
        return 0, 0

    with open(filename, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # 统计各种消息变量
    patterns = [
        r"infoMsg\s*=",
        r"errMsg\s*=",
        r"warnMsg\s*=",
        r"debugMsg\s*=",
        r"msg\s*=",
    ]

    total = 0
    for pattern in patterns:
        matches = re.findall(pattern, content)
        total += len(matches)

    # 统计英文消息（简单检测）
    english_keywords = [
        "testing",
        "error",
        "warning",
        "unable",
        "skipping",
        "retrieving",
        "checking",
        "found",
        "parameter",
        "target",
        "connection",
        "database",
        "table",
        "column",
    ]

    english_count = 0
    lines = content.split("\n")
    for line in lines:
        line_lower = line.lower()
        for keyword in english_keywords:
            if keyword in line_lower and any(
                msg in line
                for msg in ["infoMsg", "errMsg", "warnMsg", "debugMsg", "msg"]
            ):
                english_count += 1
                break

    return total, english_count


def main():
    files_to_check = [
        "lib/controller/controller.py",
        "lib/controller/checks.py",
        "lib/controller/action.py",
        "lib/core/common.py",
        "lib/core/option.py",
        "lib/request/connect.py",
        "lib/parse/cmdline.py",
    ]

    print("=== 翻译覆盖检查 ===")
    print("文件\t\t\t总消息数\t英文消息数\t翻译比例")
    print("-" * 60)

    total_msgs = 0
    total_english = 0

    for file in files_to_check:
        if os.path.exists(file):
            msg_count, english_count = count_messages_in_file(file)
            total_msgs += msg_count
            total_english += english_count

            if msg_count > 0:
                ratio = 100 * (msg_count - english_count) / msg_count
            else:
                ratio = 0

            # 缩短文件名显示
            short_name = os.path.basename(file)
            dir_name = os.path.basename(os.path.dirname(file))
            display_name = f"{dir_name}/{short_name}"

            print(f"{display_name:20} {msg_count:8} {english_count:12} {ratio:8.1f}%")

    print("-" * 60)
    if total_msgs > 0:
        overall_ratio = 100 * (total_msgs - total_english) / total_msgs
        print(f"总计\t\t\t{total_msgs:8} {total_english:12} {overall_ratio:8.1f}%")

    print("\n=== 建议 ===")
    print("1. 继续扩展 translate_safe.py 中的翻译字典")
    print("2. 处理更多运行时消息文件")
    print("3. 修复帮助文本中的剩余英文")
    print("4. 考虑编码问题（GBK显示）")


if __name__ == "__main__":
    main()
