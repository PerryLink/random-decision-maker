# Random Decision Maker 实现计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 构建一个有趣的命令行随机决策工具，通过"量子计算"动画效果帮助用户从多个选项中随机选择

**Architecture:** 采用模块化设计，将 CLI 参数解析、核心决策逻辑和动画效果分离到不同模块。使用 Poetry 管理依赖，rich 库实现终端美化效果。

**Tech Stack:** Python 3.8+, argparse, random, rich, pytest, Poetry

---

## Task 1: 项目初始化

**Files:**
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `README.md`

**Step 1: 创建 pyproject.toml**

```toml
[tool.poetry]
name = "random-decision-maker"
version = "0.1.0"
description = "解决选择困难症的随机决策工具"
authors = ["PerryLink <novelnexusai@outlook.com>"]
readme = "README.md"
packages = [{include = "random_decision_maker", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
rich = "^13.7.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
pytest-cov = "^4.1.0"

[tool.poetry.scripts]
random-decision-maker = "random_decision_maker.__main__:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

**Step 2: 创建 .gitignore**

```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
.pytest_cache/
.coverage
htmlcov/
.venv/
venv/
ENV/
.idea/
.vscode/
*.swp
*.swo
*~
```

**Step 3: 创建 README.md**

```markdown
# Random Decision Maker

解决选择困难症的随机决策工具 🎲

## 安装

```bash
pip install random-decision-maker
```

## 使用

```bash
# 基本用法
random-decision-maker 火锅 烧烤 寿司

# 交互式模式
random-decision-maker
```

## 开发

```bash
poetry install
poetry run random-decision-maker
```
```

**Step 4: 初始化 Poetry 环境**

Run: `cd "./" && poetry install`
Expected: 依赖安装成功

**Step 5: Commit**

```bash
git add pyproject.toml .gitignore README.md
git commit -m "feat: initialize project structure

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 2: 核心决策逻辑模块

**Files:**
- Create: `src/random_decision_maker/__init__.py`
- Create: `src/random_decision_maker/core.py`
- Create: `tests/test_core.py`

**Step 1: 编写核心逻辑的失败测试**

Create: `tests/test_core.py`

```python
import pytest
from random_decision_maker.core import make_decision


def test_make_decision_with_valid_options():
    """测试从有效选项中随机选择"""
    options = ["火锅", "烧烤", "寿司"]
    result = make_decision(options)
    assert result in options


def test_make_decision_with_two_options():
    """测试最少两个选项的情况"""
    options = ["选项A", "选项B"]
    result = make_decision(options)
    assert result in options


def test_make_decision_with_empty_list():
    """测试空列表应该抛出异常"""
    with pytest.raises(ValueError, match="至少需要2个选项"):
        make_decision([])


def test_make_decision_with_single_option():
    """测试单个选项应该抛出异常"""
    with pytest.raises(ValueError, match="至少需要2个选项"):
        make_decision(["唯一选项"])
```

**Step 2: 运行测试验证失败**

Run: `cd "./" && poetry run pytest tests/test_core.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'random_decision_maker.core'"

**Step 3: 实现核心决策逻辑**

Create: `src/random_decision_maker/__init__.py`

```python
"""Random Decision Maker - 解决选择困难症的随机决策工具"""

__version__ = "0.1.0"
```

Create: `src/random_decision_maker/core.py`

```python
"""核心决策逻辑模块"""

import random
from typing import List


def make_decision(options: List[str]) -> str:
    """
    从给定选项中随机选择一个

    Args:
        options: 选项列表

    Returns:
        随机选中的选项

    Raises:
        ValueError: 当选项少于2个时
    """
    if len(options) < 2:
        raise ValueError("至少需要2个选项")

    return random.choice(options)
```

**Step 4: 运行测试验证通过**

Run: `cd "./" && poetry run pytest tests/test_core.py -v`
Expected: PASS (4 tests passed)

**Step 5: Commit**

```bash
git add src/random_decision_maker/__init__.py src/random_decision_maker/core.py tests/test_core.py
git commit -m "feat: add core decision logic

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 3: 动画效果模块

