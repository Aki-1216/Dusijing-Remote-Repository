"""
tea_utils.py —— 工具与功能汇总模块（进阶层要求：主程序 import tea_utils 即可）

作用：
    1) 门面（Facade）：把 menu / order / receipt / stats 四个业务模块的函数
       统一"再导出"，主程序 tea_shop.py 只 import 这一个模块，调用起来干净；
    2) 工具箱：提供分割线、标题、是/否输入等界面小工具。

主要函数：
    hr() / title() / ask_yes_no()        界面与输入工具
    show_menu() / find_drink()           来自 menu 模块
    price_of() / all_drinks()            来自 menu 模块
    take_order() / calc_total()          来自 order 模块
    print_receipt()                      来自 receipt 模块
    show_stats() / show_rank()           来自 stats 模块

作者：杜思静（22603071007）
日期：2026-12-07
"""

from config import LINE_WIDTH
from menu import (
    show_menu,
    find_drink,
    price_of,
    category_of,
    all_drinks,
    center_display,
)
from order import take_order, calc_total
from receipt import print_receipt
from stats import show_stats, show_rank

__all__ = [
    "hr", "title", "ask_yes_no",
    "show_menu", "find_drink", "price_of", "category_of", "all_drinks",
    "take_order", "calc_total",
    "print_receipt",
    "show_stats", "show_rank",
]


def hr(char="="):
    """打印一条整宽分割线，默认用 '='。"""
    print(char * LINE_WIDTH)


def title(text):
    """把标题按整宽居中打印（中文按 2 列计算，保证视觉居中）。"""
    print(center_display(text, LINE_WIDTH))


def ask_yes_no(prompt):
    """
    反复询问，直到用户回答 y / n（也接受 yes、是、否）。

    参数：
        prompt：提示语

    返回：
        True 表示是，False 表示否（直接回车按"否"处理）
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes", "是", "1"):
            return True
        if answer in ("n", "no", "否", "0", ""):
            return False
        print("请输入 y 或 n")
