# 🎲 Random Decision Maker

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/random-decision-maker.svg)](https://pypi.org/project/random-decision-maker/)

> A command-line tool that makes decisions for you — because choices are hard.

Stop overthinking lunch, weekend plans, or anything else. Just let `decide` handle it.

---

## ✨ Features

- **Simple** — One command, instant decision
- **Beautiful Output** — Rich terminal UI with animations
- **Quantum Decision Engine** — Powered by `random.choice()` (we call it quantum)
- **Smart Emoji** — Auto-matches emojis based on your options
- **Interactive Mode** — Input options one by one interactively

## 📦 Installation

```bash
pip install random-decision-maker
```

Or with Poetry:

```bash
poetry add random-decision-maker
```

## 🚀 Quick Start

```bash
# Pass options directly
decide pizza burgers sushi

# Interactive mode
decide -i

# Skip animation
decide --no-animation option1 option2 option3
```

## 📖 Usage

```
usage: decide [-h] [-i] [--no-animation] [options ...]

positional arguments:
  options              List of options to choose from (at least 2)

optional arguments:
  -h, --help           Show this help message and exit
  -i, --interactive    Enter interactive input mode
  --no-animation       Skip the decision animation
```

### Examples

```bash
# Lunch decision
decide pizza burgers sushi ramen

# Weekend plans
decide "watch a movie" "play games" "go hiking" "stay home"

# Study topics
decide Python Rust Go JavaScript
```

## 🗂️ Project Structure

```
random-decision-maker/
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── publish.yml
├── src/
│   └── random_decision_maker/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py          # CLI entry point
│       ├── core.py         # Core decision logic
│       └── utils.py        # Utility functions
├── tests/
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── pyproject.toml
```

## 🛠️ Tech Stack

| Component      | Library / Tool                                          |
| -------------- | ------------------------------------------------------- |
| CLI Framework  | `argparse` (stdlib)                                     |
| Terminal UI    | [Rich](https://github.com/Textualize/rich)              |
| Package Manager| [Poetry](https://python-poetry.org/)                    |
| Testing        | [pytest](https://pytest.org/)                           |
| Linting        | [Ruff](https://github.com/astral-sh/ruff)               |
| Formatting     | [Black](https://github.com/psf/black)                   |

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup and contribution guidelines.

## 📄 License

Apache License 2.0 — see [LICENSE](LICENSE) for details.

Copyright 2026 PerryLink \<novelnexusai@outlook.com\>

---
---

# 🎲 随机决策器

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/pypi/v/random-decision-maker.svg)](https://pypi.org/project/random-decision-maker/)

> 纠结症患者的福音 — 让量子计算帮你做选择

解决了"中午吃什么"、"周末去哪玩"等世纪难题的命令行工具。

---

## ✨ 核心特性

- **简单易用** — 一行命令搞定
- **精美输出** — 使用 Rich 库提供美观的终端界面
- **量子决策引擎** — 基于 `random.choice()` 的随机选择（我们叫它量子）
- **智能 Emoji** — 根据选项内容自动匹配表情
- **交互模式** — 支持交互式逐行输入选项

## 📦 安装

```bash
pip install random-decision-maker
```

或使用 Poetry：

```bash
poetry add random-decision-maker
```

## 🚀 快速开始

```bash
# 直接传入选项
decide 火锅 烧烤 寿司

# 交互模式
decide -i

# 跳过动画
decide --no-animation 选项1 选项2 选项3
```

## 📖 使用指南

```
用法: decide [-h] [-i] [--no-animation] [选项 ...]

位置参数:
  选项                  可选项列表（至少提供2个）

可选参数:
  -h, --help           显示帮助信息
  -i, --interactive    交互式输入模式
  --no-animation       跳过动画效果
```

### 使用场景

```bash
# 午餐选择
decide 火锅 烧烤 寿司 披萨 汉堡

# 周末活动
decide 看电影 打游戏 去运动 宅在家

# 学习内容
decide Python Rust Go JavaScript
```

## 🗂️ 项目结构

```
random-decision-maker/
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── publish.yml
├── src/
│   └── random_decision_maker/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py          # CLI 入口
│       ├── core.py         # 核心决策逻辑
│       └── utils.py        # 工具函数
├── tests/
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── pyproject.toml
```

## 🛠️ 技术栈

| 组件         | 库 / 工具                                                |
| ------------ | -------------------------------------------------------- |
| CLI 框架     | `argparse`（标准库）                                     |
| 终端 UI      | [Rich](https://github.com/Textualize/rich)               |
| 包管理       | [Poetry](https://python-poetry.org/)                     |
| 测试框架     | [pytest](https://pytest.org/)                            |
| 代码检查     | [Ruff](https://github.com/astral-sh/ruff)                |
| 代码格式化   | [Black](https://github.com/psf/black)                    |

## 🤝 贡献

详见 [CONTRIBUTING.md](CONTRIBUTING.md) 了解开发环境搭建和贡献指南。

## 📄 许可证

Apache License 2.0 — 详见 [LICENSE](LICENSE)。

Copyright 2026 PerryLink \<novelnexusai@outlook.com\>