**Files:**
- Create: `src/random_decision_maker/animation.py`
- Create: `tests/test_animation.py`

**Step 1: 编写动画模块的测试**

Create: `tests/test_animation.py`

```python
from unittest.mock import patch, MagicMock
from random_decision_maker.animation import show_decision_animation


def test_show_decision_animation_displays_result():
    """测试动画显示结果"""
    with patch('random_decision_maker.animation.Console') as mock_console:
        mock_console_instance = MagicMock()
        mock_console.return_value = mock_console_instance

        show_decision_animation("火锅")

        # 验证 console 被调用
        assert mock_console_instance.print.called


def test_show_decision_animation_with_emoji():
    """测试结果包含 emoji"""
    with patch('random_decision_maker.animation.Console') as mock_console:
        mock_console_instance = MagicMock()
        mock_console.return_value = mock_console_instance

        show_decision_animation("烧烤")

        # 验证至少调用了一次 print
        assert mock_console_instance.print.call_count >= 1
```

**Step 2: 运行测试验证失败**

Run: `cd "./" && poetry run pytest tests/test_animation.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'random_decision_maker.animation'"

**Step 3: 实现动画效果模块**

Create: `src/random_decision_maker/animation.py`

```python
"""终端动画效果模块"""

import time
from rich.console import Console
from rich.spinner import Spinner
from rich.live import Live
from rich.text import Text
from rich.panel import Panel


def show_decision_animation(result: str) -> None:
    """
    显示决策动画效果

    Args:
        result: 最终选中的结果
    """
    console = Console()

    # 显示"量子计算决策"动画
    with Live(
        Spinner("dots", text="🔮 正在通过量子计算决策..."),
        console=console,
        refresh_per_second=10
    ) as live:
        time.sleep(1.0)

    # 显示结果
    result_text = Text(f"🎯 {result} 🎯", style="bold magenta", justify="center")
    panel = Panel(
        result_text,
        border_style="bright_cyan",
        padding=(1, 2)
    )

    console.print()
    console.print(panel)
```

**Step 4: 运行测试验证通过**

Run: `cd "./" && poetry run pytest tests/test_animation.py -v`
Expected: PASS (2 tests passed)

**Step 5: Commit**

```bash
git add src/random_decision_maker/animation.py tests/test_animation.py
git commit -m "feat: add animation effects with rich

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 4: CLI 参数解析模块

**Files:**
- Create: `src/random_decision_maker/cli.py`
- Create: `tests/test_cli.py`

**Step 1: 编写 CLI 模块的测试**

Create: `tests/test_cli.py`

```python
import pytest
from unittest.mock import patch
from random_decision_maker.cli import parse_args, get_options


def test_parse_args_with_options():
    """测试解析命令行参数"""
    args = parse_args(["火锅", "烧烤", "寿司"])
    assert args.options == ["火锅", "烧烤", "寿司"]


def test_parse_args_without_options():
    """测试不带参数的情况"""
    args = parse_args([])
    assert args.options == []


def test_get_options_from_args():
    """测试从参数获取选项"""
    options = get_options(["选项1", "选项2"])
    assert options == ["选项1", "选项2"]


def test_get_options_interactive_mode():
    """测试交互式输入模式"""
    with patch('builtins.input', return_value="火锅 烧烤 寿司"):
        options = get_options([])
        assert options == ["火锅", "烧烤", "寿司"]


def test_get_options_interactive_with_insufficient_options():
    """测试交互式输入不足选项的情况"""
    with patch('builtins.input', return_value="唯一选项"):
        with pytest.raises(ValueError, match="至少需要2个选项"):
            get_options([])
```

**Step 2: 运行测试验证失败**

Run: `cd "./" && poetry run pytest tests/test_cli.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'random_decision_maker.cli'"

**Step 3: 实现 CLI 模块**

Create: `src/random_decision_maker/cli.py`

```python
"""命令行参数解析模块"""

