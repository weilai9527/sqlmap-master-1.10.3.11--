#!/usr/bin/env python
"""
翻译option.py中的错误消息
"""

import re
import sys
import os

# 翻译字典 - 常见错误消息短语
translations = {
    # 通用短语
    "does not exist": "不存在",
    "is not a file": "不是文件",
    "nor a directory": "也不是目录",
    "does not contain": "不包含",
    "unable to": "无法",
    "something appears to be wrong with": "似乎有问题：",
    "Please make sure that": "请确保",
    "you haven't made any changes to it": "您没有对其进行任何更改",
    "the specified": "指定的",
    "list of targets": "目标列表",
    "HTTP request file": "HTTP请求文件",
    "specified": "指定的",
    "file": "文件",
    "directory": "目录",
    "target URL": "目标URL",
    "connection string": "连接字符串",
    "direct database connection": "直接数据库连接",
    "parse target(s) from": "从...解析目标",
    "Burp or WebScarab proxy log file": "Burp或WebScarab代理日志文件",
    "scan multiple targets": "扫描多个目标",
    "textual file": "文本文件",
    "load HTTP request": "加载HTTP请求",
    "load options": "加载选项",
    "configuration INI file": "配置INI文件",
    "target(s)": "目标",
    "must be provided": "必须提供",
    "at least one": "至少一个",
    "these options can be used to": "这些选项可用于",
    "specify how to connect": "指定如何连接",
    "optimize the performance": "优化性能",
    "provide custom injection payloads": "提供自定义注入载荷",
    "optional tampering scripts": "可选的篡改脚本",
    "customize the detection phase": "自定义检测阶段",
    "tweak testing of specific": "调整特定测试",
    "SQL injection techniques": "SQL注入技术",
    "fingerprint": "指纹",
    "enumerate the back-end database": "枚举后端数据库",
    "management system information": "管理系统信息",
    "structure and data": "结构和数据",
    "brute force values": "暴力破解值",
    "create custom user-defined functions": "创建自定义用户定义函数",
    "access the back-end": "访问后端",
    "underlying file system": "底层文件系统",
    "operating system": "操作系统",
    "Windows registry specific": "Windows注册表特定",
    "set general parameters": "设置通用参数",
    "do not fit into any other category": "不属于任何其他类别",
    "show advanced help message": "显示高级帮助信息",
    "show program's version number": "显示程序版本号",
    "verbosity level": "详细级别",
    "default": "默认",
    "target URL": "目标URL",
    "e.g.": "例如",
    "connection string for direct database connection": "直接数据库连接字符串",
    "parse target(s) from Burp or WebScarab proxy log file": "从Burp或WebScarab代理日志文件中解析目标",
    "scan multiple targets given in a textual file": "扫描文本文件中给定的多个目标",
    "load HTTP request from a file": "从文件加载HTTP请求",
    "process Google dork results as target URLs": "将Google dork结果作为目标URL处理",
    "load options from a configuration INI file": "从INI配置文件中加载选项",
    "HTTP User-Agent header value": "HTTP User-Agent 头值",
    "extra header": "额外头部",
    "force usage of given HTTP method": "强制使用给定的HTTP方法",
    "data string to be sent through POST": "通过POST发送的数据字符串",
    "character used for splitting parameter values": "用于分割参数值的字符",
    "HTTP Cookie header value": "HTTP Cookie 头值",
    "character used for splitting cookie values": "用于分割cookie值的字符",
    "live cookies file used for loading up-to-date values": "用于加载最新值的实时cookies文件",
    "file containing cookies in Netscape/wget format": "包含Netscape/wget格式cookies的文件",
    "ignore Set-Cookie header from response": "忽略响应中的Set-Cookie头",
    "use HTTP version 1.0 (old)": "使用HTTP版本1.0 (旧版)",
    "use HTTP version 2 (experimental)": "使用HTTP版本2 (实验性)",
    "imitate smartphone through HTTP User-Agent header": "通过HTTP User-Agent头模拟智能手机",
    "use randomly selected HTTP User-Agent header value": "使用随机选择的HTTP User-Agent头值",
    "HTTP Host header value": "HTTP Host 头值",
    "HTTP Referer header value": "HTTP Referer 头值",
    "extra headers": "额外头部",
    "HTTP authentication type": "HTTP认证类型",
    "HTTP authentication credentials": "HTTP认证凭据",
    "HTTP authentication PEM cert/private key file": "HTTP认证PEM证书/私钥文件",
    "abort on (problematic) HTTP error code(s)": "中止于(有问题的)HTTP错误码",
    "ignore (problematic) HTTP error code(s)": "忽略(有问题的)HTTP错误码",
    "ignore system default proxy settings": "忽略系统默认代理设置",
    "ignore redirection attempts": "忽略重定向尝试",
    "ignore connection timeouts": "忽略连接超时",
    "use a proxy to connect to the target URL": "使用代理连接到目标URL",
    "proxy authentication credentials": "代理认证凭据",
    "load proxy list from a file": "从文件加载代理列表",
    "requests between change of proxy from a given list": "从给定列表更改代理之间的请求",
    "use Tor anonymity network": "使用Tor匿名网络",
    "set Tor proxy port other than default": "设置Tor代理端口而非默认值",
    "set Tor proxy type": "设置Tor代理类型",
    "check to see if Tor is used properly": "检查Tor是否正确使用",
    "delay in seconds between each HTTP request": "每个HTTP请求之间的延迟(秒)",
    "seconds to wait before timeout connection": "连接超时前等待的秒数",
    "retries when the connection timeouts": "连接超时时的重试次数",
    "retry request on regexp matching content": "当正则表达式匹配内容时重试请求",
    "randomly change value for given parameter(s)": "随机更改给定参数的值",
    "URL address to visit frequently during testing": "测试期间频繁访问的URL地址",
    "POST data to send to a safe URL": "发送到安全URL的POST数据",
    "load safe HTTP request from a file": "从文件加载安全的HTTP请求",
    "regular requests between visits to a safe URL": "访问安全URL之间的常规请求",
    "skip URL encoding of payload data": "跳过载荷数据的URL编码",
    "skip safe encoding of payload data for SOAP/XML": "跳过SOAP/XML的载荷数据安全编码",
    "parameter used to hold anti-CSRF token": "用于保存反CSRF令牌的参数",
    "URL address to visit for extraction of anti-CSRF token": "访问以提取反CSRF令牌的URL地址",
    "HTTP method to use during anti-CSRF token page visit": "访问反CSRF令牌页面时使用的HTTP方法",
    "POST data to send during anti-CSRF token page visit": "访问反CSRF令牌页面时发送的POST数据",
    "retries for anti-CSRF token retrieval": "反CSRF令牌检索的重试次数",
    "force usage of SSL/HTTPS": "强制使用SSL/HTTPS",
    "use HTTP chunked transfer encoded (POST) requests": "使用HTTP分块传输编码(POST)请求",
    "use HTTP parameter pollution method": "使用HTTP参数污染方法",
    "evaluate provided Python code before the request": "在请求前评估提供的Python代码",
    "turn on all optimization switches": "打开所有优化开关",
    "predict common queries output": "预测常见查询输出",
    "use persistent HTTP(s) connections": "使用持久HTTP(s)连接",
    "retrieve page length without actual HTTP response body": "检索页面长度而无实际HTTP响应体",
    "max number of concurrent HTTP(s) requests": "并发HTTP(s)请求的最大数量",
    "testable parameter(s)": "可测试参数",
    "skip testing for given parameter(s)": "跳过对给定参数的测试",
    "skip testing parameters that not appear to be dynamic": "跳过看起来不是动态的参数测试",
    "regexp to exclude parameters from testing": "从测试中排除参数的正则表达式",
    "select testable parameter(s) by place": "按位置选择可测试参数",
    "force back-end DBMS to provided value": "强制后端DBMS为提供的值",
    "DBMS authentication credentials": "DBMS认证凭据",
    "force back-end DBMS operating system to provided value": "强制后端DBMS操作系统为提供的值",
    "use big numbers for invalidating values": "使用大数字使值无效",
    "use logical operations for invalidating values": "使用逻辑操作使值无效",
    "use random strings for invalidating values": "使用随机字符串使值无效",
    "turn off payload casting mechanism": "关闭载荷转换机制",
    "turn off string escaping mechanism": "关闭字符串转义机制",
    "injection payload prefix string": "注入载荷前缀字符串",
    "injection payload suffix string": "注入载荷后缀字符串",
    "use given script(s) for tampering injection data": "使用给定脚本篡改注入数据",
    "level of tests to perform": "执行的测试级别",
    "risk of tests to perform": "执行的测试风险",
    "string to match when query is evaluated to True": "查询评估为True时要匹配的字符串",
    "string to match when query is evaluated to False": "查询评估为False时要匹配的字符串",
    "regexp to match when query is evaluated to True": "查询评估为True时要匹配的正则表达式",
    "HTTP code to match when query is evaluated to True": "查询评估为True时要匹配的HTTP代码",
    "perform thorough tests only if positive heuristic(s)": "仅在启发式结果为阳性时执行全面测试",
    "compare pages based only on the textual content": "仅基于文本内容比较页面",
    "compare pages based only on their titles": "仅基于标题比较页面",
    "SQL injection techniques to use": "要使用的SQL注入技术",
    "seconds to delay the DBMS response": "延迟DBMS响应的秒数",
    "disable the statistical model for detecting the delay": "禁用用于检测延迟的统计模型",
    "range of columns to test for UNION query SQL injection": "用于UNION查询SQL注入测试的列范围",
    "character to use for bruteforcing number of columns": "用于暴力破解列数的字符",
    "table to use in FROM part of UNION query SQL injection": "在UNION查询SQL注入的FROM部分中使用的表",
    "column values to use for UNION query SQL injection": "用于UNION查询SQL注入的列值",
    "domain name used for DNS exfiltration attack": "用于DNS渗漏攻击的域名",
    "resulting page URL searched for second-order response": "搜索二阶响应的结果页面URL",
    "load second-order HTTP request from file": "从文件加载二阶HTTP请求",
    "perform an extensive DBMS version fingerprint": "执行广泛的DBMS版本指纹识别",
    "retrieve everything": "检索所有内容",
    "retrieve DBMS banner": "检索DBMS横幅",
    "retrieve DBMS current user": "检索DBMS当前用户",
    "retrieve DBMS current database": "检索DBMS当前数据库",
    "retrieve DBMS server hostname": "检索DBMS服务器主机名",
    "detect if the DBMS current user is DBA": "检测DBMS当前用户是否为DBA",
    "enumerate DBMS users": "枚举DBMS用户",
    "enumerate DBMS users password hashes": "枚举DBMS用户密码哈希",
    "enumerate DBMS users privileges": "枚举DBMS用户权限",
    "enumerate DBMS users roles": "枚举DBMS用户角色",
    "enumerate DBMS databases": "枚举DBMS数据库",
    "enumerate DBMS database tables": "枚举DBMS数据库表",
    "enumerate DBMS database table columns": "枚举DBMS数据库表列",
    "enumerate DBMS schema": "枚举DBMS模式",
    "retrieve number of entries for table(s)": "检索表条目数",
    "dump DBMS database table entries": "转储DBMS数据库表条目",
    "dump all DBMS databases tables entries": "转储所有DBMS数据库表条目",
    "search column(s), table(s) and/or database name(s)": "搜索列、表和/或数据库名",
    "check for DBMS comments during enumeration": "在枚举期间检查DBMS注释",
    "retrieve SQL statements being run on DBMS": "检索在DBMS上运行的SQL语句",
    "DBMS database to enumerate": "要枚举的DBMS数据库",
    "DBMS database table(s) to enumerate": "要枚举的DBMS数据库表",
    "DBMS database table column(s) to enumerate": "要枚举的DBMS数据库表列",
    "DBMS database identifier(s) to not enumerate": "不要枚举的DBMS数据库标识符",
    "DBMS user to enumerate": "要枚举的DBMS用户",
    "exclude DBMS system databases when enumerating tables": "枚举表时排除DBMS系统数据库",
    "pivot column name": "透视列名",
    "use WHERE condition while table dumping": "转储表时使用WHERE条件",
    "first dump table entry to retrieve": "要检索的第一个转储表条目",
    "last dump table entry to retrieve": "要检索的最后一个转储表条目",
    "first query output word character to retrieve": "要检索的第一个查询输出单词字符",
    "last query output word character to retrieve": "要检索的最后一个查询输出单词字符",
    "SQL statement to be executed": "要执行的SQL语句",
    "prompt for an interactive SQL shell": "提示交互式SQL shell",
    "execute SQL statements from given file(s)": "从给定文件执行SQL语句",
    "check existence of common tables": "检查常见表的存在",
    "check existence of common columns": "检查常见列的存在",
    "check existence of common files": "检查常见文件的存在",
    "inject custom user-defined functions": "注入自定义用户定义函数",
    "local path of the shared library": "共享库的本地路径",
    "read a file from the back-end DBMS file system": "从后端DBMS文件系统读取文件",
    "write a local file on the back-end DBMS file system": "在后端DBMS文件系统上写入本地文件",
    "back-end DBMS absolute filepath to write to": "要写入的后端DBMS绝对文件路径",
    "execute an operating system command": "执行操作系统命令",
    "prompt for an interactive operating system shell": "提示交互式操作系统shell",
    "prompt for an OOB shell, Meterpreter or VNC": "提示OOB shell、Meterpreter或VNC",
    "one click prompt for an OOB shell, Meterpreter or VNC": "一键提示OOB shell、Meterpreter或VNC",
    "stored procedure buffer overflow exploitation": "存储过程缓冲区溢出利用",
    "database process user privilege escalation": "数据库进程用户权限提升",
    "local path where Metasploit Framework is installed": "Metasploit Framework安装的本地路径",
    "remote absolute path of temporary files directory": "临时文件目录的远程绝对路径",
    "read a Windows registry key value": "读取Windows注册表键值",
    "write a Windows registry key value data": "写入Windows注册表键值数据",
    "delete a Windows registry key value": "删除Windows注册表键值",
    "Windows registry key": "Windows注册表键",
    "Windows registry key value": "Windows注册表键值",
    "Windows registry key value data": "Windows注册表键值数据",
    "Windows registry key value type": "Windows注册表键值类型",
    "load session from a stored (.sqlite) file": "从存储的(.sqlite)文件加载会话",
    "log all HTTP traffic into a textual file": "将所有HTTP流量记录到文本文件",
    "abort data retrieval on empty results": "空结果时中止数据检索",
    "set predefined answers": "设置预定义答案",
    "parameter(s) containing Base64 encoded data": "包含Base64编码数据的参数",
    "use URL and filename safe Base64 alphabet (RFC 4648)": "使用URL和文件名安全的Base64字母表(RFC 4648)",
    "never ask for user input, use the default behavior": "从不询问用户输入，使用默认行为",
    "result fields having binary values": "具有二进制值的结果字段",
    "check Internet connection before assessing the target": "评估目标前检查Internet连接",
    "clean up the DBMS from sqlmap specific UDF and tables": "从sqlmap特定的UDF和表中清理DBMS",
    "crawl the website starting from the target URL": "从目标URL开始爬取网站",
    "regexp to exclude pages from crawling": "从爬取中排除页面的正则表达式",
    "delimiting character used in CSV output": "CSV输出中使用的分隔字符",
    "blind SQL injection charset": "盲SQL注入字符集",
    "store dumped data to a custom file": "将转储数据存储到自定义文件",
    "format of dumped data": "转储数据的格式",
    "character encoding used for data retrieval": "用于数据检索的字符编码",
    "display for each output the estimated time of arrival": "为每个输出显示预计到达时间",
    "flush session files for current target": "清除当前目标的会话文件",
    "parse and test forms on target URL": "解析和测试目标URL上的表单",
    "ignore query results stored in session file": "忽略存储在会话文件中的查询结果",
    "use Google dork results from specified page number": "使用指定页码的Google dork结果",
    "log all HTTP traffic into a HAR file": "将所有HTTP流量记录到HAR文件",
    "use hex conversion during data retrieval": "在数据检索期间使用十六进制转换",
    "custom output directory path": "自定义输出目录路径",
    "parse and display DBMS error messages from responses": "从响应中解析和显示DBMS错误消息",
    "use given script(s) for preprocessing (request)": "使用给定脚本进行预处理(请求)",
    "use given script(s) for postprocessing (response)": "使用给定脚本进行后处理(响应)",
    "redump entries having unknown character marker": "重新转储具有未知字符标记的条目",
    "save options to a configuration INI file": "将选项保存到配置INI文件",
    "regexp for filtering targets": "用于过滤目标的正则表达式",
    "skip heuristic detection of vulnerabilities": "跳过漏洞的启发式检测",
    "skip heuristic detection of WAF/IPS protection": "跳过WAF/IPS保护的启发式检测",
    "prefix used for temporary tables": "用于临时表的前缀",
    "select tests by payloads and/or titles": "按载荷和/或标题选择测试",
    "skip tests by payloads and/or titles": "按载荷和/或标题跳过测试",
    "run with a time limit in seconds": "以秒为单位的时间限制运行",
    "disable escaping of DBMS identifiers": "禁用DBMS标识符的转义",
    "web server document root directory": "Web服务器文档根目录",
    "use short mnemonics": "使用短助记符",
    "run host OS command(s) when SQL injection is found": "找到SQL注入时运行主机OS命令",
    "beep on question and/or when vulnerability is found": "在提问和/或发现漏洞时发出提示音",
    "check for missing (optional) sqlmap dependencies": "检查缺失的(可选)sqlmap依赖项",
    "disable console output coloring": "禁用控制台输出着色",
    "disable hash analysis on table dumps": "禁用表转储的哈希分析",
    "experimental Tkinter GUI": "实验性Tkinter GUI",
    "display list of available tamper scripts": "显示可用的篡改脚本列表",
    "disable logging to a file": "禁用记录到文件",
    "disable console output truncation": "禁用控制台输出截断",
    "work in offline mode (only use session data)": "在离线模式下工作(仅使用会话数据)",
    "safely remove all content from sqlmap data directory": "安全移除sqlmap数据目录中的所有内容",
    "location of CSV results file in multiple targets mode": "多目标模式下CSV结果文件的位置",
    "prompt for an interactive sqlmap shell": "提示交互式sqlmap shell",
    "local directory for storing temporary files": "用于存储临时文件的本地目录",
    "experimental ncurses TUI": "实验性ncurses TUI",
    "adjust options for unstable connections": "为不稳定连接调整选项",
    "update sqlmap": "更新sqlmap",
    "simple wizard interface for beginner users": "面向初学者的简单向导界面",
}


