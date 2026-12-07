"""
order.py —— 订单模块（挑战层）

作用：
    负责"一次交易"的核心业务：校验点单请求（奶茶是否存在、数量是否合法、
    库存是否够），扣库存、记销量、把明细放进购物车；
    最后按 config 里的规则计算总价（满减 + 会员折扣）。

主要函数：
    take_order(...)   处理一笔点单，返回 (是否成功, 提示语)
    calc_total(...)   计算整单金额，返回金额明细字典

作者：杜思静（22603071007）
日期：2026-12-07
"""

from config import (
    FULL_REDUCTION_THRESHOLD,
    FULL_REDUCTION_AMOUNT,
    MEMBER_DISCOUNT,
)
from menu import price_of


def take_order(name, qty_text, stock, sales, cart):
    """
    处理一笔点单：校验 -> 扣库存 -> 记销量 -> 写入购物车。

    参数：
        name：奶茶名
        qty_text：用户输入的数量（字符串，函数内部负责校验）
        stock：dict，奶茶名 -> 剩余杯数
        sales：dict，奶茶名 -> 已售杯数
        cart：list，购物车，每项是 {'name','price','qty','subtotal'}

    返回：
        (True, 成功提示) 或 (False, 失败原因)
    """
    price = price_of(name)
    if price is None:
        return False, f"没有「{name}」这款奶茶，输入 menu 查看菜单"

    if stock[name] <= 0:
        return False, f"「{name}」已售罄"

    qty_text = (qty_text or "").strip()
    if not qty_text.isdigit():
        return False, "数量必须是正整数"
    qty = int(qty_text)
    if qty <= 0:
        return False, "数量必须大于 0"
    if qty > stock[name]:
        return False, f"库存不足，最多还能点 {stock[name]} 杯"

    # 校验全部通过，才真正改数据
    stock[name] -= qty
    sales[name] += qty
    subtotal = price * qty
    cart.append({"name": name, "price": price, "qty": qty, "subtotal": subtotal})
    return True, f"已下单：{name} ×{qty} 杯，小计 {subtotal} 元"


def calc_total(cart, is_member=False):
    """
    计算整单金额：小计 -> 满减 -> 会员折扣 -> 实付。

    参数：
        cart：购物车列表（由 take_order 填充）
        is_member：是否为会员，True 时享受 config.MEMBER_DISCOUNT 折扣

    返回：
        dict，包含
            subtotal     小计（原价合计）
            reduction    满减金额
            member_cut   会员优惠金额
            payable      应付金额
            saved        一共省了多少钱
    """
    subtotal = sum(item["subtotal"] for item in cart)

    reduction = 0.0
    if subtotal >= FULL_REDUCTION_THRESHOLD:
        reduction = float(FULL_REDUCTION_AMOUNT)

    after_reduction = subtotal - reduction

    member_cut = 0.0
    if is_member and after_reduction > 0:
        member_cut = after_reduction * (1 - MEMBER_DISCOUNT)

    payable = round(after_reduction - member_cut, 2)

    return {
        "subtotal": round(subtotal, 2),
        "reduction": round(reduction, 2),
        "member_cut": round(member_cut, 2),
        "payable": payable,
        "saved": round(reduction + member_cut, 2),
    }
