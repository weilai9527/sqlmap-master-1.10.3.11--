#!/usr/bin/env python
"""
快速翻译sqlmap帮助文本
"""

import re
import sys

# 翻译字典 - 部分常见短语
translations = {
    # 组描述
    "At least one of these options has to be provided to define the target(s)": "必须提供至少一个选项来定义目标",
    "These options can be used to specify how to connect to the target URL": "这些选项可用于指定如何连接到目标URL",
    "These options can be used to optimize the performance of sqlmap": "这些选项可用于优化sqlmap的性能",
    "These options can be used to specify which parameters to test for, provide custom injection payloads and optional tampering scripts": "这些选项可用于指定要测试的参数、提供自定义注入载荷和可选的篡改脚本",
    "These options can be used to customize the detection phase": "这些选项可用于自定义检测阶段",
    "These options can be used to tweak testing of specific SQL injection techniques": "这些选项可用于调整特定SQL注入技术的测试",
    "Fingerprint": "指纹",
    "These options can be used to enumerate the back-end database management system information, structure and data": "这些选项可用于枚举后端数据库管理系统信息、结构和数据",
    "These options can be used to brute force values": "这些选项可用于暴力破解值",
    "These options can be used to create custom user-defined functions": "这些选项可用于创建自定义用户定义函数",
    "These options can be used to access the back-end database management system underlying file system": "这些选项可用于访问后端数据库管理系统的底层文件系统",
    "These options can be used to access the back-end database management system underlying operating system": "这些选项可用于访问后端数据库管理系统的底层操作系统",
    "These options are Windows registry specific": "这些选项特定于Windows注册表",
    "These options can be used to set general parameters": "这些选项可用于设置通用参数",
    "These options do not fit into any other category": "这些选项不属于任何其他类别",
    # 常见帮助文本
    "Show advanced help message and exit": "显示高级帮助信息并退出",
    "Show program's version number and exit": "显示程序版本号并退出",
    "Verbosity level: 0-6 (default %d)": "详细级别: 0-6 (默认 %d)",
    'Target URL (e.g. "http://www.site.com/vuln.php?id=1")': '目标URL (例如 "http://www.site.com/vuln.php?id=1")',
    "Connection string for direct database connection": "直接数据库连接字符串",
    "Parse target(s) from Burp or WebScarab proxy log file": "从Burp或WebScarab代理日志文件中解析目标",
    "Scan multiple targets given in a textual file ": "扫描文本文件中给定的多个目标",
    "Load HTTP request from a file": "从文件加载HTTP请求",
    "Process Google dork results as target URLs": "将Google dork结果作为目标URL处理",
    "Load options from a configuration INI file": "从INI配置文件中加载选项",
    "HTTP User-Agent header value": "HTTP User-Agent 头值",
    'Extra header (e.g. "X-Forwarded-For: 127.0.0.1")': '额外头部 (例如 "X-Forwarded-For: 127.0.0.1")',
    "Force usage of given HTTP method (e.g. PUT)": "强制使用给定的HTTP方法 (例如 PUT)",
    'Data string to be sent through POST (e.g. "id=1")': '通过POST发送的数据字符串 (例如 "id=1")',
    "Character used for splitting parameter values (e.g. &)": "用于分割参数值的字符 (例如 &)",
    'HTTP Cookie header value (e.g. "PHPSESSID=a8d127e..")': 'HTTP Cookie 头值 (例如 "PHPSESSID=a8d127e..")',
    "Character used for splitting cookie values (e.g. ;)": "用于分割cookie值的字符 (例如 ;)",
    "Live cookies file used for loading up-to-date values": "用于加载最新值的实时cookies文件",
    "File containing cookies in Netscape/wget format": "包含Netscape/wget格式cookies的文件",
    "Ignore Set-Cookie header from response": "忽略响应中的Set-Cookie头",
    "Use HTTP version 1.0 (old)": "使用HTTP版本1.0 (旧版)",
    "Use HTTP version 2 (experimental)": "使用HTTP版本2 (实验性)",
    "Imitate smartphone through HTTP User-Agent header": "通过HTTP User-Agent头模拟智能手机",
    "Use randomly selected HTTP User-Agent header value": "使用随机选择的HTTP User-Agent头值",
    "HTTP Host header value": "HTTP Host 头值",
    "HTTP Referer header value": "HTTP Referer 头值",
    'Extra headers (e.g. "Accept-Language: fr\\nETag: 123")': '额外头部 (例如 "Accept-Language: fr\\nETag: 123")',
    "HTTP authentication type (Basic, Digest, Bearer, ...)": "HTTP认证类型 (Basic, Digest, Bearer, ...)",
    "HTTP authentication credentials (name:password)": "HTTP认证凭据 (用户名:密码)",
    "HTTP authentication PEM cert/private key file": "HTTP认证PEM证书/私钥文件",
}


def translate_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 替换所有翻译
    for eng, chi in translations.items():
        content = content.replace(eng, chi)

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"已翻译 {filename}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        translate_file(sys.argv[1])
    else:
        print("用法: python translate.py <文件路径>")