def translate_text(text):
    """使用字典翻译文本"""
    original = text
    # 保护占位符 %s, %d 等
    placeholders = []

    def save_placeholder(match):
        placeholders.append(match.group(0))
        return f"__PLACEHOLDER_{len(placeholders) - 1}__"

    # 临时替换占位符
    import re

    text = re.sub(r"%[sd]", save_placeholder, text)

    # 按长度从长到短排序键，优先匹配长短语
    for eng, chi in sorted(translations.items(), key=lambda x: len(x[0]), reverse=True):
        if eng in text:
            text = text.replace(eng, chi)

    # 恢复占位符
    for i, placeholder in enumerate(placeholders):
        text = text.replace(f"__PLACEHOLDER_{i}__", placeholder)

    # 如果文本没有变化，返回原文本
    if text == original:
        # 尝试翻译常见错误模式
        if "does not exist" in text:
            text = text.replace("does not exist", "不存在")
        elif "unable to" in text:
            text = text.replace("unable to", "无法")
        elif "specified" in text:
            text = text.replace("specified", "指定的")
        elif "file" in text and "directory" in text:
            text = text.replace("file", "文件").replace("directory", "目录")

    return text


def translate_file(filename):
    """翻译文件中的错误消息"""
    backup = filename + ".bak"

    # 创建备份
    import shutil

    shutil.copy2(filename, backup)
    print(f"已创建备份: {backup}")

    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        # 匹配 errMsg = "..." 或 errMsg += "..."
        if "errMsg" in line and (
            '="' in line or "='" in line or '+="' in line or "+='" in line
        ):
            # 使用正则表达式提取字符串内容
            import re

            # 匹配双引号字符串
            def replace_double(match):
                text = match.group(1)
                translated = translate_text(text)
                return '"' + translated + '"'

            # 匹配单引号字符串
            def replace_single(match):
                text = match.group(1)
                translated = translate_text(text)
                return "'" + translated + "'"

            # 处理双引号字符串
            line = re.sub(r'"([^"\\]*(\\.[^"\\]*)*)"', replace_double, line)
            # 处理单引号字符串
            line = re.sub(r"'([^'\\]*(\\.[^'\\]*)*)'", replace_single, line)

        new_lines.append(line)

    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(new_lines)

    print(f"已翻译 {filename}")
    print(f"原始文件已备份到 {backup}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        translate_file(sys.argv[1])
    else:
        print("用法: python translate_errmsg.py <文件路径>")
        print("例如: python translate_errmsg.py lib/core/option.py")
