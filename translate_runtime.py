#!/usr/bin/env python
"""
重点翻译运行时最常看到的英文短语
"""

import re
import sys
import os

# 运行时最常看到的短语 - 优先级从高到低
runtime_translations = {
    # 启动信息
    "[*] starting @": "[*] 开始于 @",
    "legal disclaimer:": "法律声明:",
    "Usage of sqlmap for attacking targets without prior mutual consent is illegal.": "未经事先双方同意使用sqlmap攻击目标是违法的。",
    "It is the end user's responsibility to obey all applicable local, state and federal laws.": "最终用户有责任遵守所有适用的地方、州和联邦法律。",
    "Developers assume no liability and are not responsible for any misuse or damage caused by this program": "开发者不承担任何责任，也不对本程序的任何误用或造成的损害负责",
    # 连接和测试相关
    "testing connection to the target URL": "正在测试连接到目标URL",
    "unable to connect to the target URL": "无法连接到目标URL",
    "sqlmap is going to retry the request(s)": "sqlmap将重试请求",
    "if the problem persists please check that the provided target URL is reachable": "如果问题仍然存在，请检查提供的目标URL是否可达",
    "In case that it is, you can try to rerun with switch": "如果可达，您可以尝试使用以下开关重新运行",
    "'--random-agent' and/or proxy switches": "'--random-agent' 和/或代理开关",
    # 测试过程
    "testing for SQL injection": "正在测试SQL注入",
    "testing parameter": "正在测试参数",
    "parameter appears to be dynamic": "参数似乎是动态的",
    "heuristic (basic) test shows that": "启发式(基本)测试显示",
    "might be injectable": "可能可注入",
    "testing if the target URL content is stable": "正在测试目标URL内容是否稳定",
    "target URL content is stable": "目标URL内容稳定",
    # 结果和状态
    "GET parameter": "GET参数",
    "POST parameter": "POST参数",
    "Cookie parameter": "Cookie参数",
    "User-Agent parameter": "User-Agent参数",
    "is vulnerable": "存在漏洞",
    "is not vulnerable": "不存在漏洞",
    "back-end DBMS": "后端DBMS",
    "operating system": "操作系统",
    "web application technology": "Web应用技术",
    "back-end DBMS is": "后端DBMS是",
    # 进度和统计
    "found a total of": "总共找到",
    "target(s)": "目标",
    "tested URL": "已测试的URL",
    "injection point(s)": "注入点",
    "technique(s)": "技术",
    "payload(s) tested": "已测试的载荷",
    # 常见错误和警告
    "[ERROR]": "[错误]",
    "[WARNING]": "[警告]",
    "[INFO]": "[信息]",
    "[CRITICAL]": "[严重]",
    "[DEBUG]": "[调试]",
    # 数据库操作
    "retrieving database names": "正在检索数据库名",
    "retrieving tables for database": "正在检索数据库的表",
    "retrieving columns for table": "正在检索表的列",
    "retrieving entries for table": "正在检索表的条目",
    "database": "数据库",
    "table": "表",
    "column": "列",
    "entry": "条目",
    # 文件系统操作
    "reading file": "正在读取文件",
    "writing file": "正在写入文件",
    "file saved to": "文件保存到",
    # 操作系统命令
    "executing command": "正在执行命令",
    "command output": "命令输出",
    # 其他常见短语
    "do you want to": "您是否想要",
    "default behavior": "默认行为",
    "skip further tests": "跳过进一步测试",
    "quit": "退出",
    "continue": "继续",
    "yes": "是",
    "no": "否",
    "all": "全部",
    "some": "部分",
    "none": "无",
}


def translate_text(text):
    """翻译文本，优先匹配长短语"""
    original = text

    # 保护占位符 %s, %d, %(.*)s 等
    placeholders = []

    def save_placeholder(match):
        placeholders.append(match.group(0))
        return f"__PLACEHOLDER_{len(placeholders) - 1}__"

    # 临时替换占位符
    text = re.sub(r"%[sd]|%\([^)]+\)[sd]", save_placeholder, text)

    # 按长度从长到短排序键，优先匹配长短语
    for eng, chi in sorted(
        runtime_translations.items(), key=lambda x: len(x[0]), reverse=True
    ):
        if eng in text:
            text = text.replace(eng, chi)

    # 恢复占位符
    for i, placeholder in enumerate(placeholders):
        text = text.replace(f"__PLACEHOLDER_{i}__", placeholder)

    return text if text != original else original


def translate_file(filename):
    """翻译文件中的运行时消息"""
    backup = filename + ".runtime.bak"

    # 读取文件
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 处理双引号字符串
    def replace_double(match):
        text = match.group(1)
        # 跳过代码字符串
        if re.search(
            r"\b(import|from|class|def|print|return|if|else|for|while|try|except|raise|pass|break|continue)\b",
            text,
        ):
            return '"' + text + '"'
        translated = translate_text(text)
        return '"' + translated + '"'

    # 处理单引号字符串
    def replace_single(match):
        text = match.group(1)
        if re.search(
            r"\b(import|from|class|def|print|return|if|else|for|while|try|except|raise|pass|break|continue)\b",
            text,
        ):
            return "'" + text + "'"
        translated = translate_text(text)
        return "'" + translated + "'"

    # 处理双引号字符串
    content = re.sub(r'"([^"\\]*(\\.[^"\\]*)*)"', replace_double, content)
    # 处理单引号字符串
    content = re.sub(r"'([^'\\]*(\\.[^'\\]*)*)'", replace_single, content)

    # 创建备份
    if not os.path.exists(backup):
        import shutil

        shutil.copy2(filename, backup)

    # 写入文件
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"已翻译 {filename}")
    if os.path.exists(backup):
        print(f"备份: {backup}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        translate_file(sys.argv[1])
    else:
        print("重点翻译运行时输出短语")
        print("用法: python translate_runtime.py <文件路径>")
        print("示例: python translate_runtime.py lib/controller/controller.py")
        print("\n已定义的翻译短语:")
        for eng, chi in runtime_translations.items():
            if len(eng) < 50:  # 只显示较短的短语
                print(f"  '{eng}' -> '{chi}'")
