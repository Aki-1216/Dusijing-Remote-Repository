"""
tea_shop.py —— 主程序（B-v5 奶茶店函数化 + 模块化重构）

作用：
    只做"流程控制"，不做具体业务：
        欢迎语 -> 询问是否会员 -> 循环接收指令（点单 / 菜单 / 查找 / 排行榜）
        -> 结束时结算、打印小票、打印统计。
    具体的取价、算钱、排版、统计分别交给 menu / order / receipt / stats 模块，
    主程序通过 import tea_utils 统一调用。

运行方式：
    在命令行进入本文件所在目录，执行：python tea_shop.py

作者：杜思静（22603071007）
日期：2026-12-07
"""

import tea_utils
from config import SHOP_NAME, VERSION, STOCK_INIT


def show_help():
    """打印可用指令提示。"""
    print("输入奶茶名点单；menu 看菜单，find 查找，rank 排行榜，q 结束")


def main():
    """主流程：初始化数据 -> 循环点单 -> 结算出票 -> 营业统计。"""
    stock = dict(STOCK_INIT)                                    # 库存（本单会减少）
    sales = {name: 0 for name in tea_utils.all_drinks()}        # 销量（初始为 0）
    cart = []                                                   # 购物车

    tea_utils.hr()
    tea_utils.title(f"{SHOP_NAME}点单系统 {VERSION}")
    tea_utils.hr()
    show_help()

    is_member = tea_utils.ask_yes_no("请问是会员吗？（会员享 88 折，y/n）：")

    while True:
        command = input("\n请输入奶茶名或命令：").strip()

        if command == "q":
            break

        if command == "":
            print("输入不能为空")
            continue

        if command == "menu":
            tea_utils.show_menu(stock)
            continue

        if command == "rank":
            tea_utils.show_rank(sales)
            continue

        if command == "find":
            target = input("请输入要查找的奶茶名：").strip()
            tea_utils.find_drink(target, sales, stock)
            continue

        # 其余输入一律当作"点单"处理
        if tea_utils.price_of(command) is None:
            print(f"没有「{command}」这款奶茶，输入 menu 查看菜单")
            continue

        if stock[command] <= 0:
            print(f"「{command}」已售罄")
            continue

        qty_text = input(f"请输入数量（库存 {stock[command]} 杯）：").strip()
        ok, message = tea_utils.take_order(command, qty_text, stock, sales, cart)
        print(message)
        if not ok:
            continue

    # 结束：结算 -> 小票 -> 统计
    bill = tea_utils.calc_total(cart, is_member)
    tea_utils.print_receipt(cart, bill, is_member)
    tea_utils.show_stats(sales)


if __name__ == "__main__":
    main()
