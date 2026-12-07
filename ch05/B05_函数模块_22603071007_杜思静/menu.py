"""
menu.py —— 菜单模块（挑战层）

作用：
    把与"菜单数据"有关的操作全部收拢在这里：由 config.MENU 生成两张查询表
    （奶茶名 -> 单价、奶茶名 -> 大类），并负责展示菜单、查找单款、按大类汇总。
    order / stats / tea_utils 都通过本模块拿价格和分类，
    保证"价格只有一个来源"，不会出现两处价格不一致的问题。

主要函数：
    price_of(name)          取单价（不存在返回 None）
    category_of(name)       取所属大类
    all_drinks()            全部奶茶名列表
    show_menu(stock)        打印菜单（含单价、当前库存）
    find_drink(...)         查询单款奶茶的价格/销量/库存
    category_summary(sales) 按大类汇总销量与销售额

作者：杜思静（22603071007）
日期：2026-12-07
"""

import unicodedata

from config import MENU, SHOP_NAME, LINE_WIDTH


def display_width(text):
    """计算字符串在终端里的显示宽度：中文/全角字符算 2 列，英文数字算 1 列。"""
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def pad_display(text, width):
    """在右侧补空格，让中英混排的文本正好占到 width 个显示列（用于对齐表格）。"""
    return text + " " * max(0, width - display_width(text))


def center_display(text, width):
    """按显示宽度把文本居中，补齐左右空格（中文标题不会偏左）。"""
    left = max(0, (width - display_width(text)) // 2)
    return " " * left + text


# 两张查询表，模块导入时一次性建好，后续查询都是 O(1)
PRICE_MAP = {}
CATEGORY_MAP = {}
for _category, _drinks in MENU.items():
    for _name, _price in _drinks.items():
        PRICE_MAP[_name] = _price
        CATEGORY_MAP[_name] = _category


def price_of(name):
    """返回单杯价格；名字不存在时返回 None。"""
    return PRICE_MAP.get(name)


def category_of(name):
    """返回该奶茶所属大类；名字不存在时返回 '未知'。"""
    return CATEGORY_MAP.get(name, "未知")


def all_drinks():
    """返回全部奶茶名（列表，顺序与菜单一致）。"""
    return list(PRICE_MAP)


def show_menu(stock):
    """
    打印完整菜单。

    参数：
        stock：dict，奶茶名 -> 当前剩余杯数
    """
    print("\n" + "=" * LINE_WIDTH)
    print(center_display(SHOP_NAME + "菜单", LINE_WIDTH))
    print("=" * LINE_WIDTH)
    for category, drinks in MENU.items():
        print(f"【{category}】")
        for name, price in drinks.items():
            print(f"  {pad_display(name, 10)}{price:>4} 元   库存 {stock[name]:>3} 杯")
    print("=" * LINE_WIDTH)


def find_drink(name, sales, stock):
    """
    查找一款奶茶并打印它的价格、销量、库存。

    参数：
        name：要查找的奶茶名
        sales：dict，奶茶名 -> 已售杯数
        stock：dict，奶茶名 -> 剩余杯数

    返回：
        True 表示找到，False 表示菜单里没有这款。
    """
    if name not in PRICE_MAP:
        print(f"没有「{name}」这款奶茶，输入 menu 查看菜单")
        return False
    print(f"{name}（{category_of(name)}）：单价 {PRICE_MAP[name]} 元，"
          f"已售 {sales[name]} 杯，库存 {stock[name]} 杯")
    return True


def category_summary(sales):
    """
    按大类汇总销量与销售额。

    参数：
        sales：dict，奶茶名 -> 已售杯数

    返回：
        list，每项为 (大类名, 该大类销量, 该大类销售额)
    """
    result = []
    for category, drinks in MENU.items():
        cups = 0
        amount = 0.0
        for name in drinks:
            cups += sales[name]
            amount += sales[name] * PRICE_MAP[name]
        result.append((category, cups, amount))
    return result
