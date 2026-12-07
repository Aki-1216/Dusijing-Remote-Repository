"""
stats.py —— 统计模块（挑战层）

作用：
    负责"卖完之后看报表"：销量排行榜、营业统计（总销量、总销售额、
    销量冠军）、按大类的分类统计。只读数据，不改库存和销量。

主要函数：
    show_rank(sales)     销量排行榜（前三名带星标）
    show_stats(sales)    营业统计 + 分类统计

作者：杜思静（22603071007）
日期：2026-12-07
"""

from config import SHOP_NAME, LINE_WIDTH
from menu import price_of, category_summary, pad_display, center_display


def show_rank(sales):
    """
    打印销量排行榜，前三名分别带 ★★★ / ★★ / ★。

    参数：
        sales：dict，奶茶名 -> 已售杯数
    """
    print("\n=== 销量排行榜 ===")
    ranked = sorted(sales.items(), key=lambda kv: (-kv[1], kv[0]))
    for i, (name, cups) in enumerate(ranked, 1):
        mark = ""
        if i == 1:
            mark = " ★★★"
        elif i == 2:
            mark = " ★★"
        elif i == 3:
            mark = " ★"
        print(f"  第{i}名：{pad_display(name, 10)}{cups:>3} 杯{mark}")


def show_stats(sales):
    """
    打印营业统计：总销量、总销售额、销量冠军、分类统计。

    参数：
        sales：dict，奶茶名 -> 已售杯数
    """
    total_cups = sum(sales.values())
    total_amount = sum(cups * price_of(name) for name, cups in sales.items())

    print("\n" + "=" * LINE_WIDTH)
    print(center_display(SHOP_NAME + "营业统计", LINE_WIDTH))
    print("=" * LINE_WIDTH)
    print(f"  总销量：{total_cups} 杯")
    print(f"  总销售额（按原价）：{total_amount:.2f} 元")

    if total_cups > 0:
        best = max(sales, key=lambda name: (sales[name], name))
        print(f"  销量冠军：{best}（{sales[best]} 杯）")
    else:
        print("  本次没有点单")

    print("-" * LINE_WIDTH)
    print("  分类统计：")
    for category, cups, amount in category_summary(sales):
        print(f"    {pad_display(category, 8)}销量 {cups:>3} 杯，销售额 {amount:>7.2f} 元")
    print("=" * LINE_WIDTH)
