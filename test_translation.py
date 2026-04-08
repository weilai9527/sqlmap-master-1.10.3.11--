#!/usr/bin/env python
"""
测试当前翻译状态
"""

import subprocess
import sys
import time


def test_basic_commands():
    """测试基本命令"""
    print("=== 测试基本命令 ===")

    # 测试 --version
    print("\n1. 测试 --version:")
    result = subprocess.run(
        [sys.executable, "sqlmap.py", "--version"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
    )
    print(
        "输出:",
        (result.stdout[:200] if result.stdout else "无输出")
        .encode("utf-8", errors="replace")
        .decode("utf-8", errors="replace"),
    )
    print(
        "错误:",
        (result.stderr[:200] if result.stderr else "无错误")
        .encode("utf-8", errors="replace")
        .decode("utf-8", errors="replace"),
    )

    # 测试 --help 前几行
    print("\n2. 测试 --help 前几行:")
    result = subprocess.run(
        [sys.executable, "sqlmap.py", "--help"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
    )
    lines = result.stdout.split("\n")[:20]
    for i, line in enumerate(lines):
        print(f"{i + 1:2}: {line}")

    # 测试错误消息
    print("\n3. 测试错误消息 (无效URL):")
    result = subprocess.run(
        [sys.executable, "sqlmap.py", "-u", "invalid://test", "--batch"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
        timeout=5,
    )
    print("输出:", result.stdout[:500] if result.stdout else "无输出")


def check_common_messages():
    """检查常见消息"""
    print("\n=== 检查常见消息翻译 ===")

    messages_to_check = [
        ("legal disclaimer:", "法律声明"),
        ("starting @", "开始于"),
        ("ending @", "结束于"),
        ("testing connection", "测试连接"),
        ("page not found", "页面未找到"),
        ("HTTP error codes", "HTTP错误代码"),
        ("Press Enter to continue", "按Enter键继续"),
    ]

    for eng, expected_chi in messages_to_check:
        print(f"\n查找: '{eng}'")
        # 在关键文件中搜索
        import os

        files = [
            "lib/controller/controller.py",
            "lib/controller/checks.py",
            "lib/core/common.py",
            "lib/request/connect.py",
        ]

        for file in files:
            if os.path.exists(file):
                with open(file, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                    if eng in content:
                        # 查找包含该文本的行
                        lines = content.split("\n")
                        for line in lines[:5]:  # 只检查前5个匹配
                            if eng in line:
                                print(f"  在 {file}: {line[:80]}...")
                                break


if __name__ == "__main__":
    test_basic_commands()
    check_common_messages()
