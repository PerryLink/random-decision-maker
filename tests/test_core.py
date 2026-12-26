"""测试核心功能"""

import pytest
from random_decision_maker.core import make_decision, simulate_thinking


def test_make_decision():
    """测试决策功能"""
    options = ["选项1", "选项2", "选项3"]
    result = make_decision(options)
    assert result in options


def test_make_decision_empty_list():
    """测试空列表"""
    with pytest.raises(ValueError):
        make_decision([])


def test_make_decision_single_option():
    """测试单个选项"""
    options = ["唯一选项"]
    result = make_decision(options)
    assert result == "唯一选项"


def test_simulate_thinking():
    """测试思考模拟"""
    import time

    start = time.time()
    simulate_thinking(0.1)
    duration = time.time() - start
    assert duration >= 0.1
