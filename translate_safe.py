#!/usr/bin/env python
"""
安全翻译脚本：只翻译消息变量（infoMsg, errMsg, warnMsg, debugMsg）
避免破坏代码逻辑
"""

import re
import os
import sys

# 翻译字典 - 可以扩展
translations = {
    # controller.py
    "found a total of %d targets": "总共找到 %d 个目标",
    "checking for Internet connection": "正在检查Internet连接",
    "ignoring %sparameter '%s'": "忽略 %s参数 '%s'",
    "%sparameter '%s' appears to be dynamic": "%s参数 '%s' 似乎是动态的",
    "you can find results of scanning in multiple targets mode inside the CSV file '%s'": "您可以在CSV文件 '%s' 中找到多目标模式的扫描结果",
    # 错误消息
    "invalid choice": "无效选择",
    "unable to write to the target URL": "无法写入目标URL",
    "unable to connect to the target URL": "无法连接到目标URL",
    "unable to write to the results file '%s' ('%s'). ": "无法写入结果文件 '%s' ('%s')。 ",
    "you did not edit the configuration file properly, set ": "您没有正确编辑配置文件，请设置 ",
    "the target URL, list of targets or google dork": "目标URL、目标列表或Google dork",
    "please check your Internet connection and rerun": "请检查您的Internet连接并重新运行",
    "error occurred while executing '%s' ('%s')": "执行 '%s' 时发生错误 ('%s')",
    "no parameter(s) found for testing in the provided data ": "在提供的数据中未找到可测试的参数 ",
    "(e.g. GET parameter 'id' in 'www.site.com/index.php?id=1')": "(例如: 'www.site.com/index.php?id=1' 中的GET参数 'id')",
    "all tested parameters do not appear to be injectable.": "所有测试的参数似乎都不可注入。",
    # checks.py
    "testing connection to the target URL": "正在测试连接到目标URL",
    "testing NULL connection to the target URL": "正在测试NULL连接到目标URL",
    "testing if the target URL content is stable": "正在测试目标URL内容是否稳定",
    "target URL content is stable": "目标URL内容稳定",
    "target URL content is not stable": "目标URL内容不稳定",
    # action.py
    "retrieving databases": "正在检索数据库",
    "retrieving database names": "正在检索数据库名",
    "retrieving tables for database '%s'": "正在检索数据库 '%s' 的表",
    "retrieving columns for table '%s' in database '%s'": "正在检索数据库 '%s' 中表 '%s' 的列",
    "retrieving entries for table '%s' in database '%s'": "正在检索数据库 '%s' 中表 '%s' 的条目",
    # 常见短语
    "GET parameter": "GET参数",
    "POST parameter": "POST参数",
    "Cookie parameter": "Cookie参数",
    "User-Agent parameter": "User-Agent参数",
    "is vulnerable": "存在漏洞",
    "is not vulnerable": "不存在漏洞",
    "back-end DBMS": "后端DBMS",
    "web application technology": "Web应用技术",
    "heuristic (basic) test shows that": "启发式(基本)测试显示",
    "might be injectable": "可能可注入",
    "parameter appears to be dynamic": "参数似乎是动态的",
    "heuristic (extended) test shows that": "启发式(扩展)测试显示",
    "target URL content is not stable (i.e. content differs). sqlmap will base the page ": "目标URL内容不稳定 (即内容不同)。sqlmap将基于页面 ",
    "there was an error checking the stability of page ": "检查页面稳定性时出错 ",
    "because of lack of content. Please check the ": "因为缺少内容。请检查 ",
    "page request results (and probable errors) by ": "页面请求结果 (和可能的错误) 通过 ",
    "using higher verbosity levels": "使用更高的详细级别",
    "host '%s' does not exist": "主机 '%s' 不存在",
    "problem occurred while ": "发生问题当 ",
    "resolving a host name '%s' ('%s')": "解析主机名 '%s' ('%s')",
    "handling a host name '%s' ('%s')": "处理主机名 '%s' ('%s')",
    "unable to retrieve page content": "无法检索页面内容",
    # 更多checks.py中的消息
    "checking if the target is protected by ": "正在检查目标是否受某种 ",
    "some kind of WAF/IPS": "WAF/IPS保护",
    "possible %s casting detected (e.g. '": "检测到可能的 %s 类型转换 (例如: '",
    "') at the back-end web application": "') 在后端Web应用程序中",
    "there was an error checking the stability of page because of lack of content. Please check the page request results (and probable errors) by using higher verbosity levels": "检查页面稳定性时因缺少内容而出错。请使用更高的详细级别检查页面请求结果(和可能的错误)",
    "Empty value supplied": "提供了空值",
    # 常见操作
    "testing for SQL injection on %sparameter '%s'": "正在测试SQL注入，%s参数 '%s'",
    "skipping '%s'": "跳过 '%s'",
    "skipping %sparameter '%s'": "跳过 %s参数 '%s'",
    "skipping previously processed %sparameter '%s'": "跳过先前已处理的 %s参数 '%s'",
    "skipping randomizing %sparameter '%s'": "跳过随机化 %s参数 '%s'",
    "skipping static %sparameter '%s'": "跳过静态 %s参数 '%s'",
    "skipping anti-CSRF token parameter '%s'": "跳过反CSRF令牌参数 '%s'",
    "executing alerting shell command(s) ('%s')": "正在执行警报shell命令 ('%s')",
    # 用户交互
    "do you want to test this form? [Y/n/q] ": "您是否想要测试此表单? [Y/n/q] ",
    "do you want to skip further tests involving it? [Y/n]": "您是否想要跳过涉及它的进一步测试? [Y/n]",
    "Edit %s data [默认: %s]%s: ": "编辑 %s 数据 [默认: %s]%s: ",
    # 通用短语
    "Press Enter to continue...": "按Enter键继续...",
    "Type 'q' and press Enter to quit: ": "输入 'q' 并按Enter退出: ",
    "Type 'y' or 'Y' for yes, any other key for no: ": "输入 'y' 或 'Y' 表示是, 其他键表示否: ",
    # 技术术语（保持不翻译）
    "SQL injection": "SQL注入",
    "WAF": "WAF",
    "IPS": "IPS",
    "CSRF": "CSRF",
    # 来自connect.py
    "page not found (%d)": "页面未找到 (%d)",
    # 来自checks.py
    "it is not recommended to continue in this kind of cases. Do you want to quit and make sure that everything is set up properly? [Y/n] ": "在这种情况下不建议继续。您是否想要退出并确保所有设置正确? [Y/n] ",
    # 其他常见错误消息
    "unable to connect to the target URL (%d - %s)": "无法连接到目标URL (%d - %s)",
    "HTTP error codes detected during run:": "运行期间检测到HTTP错误代码:",
    "(%d) - %d times": "(%d) - %d 次",
    # 来自common.py
    "it looks like the back-end DBMS is '%s'": "看起来后端DBMS是 '%s'",
    "problem occurred while loading cookies from file '%s'": "从文件 '%s' 加载cookie时发生问题",
    "loading cookies from file '%s'": "从文件 '%s' 加载cookie",
    "problem occurred while ": "发生问题当 ",
    "loading cookies from file": "从文件加载cookie",
    "it looks like the back-end DBMS is": "看起来后端DBMS是",
    "HTTP error codes detected during run:\\n": "运行期间检测到HTTP错误代码:\\n",
    "sqlmap previously fingerprinted back-end DBMS as": "sqlmap先前指纹识别后端DBMS为",
    "sqlmap previously fingerprinted back-end DBMS": "sqlmap先前指纹识别后端DBMS",
    "using '%s' as web server document root": "使用 '%s' 作为Web服务器文档根目录",
    "retrieved the web server document root: '%s'": "检索到Web服务器文档根目录: '%s'",
    "unable to automatically retrieve the web server": "无法自动检索Web服务器",
    "retrieved web server absolute paths:": "检索到Web服务器绝对路径:",
    "unable to automatically parse any web server path": "无法自动解析任何Web服务器路径",
    "back-end DBMS": "后端DBMS",
    "web server": "Web服务器",
    "operating system": "操作系统",
    # 更多常见短语
    "starting @": "开始于 @",
    "ending @": "结束于 @",
    "legal disclaimer:": "法律声明:",
    "Usage of sqlmap for attacking targets without prior mutual consent is illegal.": "未经事先双方同意使用sqlmap攻击目标是违法的。",
    "It is the end user's responsibility to obey all applicable local, state and federal laws.": "最终用户有责任遵守所有适用的地方、州和联邦法律。",
    "Developers assume no liability and are not responsible for any misuse or damage caused by this program": "开发者不承担任何责任，也不对本程序的任何误用或造成的损害负责",
    # 状态消息
    "checking if the target is protected by": "正在检查目标是否受",
    "target appears to be protected by some kind of WAF/IPS": "目标似乎受某种WAF/IPS保护",
    "target does not appear to be protected by a WAF/IPS": "目标似乎不受WAF/IPS保护",
    # 技术术语
    "back-end DBMS": "后端DBMS",
    "web server": "Web服务器",
    "web application": "Web应用程序",
    "operating system": "操作系统",
    # 操作提示
    "you are advised to try a switch '--no-cast' and/or '--no-escape'": "建议您尝试开关 '--no-cast' 和/或 '--no-escape'",
    "you are advised to rerun with '--level=3' and/or '--risk=2' switches": "建议您使用 '--level=3' 和/或 '--risk=2' 开关重新运行",
    # checks.py中的更多消息
    "it looks like the back-end DBMS is '%s'": "看起来后端DBMS是 '%s'",
    "it is recommended to perform": "建议执行",
    "skipping test '%s' because": "跳过测试 '%s' 因为",
    "skipping test '%s' because the user": "跳过测试 '%s' 因为用户",
    "skipping test '%s' because user": "跳过测试 '%s' 因为用户",
    "skipping test '%s' because its": "跳过测试 '%s' 因为其",
    "skipping test '%s' because the heuristic": "跳过测试 '%s' 因为启发式",
    "skipping test '%s' because the risk (%d)": "跳过测试 '%s' 因为风险(%d)",
    "skipping test '%s' because the level (%d)": "跳过测试 '%s' 因为级别(%d)",
    "skipping test '%s' because the clauses": "跳过测试 '%s' 因为子句",
    # controller.py中的消息
    "changes made by tampering scripts are not": "篡改脚本所做的更改不会",
    "changes made by HTTP parameter pollution are not": "HTTP参数污染所做的更改不会",
    "no connection detected": "未检测到连接",
    "testing URL '%s'": "正在测试URL '%s'",
    # common.py中的消息
    "there appears to be a high probability that": "似乎有很高的可能性",
    "invalid value": "无效值",
    "invalid value. Valid values are 1 and 2": "无效值。有效值为1和2",
    "what is the back-end database management system architecture?": "后端数据库管理系统架构是什么?",
    "it appears that you have provided tainted parameter values": "似乎您提供了受污染的参数值",
    "provided parameters '%s'": "提供的参数 '%s'",
    "provided parameter '%s'": "提供的参数 '%s'",
    "parameter '%s' does not contain": "参数 '%s' 不包含",
    # option.py中的消息
    "parsing targets list from '%s'": "正在从 '%s' 解析目标列表",
    "sqlmap parsed %d": "sqlmap解析了 %d",
    "parsing HTTP request from '%s'": "正在从 '%s' 解析HTTP请求",
    "specified file '%s'": "指定的文件 '%s'",
    "specified second-order HTTP request file '%s'": "指定的二阶HTTP请求文件 '%s'",
    "parsing second-order HTTP request from '%s'": "正在从 '%s' 解析二阶HTTP请求",
    "parsing multiple targets list from '%s'": "正在从 '%s' 解析多目标列表",
    "the specified bulk file": "指定的批量文件",
    "no usable links found (with GET parameters)": "未找到可用的链接(包含GET参数)",
    "no forms found": "未找到表单",
    "setting the DBMS authentication credentials": "正在设置DBMS身份验证凭据",
    "DBMS authentication credentials value must be in format": "DBMS身份验证凭据值必须为格式",
    "setting the takeover out-of-band functionality": "正在设置带外接管功能",
    # connect.py中的消息
    "changing proxy": "正在更改代理",
    "most likely web server instance hasn't recovered yet": "很可能Web服务器实例尚未恢复",
    "please make sure that you have": "请确保您已",
    "large response detected. This could take a while": "检测到大响应。这可能需要一些时间",
    "got HTML meta refresh header": "获取到HTML meta刷新头",
    "got Javascript redirect logic": "获取到Javascript重定向逻辑",
    "got a refresh intent": "获取到刷新意图",
    "aborting due to detected HTTP code '%d'": "由于检测到HTTP代码 '%d' 而中止",
    "not authorized, try to provide right HTTP": "未授权，请提供正确的HTTP",
    "turning off HTTP chunked transfer encoding": "正在关闭HTTP分块传输编码",
    "request URI is marked as too long by the target": "请求URI被目标标记为过长",
    # 更多通用短语
    "is required": "是必需的",
    "must be": "必须是",
    "could not": "无法",
    "should be": "应该是",
    "has been": "已被",
    "have been": "已被",
    "are not": "不是",
    "does not": "不",
    "does not appear": "似乎不",
    "does not contain": "不包含",
    "does not seem": "似乎不",
    "appears to be": "似乎是",
    "appears to have": "似乎有",
    "target appears": "目标似乎",
    "parameter appears": "参数似乎",
    "value appears": "值似乎",
    # 技术短语
    "out-of-band": "带外",
    "second-order": "二阶",
    "authentication credentials": "身份验证凭据",
    "transfer encoding": "传输编码",
    "refresh header": "刷新头",
    "redirect logic": "重定向逻辑",
    "bulk file": "批量文件",
    "tainted parameter": "受污染的参数",
    "database management system": "数据库管理系统",
    "system architecture": "系统架构",
    # 基于analyze_translations.py分析添加的新条目
    # 高频单词（注释掉，因为它们会产生不自然的翻译）
    # "option": "选项",
    # "with": "使用",
    # "HTTP": "HTTP",
    # "switch": "开关",
    # "incompatible": "不兼容",
    # "invalid": "无效",
    # "target": "目标",
    # "provided": "提供的",
    # "setting": "设置",
    # "file": "文件",
    # "requires": "需要",
    # "connection": "连接",
    # "parameter": "参数",
    # "sqlmap": "sqlmap",
    # "proxy": "代理",
    # "usage": "用法",
    # "that": "那个",
    # "authentication": "身份验证",
    # "detected": "检测到",
    # "value": "值",
    # "there": "那里",
    # "header": "头",
    # "using": "使用",
    # "appears": "似乎",
    # "can't": "不能",
    # "regular": "常规",
    # "found": "找到",
    # 完整短语
    "changes made by tampering scripts are not": "篡改脚本所做的更改不会",
    "changes made by HTTP parameter pollution are not": "HTTP参数污染所做的更改不会",
    "no connection detected": "未检测到连接",
    "testing URL '%s'": "正在测试URL '%s'",
    "there appears to be a high probability that": "似乎有很高的可能性",
    "invalid value": "无效值",
    "invalid value. Valid values are 1 and 2": "无效值。有效值为1和2",
    "what is the back-end database management system architecture?": "后端数据库管理系统架构是什么?",
    "it appears that you have provided tainted parameter values": "似乎您提供了受污染的参数值",
    "provided parameters '%s'": "提供的参数 '%s'",
    "provided parameter '%s'": "提供的参数 '%s'",
    "parameter '%s' does not contain": "参数 '%s' 不包含",
    "parsing targets list from '%s'": "正在从 '%s' 解析目标列表",
    "sqlmap parsed %d": "sqlmap解析了 %d",
    "parsing HTTP request from '%s'": "正在从 '%s' 解析HTTP请求",
    "specified file '%s'": "指定的文件 '%s'",
    "specified second-order HTTP request file '%s'": "指定的二阶HTTP请求文件 '%s'",
    "parsing second-order HTTP request from '%s'": "正在从 '%s' 解析二阶HTTP请求",
    "parsing multiple targets list from '%s'": "正在从 '%s' 解析多目标列表",
    "the specified bulk file": "指定的批量文件",
    "no usable links found (with GET parameters)": "未找到可用的链接(包含GET参数)",
    "no forms found": "未找到表单",
    "setting the DBMS authentication credentials": "正在设置DBMS身份验证凭据",
    "DBMS authentication credentials value must be in format": "DBMS身份验证凭据值必须为格式",
    "setting the takeover out-of-band functionality": "正在设置带外接管功能",
    "changing proxy": "正在更改代理",
    "most likely web server instance hasn't recovered yet": "很可能Web服务器实例尚未恢复",
    "please make sure that you have": "请确保您已",
    "large response detected. This could take a while": "检测到大响应。这可能需要一些时间",
    "got HTML meta refresh header": "获取到HTML meta刷新头",
    "got Javascript redirect logic": "获取到Javascript重定向逻辑",
    "got a refresh intent": "获取到刷新意图",
    "aborting due to detected HTTP code '%d'": "由于检测到HTTP代码 '%d' 而中止",
    "not authorized, try to provide right HTTP": "未授权，请提供正确的HTTP",
    "turning off HTTP chunked transfer encoding": "正在关闭HTTP分块传输编码",
    "request URI is marked as too long by the target": "请求URI被目标标记为过长",
    # 更多checks.py中的消息
    "it looks like the back-end DBMS is '%s'": "看起来后端DBMS是 '%s'",
    "it is recommended to perform": "建议执行",
    # 更多controller.py中的消息
    "ignoring %sparameter '%s'": "忽略 %s参数 '%s'",
    "%sparameter '%s' appears to be dynamic": "%s参数 '%s' 似乎是动态的",
    "found a total of %d targets": "总共找到 %d 个目标",
    "checking for Internet connection": "正在检查Internet连接",
    "you can find results of scanning in multiple targets mode inside the CSV file '%s'": "您可以在CSV文件 '%s' 中找到多目标模式的扫描结果",
    # 更多通用短语
    "must be specified": "必须指定",
    "is required": "是必需的",
    "must be": "必须是",
    "could not": "无法",
    "should be": "应该是",
    "has been": "已被",
    "have been": "已被",
    "are not": "不是",
    "does not": "不",
    "does not appear": "似乎不",
    "does not contain": "不包含",
    "does not seem": "似乎不",
    "appears to be": "似乎是",
    "appears to have": "似乎有",
    "target appears": "目标似乎",
    "parameter appears": "参数似乎",
    "value appears": "值似乎",
    # 组合短语
    "option '--%s'": "选项 '--%s'",
    "with option": "使用选项",
    "HTTP parameter": "HTTP参数",
    "switch '--%s'": "开关 '--%s'",
    "incompatible with": "与...不兼容",
    "invalid value for": "无效值对于",
    "target URL": "目标URL",
    "provided value": "提供的值",
    "setting option": "设置选项",
    "file '%s'": "文件 '%s'",
    "requires option": "需要选项",
    "connection to": "连接到",
    "parameter '%s'": "参数 '%s'",
    "sqlmap version": "sqlmap版本",
    "proxy server": "代理服务器",
    "usage example": "用法示例",
    "that the": "那个",
    "authentication cookie": "身份验证cookie",
    "detected WAF": "检测到的WAF",
    "value '%s'": "值 '%s'",
    "there is": "有",
    "header '%s'": "头 '%s'",
    "using option": "使用选项",
    "appears to": "似乎要",
    "can't connect": "无法连接",
    "regular expression": "正则表达式",
    "found %d": "找到 %d",
    # 基于最新分析添加的短语
    "it looks like the": "看起来",
    "skipping test": "跳过测试",
    "unable to": "无法",
    "no space left on output device": "输出设备空间不足",
    "permission denied": "权限被拒绝",
    "you need to run sqlmap as an administrator": "您需要以管理员身份运行sqlmap",
    "got HTTP error code": "获取到HTTP错误代码",
    "connection was forcibly closed": "连接被强制关闭",
    "connection timed out": "连接超时",
    "connection reset": "连接重置",
    "there has been a problem": "存在问题",
    "there was an error": "发生错误",
    "there is no": "没有",
    "there are no": "没有",
    "can't be": "不能",
    "does not exist": "不存在",
    "does not support": "不支持",
    "is not supported": "不支持",
    "is required": "是必需的",
    "must be specified": "必须指定",
    "must be provided": "必须提供",
    "please provide": "请提供",
    "please check": "请检查",
    "please make sure": "请确保",
    "make sure that": "确保",
    "check if": "检查是否",
    "testing if": "正在测试是否",
    "retrieved the": "检索到",
    "retrieved web server": "检索到Web服务器",
    "web server document root": "Web服务器文档根目录",
    "absolute paths": "绝对路径",
    "third-party library": "第三方库",
    "third-party module": "第三方模块",
    "Metasploit Framework": "Metasploit框架",
    "loading cookies": "加载cookies",
    "loading random": "加载随机",
    "invalid regular expression": "无效的正则表达式",
    "invalid format": "无效格式",
    "invalid character": "无效字符",
    "invalid URL": "无效URL",
    "invalid target URL": "无效目标URL",
    "invalid value for option": "选项的无效值",
    "option is incompatible with": "选项与...不兼容",
    "switch is incompatible with": "开关与...不兼容",
    "requires usage of": "需要使用",
    "requires option": "需要选项",
    "requires switch": "需要开关",
    "is incompatible with": "与...不兼容",
    "can't be empty": "不能为空",
    "can't be found": "找不到",
    "can't be resolved": "无法解析",
    "can't connect": "无法连接",
    "can't establish connection": "无法建立连接",
    "can't parse": "无法解析",
    "can't read": "无法读取",
    "can't write": "无法写入",
    "can't retrieve": "无法检索",
    "can't access": "无法访问",
    "can't load": "无法加载",
    "can't open": "无法打开",
    "can't resolve": "无法解析",
    "checking for": "正在检查",
    "checking if": "正在检查是否",
    "testing for": "正在测试",
    "testing if": "正在测试是否",
    "parsing targets list": "正在解析目标列表",
    "parsing HTTP request": "正在解析HTTP请求",
    "parsing second-order": "正在解析二阶",
    "parsing multiple targets": "正在解析多目标",
    "setting the": "正在设置",
    "setting up": "正在设置",
    "setting file": "正在设置文件",
    "setting option": "正在设置选项",
    "setting proxy": "正在设置代理",
    "setting HTTP header": "正在设置HTTP头",
    "setting authentication": "正在设置身份验证",
    "setting timeout": "正在设置超时",
    "setting directory": "正在设置目录",
    "setting Tor": "正在设置Tor",
    "setting DNS": "正在设置DNS",
    "setting temporary": "正在设置临时",
    "setting random": "正在设置随机",
    "setting configuration": "正在设置配置",
    "using generated": "使用生成的",
    "using environment": "使用环境",
    "using option": "使用选项",
    "using switch": "使用开关",
    "using proxy": "使用代理",
    "using Tor": "使用Tor",
    "using '%s' as": "使用 '%s' 作为",
    "found %d results": "找到 %d 个结果",
    "found %d targets": "找到 %d 个目标",
    "found %d links": "找到 %d 个链接",
    "found %d forms": "找到 %d 个表单",
    "no usable links found": "未找到可用的链接",
    "no forms found": "未找到表单",
    "no valid cookies found": "未找到有效的cookies",
    "no injection data available": "无注入数据可用",
    "no connection detected": "未检测到连接",
    "no parameter(s) found": "未找到参数",
    "no space left": "空间不足",
    "no valid cookies": "无有效的cookies",
    "no valid value": "无有效值",
    "parameter does not contain": "参数不包含",
    "parameter appears to be": "参数似乎是",
    "parameter is dynamic": "参数是动态的",
    "parameter is not dynamic": "参数不是动态的",
    "parameter is vulnerable": "参数存在漏洞",
    "parameter is not vulnerable": "参数不存在漏洞",
    "parameter might be injectable": "参数可能可注入",
    "parameter length": "参数长度",
    "parameter values": "参数值",
    "HTTP error code": "HTTP错误代码",
    "HTTP error codes": "HTTP错误代码",
    "HTTP parameter pollution": "HTTP参数污染",
    "HTTP authentication": "HTTP身份验证",
    "HTTP header": "HTTP头",
    "HTTP request": "HTTP请求",
    "HTTP response": "HTTP响应",
    "HTTP chunked transfer encoding": "HTTP分块传输编码",
    "HTTP(s) proxy": "HTTP(s)代理",
    "SOCKS proxy": "SOCKS代理",
    "Tor proxy": "Tor代理",
    "Tor connection": "Tor连接",
    "Tor SOCKS proxy": "Tor SOCKS代理",
    "Tor HTTP proxy": "Tor HTTP代理",
    "check Tor connection": "检查Tor连接",
    "establish connection with": "与...建立连接",
    "establish connection to": "建立连接到",
    # 基于checks.py中的部分翻译消息添加
    "后端DBMS is": "后端DBMS是",
    "is not included by the given filter": "未包含在给定的过滤器中",
    "is included by the given skip filter": "包含在给定的跳过过滤器中",
    "its declared DBMS is different than provided": "其声明的DBMS与提供的不同",
    "its declared DBMS is different than identified": "其声明的DBMS与识别的不同",
    "name/vector/DBMS is not included": "名称/向量/DBMS未包含",
    "name/vector/DBMS is included": "名称/向量/DBMS包含",
    "Do you want to skip test payloads specific for other DBMSes? [Y/n]": "您是否想跳过特定于其他DBMS的测试负载? [Y/n]",
    "skipping to the next target": "跳转到下一个目标",
    # 常见连接错误消息
    "connection was forcibly closed": "连接被强制关闭",
    "connection timed out": "连接超时",
    "connection reset": "连接重置",
    "unable to connect to the target URL": "无法连接到目标URL",
    "unable to connect to the target URL (%d - %s)": "无法连接到目标URL (%d - %s)",
    # 更多常见短语
    "couldn't write to the": "无法写入到",
    "when flushing dump data": "当刷新转储数据时",
    "no usable links found": "未找到可用的链接",
    "no usable links found (with GET parameters)": "未找到可用的链接(包含GET参数)",
    "sqlmap parsed %d": "sqlmap解析了 %d",
    "specified file '%s'": "指定的文件 '%s'",
    "specified second-order HTTP request file '%s'": "指定的二阶HTTP请求文件 '%s'",
    "the specified bulk file": "指定的批量文件",
    "parsing targets list from '%s'": "正在从 '%s' 解析目标列表",
    "parsing HTTP request from '%s'": "正在从 '%s' 解析HTTP请求",
    "parsing second-order HTTP request from '%s'": "正在从 '%s' 解析二阶HTTP请求",
    "parsing multiple targets list from '%s'": "正在从 '%s' 解析多目标列表",
    "using '%s' as Web server document root": "使用 '%s' 作为Web服务器文档根目录",
    "retrieved the Web server document root: '%s'": "检索到Web服务器文档根目录: '%s'",
    "retrieved Web server absolute paths:": "检索到Web服务器绝对路径:",
    "unable to automatically retrieve the Web server": "无法自动检索Web服务器",
    "unable to automatically parse any Web server path": "无法自动解析任何Web服务器路径",
    "using generated directory list: %s": "使用生成的目录列表: %s",
    "provided parameter '%s'": "提供的参数 '%s'",
    "provided parameters '%s'": "提供的参数 '%s'",
    "parameter '%s' does not contain": "参数 '%s' 不包含",
    # 技术术语和短语
    "back-end DBMS": "后端DBMS",
    "Web server": "Web服务器",
    "document root": "文档根目录",
    "absolute paths": "绝对路径",
    "third-party library": "第三方库",
    "third-party module": "第三方模块",
    "Metasploit Framework": "Metasploit框架",
    "requires third-party module": "需要第三方模块",
    "requires third-party library": "需要第三方库",
    "requires Python": "需要Python",
    "loading cookies from": "正在从...加载cookies",
    "loading random": "正在加载随机",
    "no valid cookies found": "未找到有效的cookies",
    "no valid cookies": "无有效的cookies",
    "couldn't write": "无法写入",
    "permission denied": "权限被拒绝",
    "no space left on output device": "输出设备空间不足",
    "you need to run sqlmap as an administrator": "您需要以管理员身份运行sqlmap",
    "got HTTP error code": "获取到HTTP错误代码",
    "page not found (%d)": "页面未找到 (%d)",
    "not authorized": "未授权",
    "try to provide right HTTP": "请尝试提供正确的HTTP",
    "turning off HTTP chunked transfer encoding": "正在关闭HTTP分块传输编码",
    "request URI is marked as too long": "请求URI被标记为过长",
    "invalid URL address used": "使用了无效的URL地址",
    "most likely web server instance hasn't recovered yet": "很可能Web服务器实例尚未恢复",
    "please make sure that you have": "请确保您已",
    "large response detected": "检测到大响应",
    "got HTML meta refresh header": "获取到HTML meta刷新头",
    "got Javascript redirect logic": "获取到Javascript重定向逻辑",
    "got a refresh intent": "获取到刷新意图",
    "aborting due to detected HTTP code": "由于检测到HTTP代码而中止",
    # 控制器消息
    "changes made by tampering scripts are not": "篡改脚本所做的更改不会",
    "changes made by HTTP parameter pollution are not": "HTTP参数污染所做的更改不会",
    "no connection detected": "未检测到连接",
    "testing URL '%s'": "正在测试URL '%s'",
    "found a total of %d targets": "总共找到 %d 个目标",
    "checking for Internet connection": "正在检查Internet连接",
    "you can find results of scanning in multiple targets mode inside the CSV file '%s'": "您可以在CSV文件 '%s' 中找到多目标模式的扫描结果",
    # checks.py中的debugMsg翻译
    "provided custom column range %s": "提供了自定义列范围 %s",
    "specified testing of only": "指定仅测试",
    "the payload for %s has already been identified": "%s 的负载已被识别",
    "name/vector/DBMS is not included by the given filter": "名称/向量/DBMS未包含在给定的过滤器中",
    "name/vector/DBMS is included by the given skip filter": "名称/向量/DBMS包含在给定的跳过过滤器中",
    "its declared DBMS is different than provided": "其声明的DBMS与提供的不同",
    "its declared DBMS is different than identified": "其声明的DBMS与识别的不同",
    "tests showed that the back-end DBMS could be '%s'": "测试显示后端DBMS可能是 '%s'",
    "is higher than the provided (%d)": "高于提供的(%d)",
    "differ from the clause already identified": "与已识别的子句不同",
    "provided a specific character, %s": "提供了特定字符, %s",
    "constraining mechanisms": "约束机制",
    "because NULL connection used": "因为使用了NULL连接",
    "support because of string checking": "由于字符串检查而支持",
    "support because of regex checking": "由于正则表达式检查而支持",
    # 更多常见短语
    "unable to automatically retrieve": "无法自动检索",
    "unable to automatically parse": "无法自动解析",
    "automatically retrieve": "自动检索",
    "automatically parse": "自动解析",
    "used the given answer": "使用了给定的答案",
    "used the default behavior": "使用了默认行为",
    "running in batch mode": "在批处理模式下运行",
    "no usable links found": "未找到可用的链接",
    "no usable links found (with GET parameters)": "未找到可用的链接(包含GET参数)",
    "sqlmap parsed %d": "sqlmap解析了 %d",
    "specified file '%s'": "指定的文件 '%s'",
    "specified second-order HTTP request file '%s'": "指定的二阶HTTP请求文件 '%s'",
    "the specified bulk file": "指定的批量文件",
    "parsing targets list from '%s'": "正在从 '%s' 解析目标列表",
    "parsing HTTP request from '%s'": "正在从 '%s' 解析HTTP请求",
    "parsing second-order HTTP request from '%s'": "正在从 '%s' 解析二阶HTTP请求",
    "parsing multiple targets list from '%s'": "正在从 '%s' 解析多目标列表",
    "using '%s' as Web server document root": "使用 '%s' 作为Web服务器文档根目录",
    "retrieved the Web server document root: '%s'": "检索到Web服务器文档根目录: '%s'",
    "retrieved Web server absolute paths:": "检索到Web服务器绝对路径:",
    "using generated directory list: %s": "使用生成的目录列表: %s",
    "provided parameter '%s'": "提供的参数 '%s'",
    "provided parameters '%s'": "提供的参数 '%s'",
    "parameter '%s' does not contain": "参数 '%s' 不包含",
    "sqlmap previously fingerprinted back-end DBMS as": "sqlmap先前指纹识别后端DBMS为",
    "sqlmap previously fingerprinted back-end DBMS": "sqlmap先前指纹识别后端DBMS",
    "loading cookies from": "正在从...加载cookies",
    "loading random HTTP User-Agent header(s) from": "正在从...加载随机HTTP User-Agent头",
    "unable to read HTTP User-Agent header": "无法读取HTTP User-Agent头",
    "no valid cookies found": "未找到有效的cookies",
    "no valid cookies": "无有效的cookies",
    "couldn't write to the": "无法写入到",
    "when flushing dump data": "当刷新转储数据时",
    "IPv6 communication is not supported": "不支持IPv6通信",
    "sqlmap is not able to check if you are running it": "sqlmap无法检查您是否正在运行它",
    "too many 4xx and/or 5xx HTTP error codes": "太多4xx和/或5xx HTTP错误代码",
    "reflective value(s) found and filtering out": "找到反射值并过滤掉",
    "frames detected containing attacked parameter values": "检测到包含被攻击参数值的框架",
    "mnemonic '%s' can't be resolved to any parameter name": "助记符 '%s' 无法解析为任何参数名称",
    "mnemonic '%s' can't be resolved": "助记符 '%s' 无法解析",
    "mnemonic '%s' requires value of type '%s'": "助记符 '%s' 需要类型为 '%s' 的值",
    "can't parse forms as the page content appears to be blank": "无法解析表单，因为页面内容似乎是空白的",
    "there has been a problem while": "当...时出现问题",
    "there were no forms found at the given target URL": "在给定的目标URL未找到表单",
    "switch/option '%s' is obsolete": "开关/选项 '%s' 已过时",
    "switch/option '%s' is deprecated": "开关/选项 '%s' 已弃用",
    "there is a known Python issue": "存在已知的Python问题",
    "temporary switching to charset": "临时切换到字符集",
    "invalid format of a request file": "请求文件格式无效",
    "invalid regular expression '%s' ('%s')": "无效的正则表达式 '%s' ('%s')",
    # 更多常见短语
    "因为用户": "因为用户",
    "因为其": "因为其",
    "因为启发式": "因为启发式",
    "因为风险(%d)": "因为风险(%d)",
    "因为级别(%d)": "因为级别(%d)",
    "因为子句": "因为子句",
    "跳过测试 '%s'": "跳过测试 '%s'",
    "跳过测试 '%s' 因为用户": "跳过测试 '%s' 因为用户",
    "跳过测试 '%s' 因为其": "跳过测试 '%s' 因为其",
    "跳过测试 '%s' 因为": "跳过测试 '%s' 因为",
    "跳过测试 '%s' 因为启发式": "跳过测试 '%s' 因为启发式",
    "跳过测试 '%s' 因为风险(%d)": "跳过测试 '%s' 因为风险(%d)",
    "跳过测试 '%s' 因为级别(%d)": "跳过测试 '%s' 因为级别(%d)",
    "跳过测试 '%s' 因为子句": "跳过测试 '%s' 因为子句",
    "target URL page content": "目标URL页面内容",
    "the target URL page content": "目标URL页面内容",
    "which does not have any match within the target URL raw response": "在目标URL原始响应中没有任何匹配",
    "is protected by some kind of WAF/IPS": "受某种WAF/IPS保护",
    "there is at least one other (potential)": "至少有一个其他(潜在的)",
    "parameter '%s' is a false positive": "参数 '%s' 是误报",
    "only basic UNION tests if there is not": "仅基本UNION测试如果没有",
    "back-end DBMS. You can try to": "后端DBMS。您可以尝试",
    "resolving a host name '%s' ('%s')": "解析主机名 '%s' ('%s')",
    "handling a host name '%s' ('%s')": "处理主机名 '%s' ('%s')",
    "missing remote connection details": "缺少远程连接详细信息",
    "requires Python": "需要Python",
    "requires third-party module": "需要第三方模块",
    "requires third-party library": "需要第三方库",
    "you need to run sqlmap as an administrator": "您需要以管理员身份运行sqlmap",
    "no usable links found": "未找到可用的链接",
    "no usable links found (with GET parameters)": "未找到可用的链接(包含GET参数)",
    "sqlmap parsed %d": "sqlmap解析了 %d",
    "specified file '%s'": "指定的文件 '%s'",
    "specified second-order HTTP request file '%s'": "指定的二阶HTTP请求文件 '%s'",
    "the specified bulk file": "指定的批量文件",
    "parsing targets list from '%s'": "正在从 '%s' 解析目标列表",
    "parsing HTTP request from '%s'": "正在从 '%s' 解析HTTP请求",
    "parsing second-order HTTP request from '%s'": "正在从 '%s' 解析二阶HTTP请求",
    "parsing multiple targets list from '%s'": "正在从 '%s' 解析多目标列表",
}


