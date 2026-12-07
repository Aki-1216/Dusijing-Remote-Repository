"""
receipt.py —— 小票模块（挑战层）

作用：
    只负责"把小票打印得好看"：接收购物车和金额明细，排版成一整张小票。
    它不碰库存，也不做计算，所有金额都来自 order.calc_total 的结果，
    做到"计算"和"显示"分离。

主要函数：
    print_receipt(cart, bill, is_member)  打印消费小票

作者：杜思静（22603071007）
日期：2026-12-07
"""

from config import SHOP_NAME, LINE_WIDTH
from menu import pad_display, center_display, display_width


def print_receipt(cart, bill, is_member=False):
    """
    打印消费小票。

    参数：
        cart：购物车列表，每项形如 {'name','price','qty','subtotal'}
        bill：order.calc_total 返回的金额明细字典
        is_member：是否会员，决定是否显示会员折扣行
    """
    print("\n" + "=" * LINE_WIDTH)
    print(center_display(SHOP_NAME + "消费小票", LINE_WIDTH))
    print("=" * LINE_WIDTH)

    if not cart:
        print("本单没有点单，欢迎下次光临。")
        print("=" * LINE_WIDTH)
        return

    # 明细：品名 ×数量 …… 小计
    for item in cart:
        left = f"{pad_display(item['name'], 10)}×{item['qty']}"
        print(f"  {pad_display(left, 22)}{item['subtotal']:>8.2f} 元")
    print("-" * LINE_WIDTH)

    # 汇总：先准备好 (项目, 金额) 列表，再按最长的项目名对齐
    rows = [("合计", bill["subtotal"])]
    if bill["reduction"] > 0:
        rows.append(("满减优惠", -bill["reduction"]))
    if is_member and bill["member_cut"] > 0:
        rows.append(("会员折扣", -bill["member_cut"]))
    rows.append(("实付", bill["payable"]))

    label_width = max(display_width(label) for label, _ in rows) + 4
    for label, amount in rows:
        print(f"  {pad_display(label, label_width)}{amount:>9.2f} 元")

    if bill["saved"] > 0:
        print(f"  （本单共省 {bill['saved']:.2f} 元）")
    print("=" * LINE_WIDTH)
