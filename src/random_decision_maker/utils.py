"""工具函数"""

from typing import List


def validate_options(options: List[str]) -> List[str]:
    """验证选项列表

    Args:
        options: 选项列表

    Returns:
        去除空白项后的有效选项列表

    Raises:
        ValueError: 选项列表无效时
    """
    if not options:
        raise ValueError("至少需要提供一个选项")

    if len(options) < 2:
        raise ValueError("至少需要提供两个选项才能做选择")

    # 去除空字符串
    valid_options = [opt.strip() for opt in options if opt.strip()]
    if len(valid_options) < 2:
        raise ValueError("至少需要提供两个有效选项")

    return valid_options


def get_emoji_for_choice(choice: str) -> str:
    """根据选择内容返回合适的 emoji

    Args:
        choice: 选中的选项

    Returns:
        对应的 emoji
    """
    emoji_map = {
        "火锅": "🔥",
        "烧烤": "🔥",
        "寿司": "🍣",
        "披萨": "🍕",
        "汉堡": "🍔",
        "面条": "🍜",
        "咖啡": "☕",
        "电影": "🎬",
        "游戏": "🎮",
        "运动": "⚽",
        "读书": "📚",
    }

    for keyword, emoji in emoji_map.items():
        if keyword in choice:
            return emoji

    return "✨"
