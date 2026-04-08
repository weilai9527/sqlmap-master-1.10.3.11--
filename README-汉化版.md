# sqlmap 汉化版

![sqlmap 汉化版](https://i.imgur.com/fe85aVR.png)

[![Python 2.7|3.x](https://img.shields.io/badge/python-2.7|3.x-yellow.svg)](https://www.python.org/) [![汉化进度](https://img.shields.io/badge/汉化进度-66.6%25-green.svg)](#汉化进度) [![最后更新](https://img.shields.io/badge/最后更新-2026年4月8日-blue.svg)](#)

## 📖 简介

这是 sqlmap 的中文汉化版本，旨在为中文用户提供更好的使用体验。本汉化版对 sqlmap 的用户界面、错误消息、帮助文本等进行了全面中文化处理，同时保持了与官方版本完全相同的功能。

**核心特点**:
- ✅ 命令行帮助完全中文化
- ✅ 运行时错误消息和提示中文化
- ✅ 保持所有技术术语不变
- ✅ 100% 功能兼容官方版本
- ✅ 支持 Python 2.7 和 3.x

## 🚀 快速开始

### 安装要求
- Python 2.7 或 3.x
- 支持 UTF-8 编码的终端

### 基本使用
```bash
# 查看中文帮助
python sqlmap.py --help

# 查看详细帮助
python sqlmap.py -hh

# 查看版本信息
python sqlmap.py --version

# 简单扫描示例
python sqlmap.py -u "http://example.com/vuln.php?id=1"
```

### 解决中文显示问题
**Windows 用户**:
```cmd
# 方法1：切换到UTF-8代码页
chcp 65001

# 方法2：使用 Windows Terminal、Git Bash 等支持UTF-8的终端
```

**Linux/macOS 用户**:
默认支持 UTF-8，无需特殊设置。

## 📊 汉化进度

| 模块 | 翻译率 | 状态 |
|------|--------|------|
| 命令行帮助 | 100% | ✅ 完成 |
| 选项验证错误 | 80.2% | ✅ 基本完成 |
| HTTP连接错误 | 61.8% | 🔄 进行中 |
| 检查模块 | 57.8% | 🔄 进行中 |
| 通用函数 | 60.7% | 🔄 进行中 |
| 控制器模块 | 39.4% | 🔄 进行中 |
| **总体进度** | **66.6%** | **🔄 持续更新** |

**详细统计**: 共473条用户界面消息，已翻译315条，剩余158条待翻译。

## 🛠 技术细节

### 汉化原则
1. **技术术语不翻译**: SQL注入、DBMS、WAF、IPS、CSRF等保留英文
2. **代码占位符保护**: `%s`、`%d`、`%f` 等占位符保持不变
3. **功能完整性**: 翻译不影响程序逻辑和功能
4. **编码兼容性**: 所有文件添加 UTF-8 编码声明

### 包含的工具
- `translate_safe.py` - 主翻译工具（安全翻译消息变量）
- `analyze_translations.py` - 分析未翻译内容
- `check_translation.py` - 统计翻译覆盖率
- `translate_help.py` - 专门翻译帮助文本

## 📁 文件结构

```
sqlmap-汉化版/
├── sqlmap.py              # 主程序（已添加UTF-8声明）
├── lib/                   # 核心库
│   ├── controller/        # 控制器模块（部分汉化）
│   ├── core/             # 核心模块（部分汉化）
│   ├── request/          # 请求模块（部分汉化）
│   └── parse/            # 解析模块（帮助文本已汉化）
├── doc/translations/     # 官方翻译文档
├── translate_safe.py     # 主翻译工具
├── check_translation.py  # 翻译统计工具
├── 汉化版说明.md         # 详细汉化说明
└── README-汉化版.md      # 本文件
```

## 🔧 扩展翻译

如果您希望帮助完善汉化：

1. **分析未翻译内容**:
   ```bash
   python analyze_translations.py
   ```

2. **添加翻译条目**:
   编辑 `translate_safe.py` 中的 `translations` 字典

3. **应用翻译**:
   ```bash
   python translate_safe.py lib/controller/checks.py
   ```

4. **检查进度**:
   ```bash
   python check_translation.py
   ```

## ⚠️ 重要提示

### 法律声明
- 本工具仅用于合法的安全测试和授权渗透测试
- 未经授权对他人系统进行测试是违法行为
- 使用者需自行承担所有法律责任

### 使用限制
- 请仅在您拥有合法权限的系统上进行测试
- 遵守当地法律法规和道德准则
- 尊重他人隐私和系统安全

## 🤝 参与贡献

欢迎参与汉化工作：
1. 报告翻译错误或不准确的地方
2. 添加缺失的翻译条目
3. 完善技术术语的翻译
4. 测试不同环境下的显示效果

## 📞 支持与反馈

- **翻译问题**: 直接修改翻译工具中的字典
- **功能问题**: 参考官方 sqlmap 文档
- **显示问题**: 确保终端使用 UTF-8 编码

## 📜 许可证

本汉化版基于 GPLv2 许可证发布，与官方 sqlmap 许可证一致。

**汉化工作基于**: sqlmap v1.10.3.11#dev  
**汉化完成时间**: 2026年4月8日  
**汉化状态**: 持续更新中

---

**让安全测试更贴近中文用户** 🔐