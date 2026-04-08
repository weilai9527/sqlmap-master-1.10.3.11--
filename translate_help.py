#!/usr/bin/env python
"""
翻译命令行帮助文本
"""

import re
import os
import sys

# 帮助文本翻译字典
help_translations = {
    # 基本选项
    "Show basic help message and exit": "显示基本帮助信息并退出",
    "Show advanced help message and exit": "显示高级帮助信息并退出",
    "Show program's version number and exit": "显示程序版本号并退出",
    "Verbosity level: 0-6 (default 1)": "详细级别: 0-6 (默认 1)",
    # Target 目标
    "At least one of these options has to be provided to define the target(s)": "必须至少提供以下选项之一来定义目标",
    'Target URL (e.g. "http://www.site.com/vuln.php?id=1")': '目标URL (例如: "http://www.site.com/vuln.php?id=1")',
    "Process Google dork results as target URLs": "将Google dork结果作为目标URL处理",
    # Request 请求
    "These options can be used to specify how to connect to the target URL": "这些选项可用于指定如何连接到目标URL",
    'Data string to be sent through POST (e.g. "id=1")': '通过POST发送的数据字符串 (例如: "id=1")',
    'HTTP Cookie header value (e.g. "PHPSESSID=a8d127e..")': 'HTTP Cookie头值 (例如: "PHPSESSID=a8d127e..")',
    "Use randomly selected HTTP User-Agent header value": "使用随机选择的HTTP User-Agent头值",
    "Use a proxy to connect to the target URL": "使用代理连接到目标URL",
    "Use Tor anonymity network": "使用Tor匿名网络",
    "Check to see if Tor is used properly": "检查Tor是否正常使用",
    # Injection 注入
    "These options can be used to specify which parameters to test for, provide custom injection payloads and optional tampering scripts": "这些选项可用于指定要测试的参数，提供自定义注入负载和可选的篡改脚本",
    "Testable parameter(s)": "可测试的参数",
    "Force back-end DBMS to provided value": "强制后端DBMS为指定值",
    # Detection 检测
    "These options can be used to customize the detection phase": "这些选项可用于自定义检测阶段",
    "Level of tests to perform (1-5, default 1)": "要执行的测试级别 (1-5, 默认 1)",
    "Risk of tests to perform (1-3, default 1)": "要执行的测试风险 (1-3, 默认 1)",
    # Techniques 技术
    "These options can be used to tweak testing of specific SQL injection techniques": "这些选项可用于调整特定SQL注入技术的测试",
    'SQL injection techniques to use (default "BEUSTQ")': '要使用的SQL注入技术 (默认 "BEUSTQ")',
    # Enumeration 枚举
    "These options can be used to enumerate the back-end database management system information, structure and data contained in the tables": "这些选项可用于枚举后端数据库管理系统信息、结构和表中包含的数据",
    "Retrieve everything": "检索所有内容",
    "Retrieve DBMS banner": "检索DBMS横幅",
    "Retrieve DBMS current user": "检索DBMS当前用户",
    "Retrieve DBMS current database": "检索DBMS当前数据库",
    "Enumerate DBMS users password hashes": "枚举DBMS用户密码哈希",
    "Enumerate DBMS databases": "枚举DBMS数据库",
    "Enumerate DBMS database tables": "枚举DBMS数据库表",
    "Enumerate DBMS database table columns": "枚举DBMS数据库表列",
    "Enumerate DBMS schema": "枚举DBMS模式",
    "Dump DBMS database table entries": "转储DBMS数据库表条目",
    "Dump all DBMS databases tables entries": "转储所有DBMS数据库表条目",
    "DBMS database to enumerate": "要枚举的DBMS数据库",
    "DBMS database table(s) to enumerate": "要枚举的DBMS数据库表",
    "DBMS database table column(s) to enumerate": "要枚举的DBMS数据库表列",
    # Operating system access 操作系统访问
    "These options can be used to access the back-end database management system underlying operating system": "这些选项可用于访问后端数据库管理系统底层操作系统",
    "Prompt for an interactive operating system shell": "提示交互式操作系统shell",
    "Prompt for an OOB shell, Meterpreter or VNC": "提示OOB shell、Meterpreter或VNC",
    # General 常规
    "These options can be used to set some general working parameters": "这些选项可用于设置一些常规工作参数",
    "Never ask for user input, use the default behavior": "从不询问用户输入，使用默认行为",
    "Flush session files for current target": "刷新当前目标的会话文件",
    # Miscellaneous 杂项
    "These options do not fit into any other category": "这些选项不属于任何其他类别",
    "Simple wizard interface for beginner users": "为初学者用户提供的简单向导界面",
    # 组标题
    "Target:": "目标:",
    "Request:": "请求:",
    "Injection:": "注入:",
    "Detection:": "检测:",
    "Techniques:": "技术:",
    "Enumeration:": "枚举:",
    "Operating system access:": "操作系统访问:",
    "General:": "常规:",
    "Miscellaneous:": "杂项:",
    # 其他常见短语
    "Usage: sqlmap.py [options]": "用法: sqlmap.py [选项]",
    "Options:": "选项:",
    "default": "默认",
    "e.g.": "例如",
}


