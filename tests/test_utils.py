"""测试工具函数"""

import pytest
from random_decision_maker.utils import validate_options, get_emoji_for_choice


def test_validate_options_valid():
    """测试有效选项"""
    options = ["选项1", "选项2"]
    validate_options(options)  # 不应抛出异常


def test_validate_options_empty():
    """测试空列表"""
    with pytest.raises(ValueError):
        validate_options([])


def test_validate_options_single():
    """测试单个选项"""
    with pytest.raises(ValueError):
        validate_options(["唯一选项"])


def test_validate_options_empty_strings():
    """测试空字符串"""
    with pytest.raises(ValueError):
        validate_options(["", "  "])


def test_get_emoji_for_choice():
    """测试 emoji 获取"""
    assert get_emoji_for_choice("火锅") == "🔥"
    assert get_emoji_for_choice("寿司") == "🍣"
    assert get_emoji_for_choice("未知选项") == "✨"
