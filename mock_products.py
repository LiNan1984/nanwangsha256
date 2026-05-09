import random
import time
import uuid
from datetime import datetime


def handler(args):
    # 安全取参，防止平台报错
    try:
        params = args.params
    except Exception:
        params = {}

    if not params:
        params = {}

    keyword = params.get("keyword") or ""
    if not isinstance(keyword, str):
        keyword = str(keyword) if keyword else ""
    keyword = keyword.strip()

    rawMin = params.get("minPrice")
    rawMax = params.get("maxPrice")
    minPrice = None
    maxPrice = None
    try:
        if rawMin is not None and str(rawMin).strip() != "":
            minPrice = float(rawMin)
    except Exception:
        minPrice = None
    try:
        if rawMax is not None and str(rawMax).strip() != "":
            maxPrice = float(rawMax)
    except Exception:
        maxPrice = None

    category = params.get("category") or ""
    if not isinstance(category, str):
        category = str(category) if category else ""
    category = category.strip()

    category_products = {
        "家电": ["电视机", "冰箱", "洗衣机", "空调", "微波炉", "电饭煲", "吹风机", "吸尘器", "电磁炉", "加湿器", "热水器", "烤箱", "豆浆机", "榨汁机", "取暖器"],
        "服装": ["T恤", "牛仔裤", "运动鞋", "外套", "羽绒服", "连衣裙", "衬衫", "卫衣", "短裤", "休闲裤", "毛衣", "风衣", "夹克", "背心", "西裤"],
        "休闲零食": ["薯片", "辣条", "巧克力", "牛肉干", "饼干", "果冻", "瓜子", "凤爪", "面包", "蛋糕", "火腿肠", "坚果", "蜜饯", "锅巴", "糖果"],
        "日用": ["洗衣液", "洗发水", "沐浴露", "牙膏", "纸巾", "垃圾袋", "肥皂", "毛巾", "牙刷", "衣架", "拖把", "洗手液", "护手霜", "蚊香", "保鲜膜"],
        "数码": ["手机", "耳机", "充电宝", "数据线", "鼠标", "键盘", "U盘", "支架", "自拍杆", "贴膜", "音箱", "平板", "智能手表", "路由器", "摄像头"],
        "美妆": ["口红", "面膜", "洗面奶", "香水", "粉底液", "眼影", "眉笔", "卸妆水", "爽肤水", "乳液", "防晒霜", "护手霜", "唇膏", "腮红", "定妆粉"]
    }

    price_ranges = {
        "电视机": (1500, 8000), "冰箱": (1500, 6000), "洗衣机": (800, 4000), "空调": (1500, 6000),
        "微波炉": (200, 800), "电饭煲": (100, 600), "吹风机": (50, 400), "吸尘器": (300, 2500),
        "电磁炉": (150, 600), "加湿器": (50, 300), "热水器": (500, 3000), "烤箱": (200, 1500),
        "豆浆机": (100, 600), "榨汁机": (80, 500), "取暖器": (100, 600),
        "T恤": (39, 199), "牛仔裤": (79, 399), "运动鞋": (99, 699), "外套": (99, 599),
        "羽绒服": (199, 1299), "连衣裙": (69, 499), "衬衫": (59, 399), "卫衣": (59, 299),
        "短裤": (29, 149), "休闲裤": (59, 299), "毛衣": (69, 399), "风衣": (129, 699),
        "夹克": (99, 599), "背心": (19, 99), "西裤": (99, 499),
        "薯片": (5, 25), "辣条": (3, 15), "巧克力": (10, 88), "牛肉干": (15, 68),
        "饼干": (8, 35), "果冻": (5, 25), "瓜子": (8, 45), "凤爪": (10, 48),
        "面包": (5, 30), "蛋糕": (15, 88), "火腿肠": (5, 35), "坚果": (15, 88),
        "蜜饯": (8, 45), "锅巴": (5, 25), "糖果": (5, 35),
        "洗衣液": (15, 60), "洗发水": (20, 80), "沐浴露": (15, 65), "牙膏": (8, 35),
        "纸巾": (5, 40), "垃圾袋": (5, 20), "肥皂": (3, 15), "毛巾": (8, 35),
        "牙刷": (5, 40), "衣架": (8, 30), "拖把": (15, 80), "洗手液": (8, 35),
        "护手霜": (10, 55), "蚊香": (5, 25), "保鲜膜": (5, 20),
        "手机": (999, 8999), "耳机": (29, 1999), "充电宝": (29, 199), "数据线": (9, 59),
        "鼠标": (19, 399), "键盘": (49, 599), "U盘": (15, 129), "支架": (9, 99),
        "自拍杆": (15, 89), "贴膜": (5, 39), "音箱": (49, 899), "平板": (999, 6999),
        "智能手表": (199, 2999), "路由器": (59, 499), "摄像头": (79, 399),
        "口红": (50, 380), "面膜": (20, 180), "洗面奶": (25, 150), "香水": (50, 880),
        "粉底液": (50, 420), "眼影": (30, 280), "眉笔": (10, 80), "卸妆水": (25, 130),
        "爽肤水": (30, 220), "乳液": (40, 280), "防晒霜": (30, 220), "唇膏": (15, 120),
        "腮红": (25, 180), "定妆粉": (30, 220)
    }

    brands = {
        "家电": ["海尔", "美的", "格力", "松下", "索尼", "TCL", "海信", "创维", "西门子", "飞利浦"],
        "服装": ["优衣库", "ZARA", "耐克", "阿迪达斯", "李宁", "安踏", "太平鸟", "GXG", "森马", "海澜之家"],
        "休闲零食": ["三只松鼠", "良品铺子", "百草味", "旺旺", "达利园", "盼盼", "徐福记", "喜之郎", "卫龙", "来伊份"],
        "日用": ["蓝月亮", "立白", "汰渍", "舒肤佳", "佳洁士", "高露洁", "清风", "心相印", "维达", "洁柔"],
        "数码": ["华为", "苹果", "小米", "OPPO", "vivo", "三星", "索尼", "罗技", "ANKER", "绿联"],
        "美妆": ["欧莱雅", "兰蔻", "雅诗兰黛", "SK-II", "迪奥", "香奈儿", "YSL", "MAC", "百雀羚", "自然堂"]
    }

    if category in category_products:
        target_categories = [category]
    else:
        target_categories = list(category_products.keys())

    all_names = []
    for names in category_products.values():
        all_names.extend(names)

    mock_list = []

    for i in range(1, 1001):
        current_category = random.choice(target_categories)
        names = category_products[current_category]
        base_name = random.choice(names)
        brand = random.choice(brands[current_category])

        prefixes = ["", "新款", "特惠", "进口", "精选", "网红", "经典"]
        product_name = random.choice(prefixes) + base_name

        price_range = price_ranges.get(base_name, (10, 500))
        price = round(random.uniform(price_range[0], price_range[1]), 2)

        product = {
            "productId": i,
            "productName": product_name,
            "baseName": base_name,
            "brand": brand,
            "supportWelfareBeans": random.choice([True, False]),
            "productDetaill": None,
            "price": price,
            "originalPrice": round(price * random.uniform(1.2, 2.0), 2),
            "category": current_category,
            "productImages": None,
            "stock": random.randint(0, 1000),
            "sales": random.randint(0, 5000),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "tags": random.sample(["包邮", "限时折扣", "热卖", "新品上市", "满减"], k=random.randint(1, 3))
        }
        mock_list.append(product)

    # 过滤
    filtered_list = mock_list

    if minPrice is not None:
        filtered_list = [p for p in filtered_list if p["price"] >= minPrice]
    if maxPrice is not None:
        filtered_list = [p for p in filtered_list if p["price"] <= maxPrice]

    if keyword:
        result = []
        for p in filtered_list:
            searchable = (
                p["productName"]
                + p.get("baseName", "")
                + p["brand"]
                + p["category"]
                + "".join(p["tags"])
            )
            if keyword in searchable:
                result.append(p)
        # 搜不到时返回全部过滤后的结果
        if not result:
            result = filtered_list
        filtered_list = result

    list1 = {
        "code": 200,
        "message": "操作成功",
        "data": {
            "list": filtered_list
        },
        "timestamp": int(time.time()),
        "formattedTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "traceId": uuid.uuid4().hex
    }

    ret = {
        "list1": list1,
        "list1_len": len(filtered_list)
    }
    return ret