def translate_string(text):
    """翻译单个字符串，保护占位符"""
    original = text
    # 按长度从长到短排序，优先匹配长短语
    for eng, chi in sorted(translations.items(), key=lambda x: len(x[0]), reverse=True):
        # 处理换行符：字典中的\n需要匹配字面量\n
        eng_escaped = eng.replace("\\n", "\n")

        # 如果不包含空格，使用单词边界匹配
        if " " not in eng_escaped:
            # 使用正则表达式进行单词边界匹配
            pattern = r"\b" + re.escape(eng_escaped) + r"\b"
            if re.search(pattern, text):
                text = re.sub(pattern, chi, text)
        else:
            # 对于短语，直接搜索
            if eng_escaped in text:
                text = text.replace(eng_escaped, chi)
            elif eng in text:
                text = text.replace(eng, chi)
    return text if text != original else original


def process_file(filename):
    """处理单个文件"""
    print(f"处理文件: {filename}")

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 匹配消息变量赋值：infoMsg = "..." 或 errMsg = '...' 等
    # 支持多行拼接（+=）
    pattern = r'(infoMsg|errMsg|warnMsg|debugMsg|msg)\s*=\s*"([^"\\]*(\\.[^"\\]*)*)"'

    def replace_match(match):
        var_name = match.group(1)
        old_text = match.group(2)
        # 翻译文本
        new_text = translate_string(old_text)
        if new_text != old_text:
            print(f"  翻译 {var_name}: {old_text[:60]}... -> {new_text[:60]}...")
            return f'{var_name} = "{new_text}"'
        else:
            return match.group(0)

    # 处理双引号字符串
    new_content = re.sub(pattern, replace_match, content)

    # 处理单引号字符串
    pattern2 = r"(infoMsg|errMsg|warnMsg|debugMsg|msg)\s*=\s*'([^'\\]*(\\.[^'\\]*)*)'"

    def replace_match2(match):
        var_name = match.group(1)
        old_text = match.group(2)
        new_text = translate_string(old_text)
        if new_text != old_text:
            print(f"  翻译 {var_name}: {old_text[:60]}... -> {new_text[:60]}...")
            return f"{var_name} = '{new_text}'"
        else:
            return match.group(0)

    new_content = re.sub(pattern2, replace_match2, new_content)

    # 处理多行拼接（+=）
    # 处理 += 操作符
    pattern3 = r'(infoMsg|errMsg|warnMsg|debugMsg|msg)\s*\+=\s*"([^"\\]*(\\.[^"\\]*)*)"'

    def replace_match3(match):
        var_name = match.group(1)
        old_text = match.group(2)
        # 翻译文本
        new_text = translate_string(old_text)
        if new_text != old_text:
            print(f"  翻译 {var_name} (+=): {old_text[:60]}... -> {new_text[:60]}...")
            return f'{var_name} += "{new_text}"'
        else:
            return match.group(0)

    new_content = re.sub(pattern3, replace_match3, new_content)

    # 处理单引号的 +=
    pattern4 = r"(infoMsg|errMsg|warnMsg|debugMsg|msg)\s*\+=\s*'([^'\\]*(\\.[^'\\]*)*)'"

    def replace_match4(match):
        var_name = match.group(1)
        old_text = match.group(2)
        new_text = translate_string(old_text)
        if new_text != old_text:
            print(f"  翻译 {var_name} (+=): {old_text[:60]}... -> {new_text[:60]}...")
            return f"{var_name} += '{new_text}'"
        else:
            return match.group(0)

    new_content = re.sub(pattern4, replace_match4, new_content)

    if new_content != content:
        # 备份原文件
        backup = filename + ".safe.bak"
        if not os.path.exists(backup):
            import shutil

            shutil.copy2(filename, backup)
            print(f"  已创建备份: {backup}")

        # 写入新内容
        with open(filename, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"  已更新文件")
    else:
        print(f"  无需更改")


def main():
    if len(sys.argv) > 1:
        files = sys.argv[1:]
    else:
        # 默认处理关键文件
        files = [
            "lib/controller/controller.py",
            "lib/controller/checks.py",
            "lib/controller/action.py",
            "lib/core/common.py",
        ]

    for file in files:
        if os.path.exists(file):
            process_file(file)
        else:
            print(f"文件不存在: {file}")


if __name__ == "__main__":
    main()