import argparse
from typing import List


def parse_args(args: List[str] = None) -> argparse.Namespace:
    """
    解析命令行参数

    Args:
        args: 命令行参数列表（用于测试）

    Returns:
        解析后的参数对象
    """
    parser = argparse.ArgumentParser(
        description="解决选择困难症的随机决策工具",
        epilog="示例: random-decision-maker 火锅 烧烤 寿司"
    )

    parser.add_argument(
        "options",
        nargs="*",
        help="要选择的选项（至少2个）"
    )

    return parser.parse_args(args)


def get_options(cli_options: List[str]) -> List[str]:
    """
    获取选项列表（从命令行参数或交互式输入）

    Args:
        cli_options: 命令行传入的选项

    Returns:
        选项列表

    Raises:
        ValueError: 当选项少于2个时
    """
    if cli_options:
        return cli_options

    # 交互式模式
    user_input = input("请输入选项（用空格分隔）: ").strip()
    options = user_input.split()

    if len(options) < 2:
        raise ValueError("至少需要2个选项")

    return options
```

**Step 4: 运行测试验证通过**

Run: `cd "./" && poetry run pytest tests/test_cli.py -v`
Expected: PASS (5 tests passed)

**Step 5: Commit**

```bash
git add src/random_decision_maker/cli.py tests/test_cli.py
git commit -m "feat: add CLI argument parsing

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 5: 主入口模块

**Files:**
- Create: `src/random_decision_maker/__main__.py`
- Create: `tests/test_main.py`

**Step 1: 编写主入口的测试**

Create: `tests/test_main.py`

```python
from unittest.mock import patch, MagicMock
from random_decision_maker.__main__ import main


def test_main_with_valid_options():
    """测试主函数正常流程"""
    test_args = ["random-decision-maker", "火锅", "烧烤", "寿司"]

    with patch('sys.argv', test_args):
        with patch('random_decision_maker.__main__.show_decision_animation') as mock_anim:
            with patch('random_decision_maker.__main__.make_decision', return_value="火锅"):
                main()
                mock_anim.assert_called_once_with("火锅")


def test_main_with_error_handling():
    """测试错误处理"""
    test_args = ["random-decision-maker", "唯一选项"]

    with patch('sys.argv', test_args):
        with patch('random_decision_maker.__main__.Console') as mock_console:
            mock_console_instance = MagicMock()
            mock_console.return_value = mock_console_instance

            main()

            # 验证错误信息被打印
            assert mock_console_instance.print.called
```

**Step 2: 运行测试验证失败**

Run: `cd "./" && poetry run pytest tests/test_main.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'random_decision_maker.__main__'"

**Step 3: 实现主入口模块**

Create: `src/random_decision_maker/__main__.py`

```python
"""主入口模块"""

import sys
from rich.console import Console

from .cli import parse_args, get_options
from .core import make_decision
from .animation import show_decision_animation


