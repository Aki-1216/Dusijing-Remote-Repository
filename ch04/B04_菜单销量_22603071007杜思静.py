"""
实训4：项目名称-奶茶店菜单与销量统计 (B-v4)
姓名：杜思静
学号：22603071007
班级：26数管
完成日期：2026-11-30
"""

# 基础层：菜单字典 + 销量字典、自动查价、点单统计
# 进阶层：menu 查看菜单、rank 销量排行榜、find 查找奶茶
# 挑战层：三大类嵌套字典、分类统计、库存上限与售罄提示

# 菜单：大类 -> 小类（奶茶名）-> 价格（挑战层：嵌套字典）
menu = {
    "奶茶类": {"珍珠奶茶": 12, "红豆奶茶": 13, "芋圆奶茶": 15},
    "果茶类": {"柠檬茶": 10, "蜜桃乌龙": 14, "杨枝甘露": 16},
    "特调类": {"黑糖波波": 17, "抹茶拿铁": 18},
}

# 库存上限（挑战层：库存管理，卖完提示售罄）
stock = {
    "珍珠奶茶": 10, "红豆奶茶": 10, "芋圆奶茶": 8,
    "柠檬茶": 6, "蜜桃乌龙": 6, "杨枝甘露": 3,
    "黑糖波波": 5, "抹茶拿铁": 5,
}

# 由嵌套菜单生成两个查询字典：奶茶名 -> 价格、奶茶名 -> 大类
price_map = {}
category_map = {}
for category, drinks in menu.items():
    for name, price in drinks.items():
        price_map[name] = price
        category_map[name] = category

# 销量字典：奶茶名 -> 已售杯数，初始均为 0
sales = {}
for name in price_map:
    sales[name] = 0

print("=" * 46)
print(f"{'喵喵奶茶店点单系统 (B-v4)':^42}")
print("=" * 46)
print("输入奶茶名点单；menu 看菜单，find 查找，rank 排行榜，q 结束")

total_amount = 0.0      # 总销售额
total_cups = 0          # 总销量
order_lines = []        # 已点明细（列表）

while True:
    command = input("\n请输入奶茶名或命令：").strip()

    if command == "q":
        break

    # 进阶层：查看菜单
    if command == "menu":
        print("\n" + "=" * 46)
        print(f"{'喵喵奶茶店菜单':^42}")
        print("=" * 46)
        for category, drinks in menu.items():
            print(f"【{category}】")
            for name, price in drinks.items():
                print(f"  {name:<12}{price:>4} 元   库存 {stock[name]:>3} 杯")
        print("=" * 46)
        continue

    # 进阶层：销量排行榜（前三名标星号）
    if command == "rank":
        print("\n=== 销量排行榜 ===")
        ranked = sorted(sales.items(), key=lambda x: x[1], reverse=True)
        for i, (name, n) in enumerate(ranked, 1):
            if i == 1:
                mark = " ★★★"
            elif i == 2:
                mark = " ★★"
            elif i == 3:
                mark = " ★"
            else:
                mark = ""
            print(f"  第{i}名：{name} {n} 杯{mark}")
        continue

    # 进阶层：查找奶茶，显示价格和当前销量
    if command == "find":
        target = input("请输入要查找的奶茶名：").strip()
        if target in price_map:
            print(f"{target}（{category_map[target]}）：单价 {price_map[target]} 元，"
                  f"已售 {sales[target]} 杯，库存 {stock[target]} 杯")
        else:
            print(f"没有「{target}」这款奶茶")
        continue

    if command == "":
        print("输入不能为空")
        continue

    # 基础层：点单，自动查价
    if command not in price_map:
        print(f"没有「{command}」这款奶茶，输入 menu 查看菜单")
        continue

    # 挑战层：售罄判断
    if stock[command] <= 0:
        print(f"「{command}」已售罄")
        continue

    qty_text = input(f"请输入数量（库存 {stock[command]} 杯）：").strip()
    if not qty_text.isdigit():
        print("数量必须是正整数")
        continue
    qty = int(qty_text)
    if qty <= 0:
        print("数量必须大于 0")
        continue
    if qty > stock[command]:
        print(f"库存不足，最多还能点 {stock[command]} 杯")
        continue

    stock[command] -= qty
    sales[command] += qty
    subtotal = price_map[command] * qty
    total_amount += subtotal
    total_cups += qty
    order_lines.append(f"{command:<10}{price_map[command]:>6} 元{qty:>4} 杯{subtotal:>8} 元")
    print(f"已下单：{command} ×{qty} 杯，小计 {subtotal} 元")

# 基础层：统计结果
print("\n" + "=" * 46)
print(f"{'喵喵奶茶店营业统计':^42}")
print("=" * 46)

if order_lines:
    print("点单明细：")
    for line in order_lines:
        print("  " + line)

print(f"总销售额：{total_amount:.2f} 元")
print(f"总销量：{total_cups} 杯")
if total_cups > 0:
    best = max(sales, key=sales.get)
    print(f"销量最高：{best}（{sales[best]} 杯）")
else:
    print("本次没有点单")

# 挑战层：分类统计
print("-" * 46)
print("分类统计：")
for category, drinks in menu.items():
    cat_cups = 0
    cat_amount = 0
    for name in drinks:
        cat_cups += sales[name]
        cat_amount += sales[name] * price_map[name]
    print(f"  {category}：销量 {cat_cups} 杯，销售额 {cat_amount:.2f} 元")
print("=" * 46)