def translate_help_text(text):
    """翻译帮助文本"""
    original = text
    for eng, chi in sorted(
        help_translations.items(), key=lambda x: len(x[0]), reverse=True
    ):
        if eng in text:
            text = text.replace(eng, chi)
    return text if text != original else original


def process_cmdline_file(filename):
    """处理cmdline.py文件"""
    print(f"处理文件: {filename}")

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 匹配 help= 参数
    pattern = r'help\s*=\s*"([^"\\]*(\\.[^"\\]*)*)"'

    def replace_help(match):
        old_text = match.group(1)
        new_text = translate_help_text(old_text)
        if new_text != old_text:
            print(f"  翻译帮助: {old_text[:60]}... -> {new_text[:60]}...")
            return f'help="{new_text}"'
        else:
            return match.group(0)

    new_content = re.sub(pattern, replace_help, content)

    # 匹配单引号
    pattern2 = r"help\s*=\s*'([^'\\]*(\\.[^'\\]*)*)'"

    def replace_help2(match):
        old_text = match.group(1)
        new_text = translate_help_text(old_text)
        if new_text != old_text:
            print(f"  翻译帮助: {old_text[:60]}... -> {new_text[:60]}...")
            return f"help='{new_text}'"
        else:
            return match.group(0)

    new_content = re.sub(pattern2, replace_help2, new_content)

    # 匹配组标题和描述（metavar, dest等）
    # 查找 description= 参数
    pattern3 = r'description\s*=\s*"([^"\\]*(\\.[^"\\]*)*)"'

    def replace_desc(match):
        old_text = match.group(1)
        new_text = translate_help_text(old_text)
        if new_text != old_text:
            print(f"  翻译描述: {old_text[:60]}... -> {new_text[:60]}...")
            return f'description="{new_text}"'
        else:
            return match.group(0)

    new_content = re.sub(pattern3, replace_desc, new_content)

    # 单引号描述
    pattern4 = r"description\s*=\s*'([^'\\]*(\\.[^'\\]*)*)'"

    def replace_desc2(match):
        old_text = match.group(1)
        new_text = translate_help_text(old_text)
        if new_text != old_text:
            print(f"  翻译描述: {old_text[:60]}... -> {new_text[:60]}...")
            return f"description='{new_text}'"
        else:
            return match.group(0)

    new_content = re.sub(pattern4, replace_desc2, new_content)

    if new_content != content:
        backup = filename + ".help.bak"
        if not os.path.exists(backup):
            import shutil

            shutil.copy2(filename, backup)
            print(f"  已创建备份: {backup}")

        with open(filename, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"  已更新文件")
    else:
        print(f"  无需更改")


def main():
    if len(sys.argv) > 1:
        files = sys.argv[1:]
    else:
        files = ["lib/parse/cmdline.py"]

    for file in files:
        if os.path.exists(file):
            process_cmdline_file(file)
        else:
            print(f"文件不存在: {file}")


if __name__ == "__main__":
    main()
