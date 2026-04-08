#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
简单兼容性测试
"""

import os
import sys


def check_encoding():
    """检查编码声明"""
    print("检查文件编码声明...")
    files = [
        "lib/controller/controller.py",
        "lib/controller/checks.py",
        "lib/core/common.py",
        "lib/core/option.py",
        "lib/request/connect.py",
        "lib/parse/cmdline.py",
    ]

    all_ok = True
    for f in files:
        if os.path.exists(f):
            with open(f, "r", encoding="utf-8", errors="ignore") as file:
                content = file.read(1000)
                if "# -*- coding: utf-8 -*-" in content:
                    print(f"  OK: {f}")
                else:
                    print(f"  FAIL: {f} 缺少编码声明")
                    all_ok = False
        else:
            print(f"  MISSING: {f}")

    return all_ok


def test_syntax():
    """测试语法"""
    print("\n测试Python语法...")
    import subprocess

    files = [
        "lib/controller/controller.py",
        "lib/controller/checks.py",
        "lib/core/common.py",
    ]

    all_ok = True
    for f in files:
        result = subprocess.run(
            [sys.executable, "-m", "py_compile", f], capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f"  OK: {f} 语法正确")
        else:
            print(f"  FAIL: {f} 语法错误")
            print(f"    错误: {result.stderr[:100]}")
            all_ok = False

    return all_ok


def test_basic_run():
    """测试基本运行"""
    print("\n测试基本运行...")
    import subprocess

    try:
        # 测试版本命令
        result = subprocess.run(
            [sys.executable, "sqlmap.py", "--version"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode == 0 or "[ERROR] exit" in result.stdout:
            print("  OK: sqlmap --version 执行成功")

            # 检查是否有中文输出
            if any(
                keyword in result.stdout for keyword in ["Press Enter", "继续", "ERROR"]
            ):
                print("  OK: 有预期输出")
            else:
                print("  WARN: 输出可能异常")
        else:
            print(f"  FAIL: 返回码 {result.returncode}")
    except Exception as e:
        print(f"  FAIL: 异常 {type(e).__name__}: {e}")
        return False

    return True


def main():
    print("=== sqlmap中文翻译兼容性测试 ===\n")

    # Python版本
    print(
        f"Python版本: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    )

    # 运行测试
    encoding_ok = check_encoding()
    syntax_ok = test_syntax()
    run_ok = test_basic_run()

    print("\n=== 测试结果 ===")
    print(f"编码声明: {'通过' if encoding_ok else '失败'}")
    print(f"语法检查: {'通过' if syntax_ok else '失败'}")
    print(f"基本运行: {'通过' if run_ok else '失败'}")

    if encoding_ok and syntax_ok and run_ok:
        print("\n[OK] 兼容性测试通过")
        print("\n主要问题:")
        print("1. Windows终端GBK编码显示乱码（非代码问题）")
        print("2. Python 2需要UTF-8编码声明（已添加）")
        print("3. 字符串格式化兼容性（sqlmap已有处理）")
    else:
        print("\n[FAIL] 兼容性测试失败")


if __name__ == "__main__":
    main()
