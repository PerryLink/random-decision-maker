"""核心决策逻辑"""

import random
import time
from typing import List


def make_decision(options: List[str]) -> str:
    """从选项中随机选择一个

    Args:
        options: 选项列表

    Returns:
        随机选中的选项
    """
    if not options:
        raise ValueError("选项列表不能为空")

    return random.choice(options)


def simulate_thinking(duration: float = 1.0) -> None:
    """模拟思考过程

    Args:
        duration: 思考时长（秒）
    """
    time.sleep(duration)
