#!/usr/bin/env python
"""
手动翻译关键运行时输出
"""

import re

# 要翻译的文件和具体的字符串
translations = [
    # controller.py
    (
        "lib/controller/controller.py",
        'message = "SQL injection vulnerability has already been detected "',
        'message = "SQL注入漏洞已经被检测到 "',
    ),
    (
        "lib/controller/controller.py",
        "message += \"against '%s'. Do you want to skip \"",
        "message += \"针对 '%s'. 您是否想要跳过 \"",
    ),
    (
        "lib/controller/controller.py",
        'message += "further tests involving it? [Y/n]"',
        'message += "涉及它的进一步测试? [Y/n]"',
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"skipping '%s'\"",
        "infoMsg = \"跳过 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        'message = "[%d/%s] Form:\\n%s %s"',
        'message = "[%d/%s] 表单:\\n%s %s"',
    ),
    (
        "lib/controller/controller.py",
        'message = "[%d/%s] URL:\\n%s %s"',
        'message = "[%d/%s] URL:\\n%s %s"',
    ),
    (
        "lib/controller/controller.py",
        'message += "\\ndo you want to test this form? [Y/n/q] "',
        'message += "\\n您是否想要测试此表单? [Y/n/q] "',
    ),
    (
        "lib/controller/controller.py",
        'message = "Edit %s data [默认: %s]%s: "',
        'message = "编辑 %s 数据 [默认: %s]%s: "',
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"testing for SQL injection on %sparameter '%s'\"",
        "infoMsg = \"正在测试SQL注入，%s参数 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"skipping %sparameter '%s'\"",
        "infoMsg = \"跳过 %s参数 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"skipping previously processed %sparameter '%s'\"",
        "infoMsg = \"跳过先前已处理的 %s参数 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"skipping randomizing %sparameter '%s'\"",
        "infoMsg = \"跳过随机化 %s参数 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"skipping static %sparameter '%s'\"",
        "infoMsg = \"跳过静态 %s参数 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"skipping anti-CSRF token parameter '%s'\"",
        "infoMsg = \"跳过反CSRF令牌参数 '%s'\"",
    ),
    (
        "lib/controller/controller.py",
        "infoMsg = \"executing alerting shell command(s) ('%s')\"",
        "infoMsg = \"正在执行警报shell命令 ('%s')\"",
    ),
    # checks.py中的常见输出
    (
        "lib/controller/checks.py",
        'infoMsg = "testing connection to the target URL"',
        'infoMsg = "正在测试连接到目标URL"',
    ),
    (
        "lib/controller/checks.py",
        'errMsg = "unable to connect to the target URL"',
        'errMsg = "无法连接到目标URL"',
    ),
    (
        "lib/controller/checks.py",
        'warnMsg = "if the problem persists please check that the provided target URL is reachable"',
        'warnMsg = "如果问题仍然存在，请检查提供的目标URL是否可达"',
    ),
    (
        "lib/controller/checks.py",
        'warnMsg = "sqlmap is going to retry the request(s)"',
        'warnMsg = "sqlmap将重试请求"',
    ),
    # common.py中的常见输出
    (
        "lib/core/common.py",
        'debugMsg = "used the given answer"',
        'debugMsg = "使用了给定的答案"',
    ),
    # action.py中的常见输出
    (
        "lib/controller/action.py",
        'infoMsg = "retrieving databases"',
        'infoMsg = "正在检索数据库"',
    ),
    (
        "lib/controller/action.py",
        "infoMsg = \"retrieving tables for database '%s'\"",
        "infoMsg = \"正在检索数据库 '%s' 的表\"",
    ),
    (
        "lib/controller/action.py",
        "infoMsg = \"retrieving columns for table '%s' in database '%s'\"",
        "infoMsg = \"正在检索数据库 '%s' 中表 '%s' 的列\"",
    ),
    (
        "lib/controller/action.py",
        "infoMsg = \"retrieving entries for table '%s' in database '%s'\"",
        "infoMsg = \"正在检索数据库 '%s' 中表 '%s' 的条目\"",
    ),
]


def apply_translation(filename, old_text, new_text):
    """应用单个翻译"""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()

        if old_text in content:
            content = content.replace(old_text, new_text)
            with open(filename, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"[OK] 已翻译 {filename}: {old_text[:50]}...")
            return True
        else:
            # 尝试不区分大小写
            import re

            pattern = re.escape(old_text)
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                actual_text = match.group(0)
                content = content.replace(actual_text, new_text)
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"[WARN] 已翻译(不区分大小写) {filename}: {actual_text[:50]}...")
                return True
            else:
                print(f"[FAIL] 未找到 {filename}: {old_text[:50]}...")
                return False
    except Exception as e:
        print(f"[ERROR] 错误 {filename}: {e}")
        return False


def main():
    print("开始手动翻译关键运行时输出...")
    success = 0
    total = len(translations)

    for filename, old_text, new_text in translations:
        if apply_translation(filename, old_text, new_text):
            success += 1

    print(f"\n完成: {success}/{total} 个翻译已应用")


if __name__ == "__main__":
    main()