def main() -> None:
    """主函数"""
    console = Console()

    try:
        # 解析命令行参数
        args = parse_args()

        # 获取选项
        options = get_options(args.options)

        # 做出决策
        result = make_decision(options)

        # 显示动画和结果
        show_decision_animation(result)

    except ValueError as e:
        console.print(f"[bold red]错误:[/bold red] {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n[yellow]已取消[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"[bold red]未知错误:[/bold red] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

**Step 4: 运行测试验证通过**

Run: `cd "./" && poetry run pytest tests/test_main.py -v`
Expected: PASS (2 tests passed)

**Step 5: 运行所有测试**

Run: `cd "./" && poetry run pytest -v`
Expected: 所有测试通过

**Step 6: Commit**

```bash
git add src/random_decision_maker/__main__.py tests/test_main.py
git commit -m "feat: add main entry point with error handling

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 6: 手动测试和文档完善

**Files:**
- Modify: `README.md`

**Step 1: 手动测试基本功能**

Run: `cd "./" && poetry run random-decision-maker 火锅 烧烤 寿司`
Expected: 显示动画并输出随机选择的结果

**Step 2: 手动测试交互式模式**

Run: `cd "./" && poetry run random-decision-maker`
Expected: 提示输入选项，输入后显示结果

**Step 3: 手动测试错误处理**

Run: `cd "./" && poetry run random-decision-maker 唯一选项`
Expected: 显示错误信息 "至少需要2个选项"

**Step 4: 完善 README.md**

```markdown
# Random Decision Maker 🎲

解决选择困难症的随机决策工具，通过有趣的"量子计算"动画效果帮助你做出选择！

## 特性

- 🎯 从多个选项中随机选择
- 🔮 有趣的"量子计算决策"动画效果
- 💻 支持命令行参数和交互式输入
- 🎨 精美的终端界面

## 安装

```bash
pip install random-decision-maker
```

## 使用

### 基本用法

```bash
random-decision-maker 火锅 烧烤 寿司
```

输出示例：
```
🔮 正在通过量子计算决策...
╭─────────────────────╮
│   🎯 烧烤 🎯        │
╰─────────────────────╯
```

### 交互式模式

不带参数启动，程序会提示你输入选项：

```bash
random-decision-maker
```

```
请输入选项（用空格分隔）: 火锅 烧烤 寿司
🔮 正在通过量子计算决策...
╭─────────────────────╮
│   🎯 火锅 🎯        │
╰─────────────────────╯
```

## 开发

### 安装依赖

```bash
poetry install
```

### 运行测试

```bash
poetry run pytest
```

### 运行程序

```bash
poetry run random-decision-maker
```

## 技术栈

- Python 3.8+
- argparse - 命令行参数解析
- random - 随机选择算法
- rich - 终端美化和动画效果
- pytest - 单元测试

## License

MIT
```

**Step 5: 运行测试覆盖率检查**

Run: `cd "./" && poetry run pytest --cov=random_decision_maker --cov-report=term-missing`
Expected: 代码覆盖率 > 80%

**Step 6: Commit**

```bash
git add README.md
git commit -m "docs: enhance README with examples and features

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 7: GitHub Actions CI/CD

**Files:**
- Create: `.github/workflows/test.yml`
- Create: `.github/workflows/publish.yml`

**Step 1: 创建测试工作流**

Create: `.github/workflows/test.yml`

```yaml
name: Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.8", "3.9", "3.10", "3.11"]

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}

    - name: Install Poetry
      run: |
        curl -sSL https://install.python-poetry.org | python3 -
        echo "$HOME/.local/bin" >> $GITHUB_PATH

    - name: Install dependencies
      run: poetry install

    - name: Run tests
      run: poetry run pytest --cov=random_decision_maker --cov-report=xml

    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
```

**Step 2: 创建发布工作流**

Create: `.github/workflows/publish.yml`

```yaml
name: Publish to PyPI

on:
  release:
    types: [published]

jobs:
  publish:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: "3.11"

    - name: Install Poetry
      run: |
        curl -sSL https://install.python-poetry.org | python3 -
        echo "$HOME/.local/bin" >> $GITHUB_PATH

    - name: Build package
      run: poetry build

    - name: Publish to PyPI
      env:
        POETRY_PYPI_TOKEN_PYPI: ${{ secrets.PYPI_TOKEN }}
      run: poetry publish
```

**Step 3: Commit**

```bash
git add .github/workflows/test.yml .github/workflows/publish.yml
git commit -m "ci: add GitHub Actions workflows for testing and publishing

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## 完成检查清单

- ✅ 项目结构初始化
- ✅ 核心决策逻辑实现
- ✅ 动画效果实现
- ✅ CLI 参数解析实现
- ✅ 主入口实现
- ✅ 单元测试覆盖
- ✅ 文档完善
- ✅ CI/CD 配置

## 后续优化建议

1. 添加配置文件支持（保存常用选项组合）
2. 添加历史记录功能
3. 支持权重选择（某些选项出现概率更高）
4. 添加更多动画效果主题
5. 支持多语言
