"""命令行接口"""

import argparse
import sys
from typing import List, Optional

from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.markup import escape

from random_decision_maker.core import make_decision, simulate_thinking
from random_decision_maker.utils import validate_options, get_emoji_for_choice

console = Console()


def parse_args(args: Optional[List[str]] = None) -> argparse.Namespace:
    """解析命令行参数

    Args:
        args: 命令行参数列表

    Returns:
        解析后的参数
    """
    parser = argparse.ArgumentParser(
        prog="decide",
        description="🎲 解决纠结症的命令行工具 - 帮你做选择",
        epilog="示例: decide 火锅 烧烤 寿司",
    )

    parser.add_argument(
        "options",
        nargs="*",
        help="可选项列表（至少提供2个）",
    )

    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="交互式输入模式",
    )

    parser.add_argument(
        "--no-animation",
        action="store_true",
        help="跳过动画效果",
    )

    return parser.parse_args(args)


def get_options_interactive() -> List[str]:
    """交互式获取选项

    Returns:
        选项列表
    """
    console.print("\n[bold cyan]请输入你的选项（每行一个，输入空行结束）:[/bold cyan]\n")

    options = []
    while True:
        try:
            option = input(f"选项 {len(options) + 1}: ").strip()
            if not option:
                break
            options.append(option)
        except (EOFError, KeyboardInterrupt):
            console.print("\n\n[yellow]已取消[/yellow]")
            sys.exit(0)

    return options


def display_result(choice: str) -> None:
    """显示决策结果

    Args:
        choice: 选中的选项
    """
    emoji = get_emoji_for_choice(choice)
    console.print(f"\n[bold green]{emoji} {escape(choice)} {emoji}[/bold green]\n")


def main() -> None:
    """主函数"""
    try:
        args = parse_args()

        # 获取选项
        if args.interactive:
            options = get_options_interactive()
        else:
            options = args.options

        # 如果没有提供选项，显示帮助
        if not options:
            console.print("[yellow]请提供至少2个选项[/yellow]")
            console.print("\n示例: [cyan]decide 火锅 烧烤 寿司[/cyan]")
            console.print("或使用: [cyan]decide -i[/cyan] 进入交互模式\n")
            sys.exit(1)

        # 验证选项
        options = validate_options(options)

        # 显示选项
        console.print("\n[bold]你的选项:[/bold]")
        for i, option in enumerate(options, 1):
            console.print(f"  {i}. {escape(option)}")

        # 模拟思考过程
        if not args.no_animation:
            console.print()
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                progress.add_task(
                    description="正在通过量子计算决策...",
                    total=None,
                )
                simulate_thinking(1.0)

        # 做出决策
        choice = make_decision(options)

        # 显示结果
        display_result(choice)

    except ValueError as e:
        console.print(f"[red]错误: {escape(str(e))}[/red]")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n\n[yellow]已取消[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"[red]发生错误: {escape(str(e))}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
