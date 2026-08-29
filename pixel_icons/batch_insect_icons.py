#!/usr/bin/env python3
"""
昆虫帝国主题像素图标生成器 v3
- 100x100 像素画布
- 黑色背景, 白色图案
- 更精细的几何形状, 更像 RekMOD 风格
用法: python batch_insect_icons.py
"""

import os
import math
from PIL import Image, ImageDraw

OUTPUT_DIR = "pixel_icons/insect_empire"
ICON_SIZE = 100

WHITE = (255, 255, 255, 255)
LIGHT_GRAY = (180, 180, 180, 255)
DARK_GRAY = (100, 100, 100, 255)
BLACK = (0, 0, 0, 255)


def new_canvas():
    return Image.new("RGBA", (ICON_SIZE, ICON_SIZE), BLACK)


def save_icon(img, name):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, f"{name}.png")
    img.save(path)
    print(f"  [OK] {path}")


def draw_ant_worker():
    """工蚁 - 侧视图, 清晰三体节"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 头部 (圆形)
    d.ellipse([55, 18, 72, 32], fill=WHITE)
    # 触角
    d.line([60, 20, 52, 8], fill=WHITE, width=2)
    d.line([65, 19, 72, 6], fill=WHITE, width=2)
    d.ellipse([50, 6, 54, 10], fill=WHITE)
    d.ellipse([70, 4, 74, 8], fill=WHITE)
    # 胸部
    d.ellipse([42, 28, 58, 42], fill=WHITE)
    # 腹部 (大)
    d.ellipse([22, 32, 48, 52], fill=WHITE)
    # 六条腿
    legs = [(50, 40, 55, 58), (46, 42, 48, 60), (42, 42, 40, 60),
            (42, 42, 35, 58), (38, 44, 30, 60), (35, 44, 25, 58)]
    for x1, y1, x2, y2 in legs:
        d.line([x1, y1, x2, y2], fill=WHITE, width=2)
    return img


def draw_ant_soldier():
    """兵蚁 - 大头 + 大颚"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 大头
    d.ellipse([45, 12, 75, 38], fill=WHITE)
    # 大颚
    d.polygon([50, 22, 28, 15, 32, 20], fill=WHITE)
    d.polygon([50, 32, 28, 40, 32, 35], fill=WHITE)
    # 触角
    d.line([55, 15, 45, 3], fill=WHITE, width=2)
    d.line([65, 14, 72, 2], fill=WHITE, width=2)
    d.ellipse([43, 1, 47, 5], fill=WHITE)
    d.ellipse([70, 0, 74, 4], fill=WHITE)
    # 胸腹
    d.ellipse([28, 32, 50, 50], fill=WHITE)
    d.ellipse([12, 36, 35, 54], fill=WHITE)
    # 腿
    for x1, y1, x2, y2 in [(42, 48, 48, 65), (38, 50, 40, 67),
                             (34, 50, 32, 67), (30, 52, 22, 65),
                             (25, 52, 18, 65), (20, 52, 12, 63)]:
        d.line([x1, y1, x2, y2], fill=WHITE, width=2)
    return img


def draw_ant_queen():
    """蚁后 - 大腹 + 皇冠"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 皇冠
    d.polygon([35, 18, 40, 6, 45, 14, 50, 4, 55, 14, 60, 6, 65, 18], fill=WHITE)
    # 头部
    d.ellipse([38, 20, 62, 36], fill=WHITE)
    # 胸部
    d.ellipse([35, 34, 65, 50], fill=WHITE)
    # 大腹部
    d.ellipse([25, 46, 75, 78], fill=WHITE)
    # 腿
    for x in [35, 45, 55, 65]:
        d.line([x, 50, x - 5, 72], fill=WHITE, width=2)
        d.line([x, 50, x + 5, 72], fill=WHITE, width=2)
    return img


def draw_beetle():
    """甲虫 - 俯视图, 锹甲风格"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 头部
    d.ellipse([40, 18, 60, 34], fill=WHITE)
    # 大颚 (向上弯曲)
    d.polygon([44, 20, 35, 5, 40, 12], fill=WHITE)
    d.polygon([56, 20, 65, 5, 60, 12], fill=WHITE)
    # 前胸背板
    d.ellipse([36, 30, 64, 46], fill=WHITE)
    # 鞘翅 (左右两半)
    d.ellipse([30, 42, 50, 78], fill=WHITE)
    d.ellipse([50, 42, 70, 78], fill=WHITE)
    # 中线
    d.line([50, 32, 50, 76], fill=BLACK, width=2)
    # 腿 (每侧3条)
    for side in [-1, 1]:
        cx = 50 + side * 18
        for i, y in enumerate([42, 52, 62]):
            d.line([cx, y, cx + side * 10, y + 8], fill=WHITE, width=2)
    return img


def draw_ladybug():
    """瓢虫 - 俯视图, 圆背 + 斑点"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([28, 22, 72, 72], fill=WHITE)
    # 头部
    d.ellipse([36, 16, 64, 34], fill=WHITE)
    # 中线
    d.line([50, 20, 50, 70], fill=BLACK, width=2)
    # 斑点 (左右对称)
    d.ellipse([33, 36, 43, 46], fill=BLACK)
    d.ellipse([57, 36, 67, 46], fill=BLACK)
    d.ellipse([36, 50, 44, 58], fill=BLACK)
    d.ellipse([56, 50, 64, 58], fill=BLACK)
    d.ellipse([44, 58, 52, 66], fill=BLACK)
    # 触角
    d.line([42, 18, 34, 8], fill=WHITE, width=2)
    d.line([58, 18, 66, 8], fill=WHITE, width=2)
    return img


def draw_bee():
    """蜜蜂 - 俯视图"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 翅膀 (半透明效果用浅灰)
    d.ellipse([10, 22, 48, 48], fill=LIGHT_GRAY)
    d.ellipse([52, 22, 90, 48], fill=LIGHT_GRAY)
    # 身体
    d.ellipse([40, 20, 60, 72], fill=WHITE)
    # 头部
    d.ellipse([42, 18, 58, 32], fill=WHITE)
    # 条纹
    d.rectangle([43, 42, 57, 46], fill=BLACK)
    d.rectangle([43, 52, 57, 56], fill=BLACK)
    d.rectangle([44, 62, 56, 66], fill=BLACK)
    # 触角
    d.line([45, 20, 38, 10], fill=WHITE, width=2)
    d.line([55, 20, 62, 10], fill=WHITE, width=2)
    # 尾针
    d.polygon([47, 72, 53, 72, 50, 80], fill=WHITE)
    return img


def draw_butterfly():
    """蝴蝶 - 俯视图, 展开翅膀"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([46, 18, 54, 78], fill=WHITE)
    # 触角
    d.line([48, 20, 38, 6], fill=WHITE, width=2)
    d.line([52, 20, 62, 6], fill=WHITE, width=2)
    d.ellipse([36, 4, 40, 8], fill=WHITE)
    d.ellipse([60, 4, 64, 8], fill=WHITE)
    # 上翅膀
    d.ellipse([8, 14, 50, 52], fill=WHITE)
    d.ellipse([50, 14, 92, 52], fill=WHITE)
    # 下翅膀
    d.ellipse([12, 46, 50, 76], fill=WHITE)
    d.ellipse([50, 46, 88, 76], fill=WHITE)
    # 翅膀花纹
    d.ellipse([18, 24, 32, 38], fill=BLACK)
    d.ellipse([68, 24, 82, 38], fill=BLACK)
    d.ellipse([22, 54, 34, 66], fill=BLACK)
    d.ellipse([66, 54, 78, 66], fill=BLACK)
    return img


def draw_dragonfly():
    """蜻蜓 - 俯视图, 长身 + 四翼"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([44, 14, 56, 82], fill=WHITE)
    # 头部
    d.ellipse([40, 10, 60, 24], fill=WHITE)
    # 大复眼
    d.ellipse([38, 11, 46, 18], fill=BLACK)
    d.ellipse([54, 11, 62, 18], fill=BLACK)
    # 四片翅膀
    d.ellipse([4, 18, 46, 42], fill=LIGHT_GRAY)
    d.ellipse([54, 18, 96, 42], fill=LIGHT_GRAY)
    d.ellipse([4, 40, 46, 62], fill=LIGHT_GRAY)
    d.ellipse([54, 40, 96, 62], fill=LIGHT_GRAY)
    # 翅脉
    for y in [28, 50]:
        d.line([10, y, 44, y], fill=BLACK, width=1)
        d.line([56, y, 90, y], fill=BLACK, width=1)
    # 尾
    d.polygon([46, 80, 54, 80, 50, 90], fill=WHITE)
    return img


def draw_mantis():
    """螳螂 - 侧视图, 标志折叠前臂"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 三角头
    d.polygon([42, 14, 58, 14, 52, 28], fill=WHITE)
    # 触角
    d.line([45, 16, 36, 4], fill=WHITE, width=2)
    d.line([54, 16, 62, 4], fill=WHITE, width=2)
    # 折叠前臂 (标志性)
    d.line([50, 26, 36, 38], fill=WHITE, width=3)
    d.line([36, 38, 42, 50], fill=WHITE, width=3)
    d.line([50, 26, 64, 38], fill=WHITE, width=3)
    d.line([64, 38, 58, 50], fill=WHITE, width=3)
    # 胸部
    d.ellipse([42, 26, 58, 42], fill=WHITE)
    # 腹部
    d.ellipse([40, 40, 60, 68], fill=WHITE)
    # 后腿
    d.line([44, 62, 32, 80], fill=WHITE, width=2)
    d.line([56, 62, 68, 80], fill=WHITE, width=2)
    d.line([50, 66, 50, 82], fill=WHITE, width=2)
    return img


def draw_scorpion():
    """蝎子 - 俯视图, 双钳 + 弯尾"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([36, 36, 64, 58], fill=WHITE)
    # 左钳
    d.ellipse([10, 26, 36, 44], fill=WHITE)
    d.line([22, 34, 4, 28], fill=WHITE, width=3)
    d.line([22, 36, 4, 40], fill=WHITE, width=3)
    # 右钳
    d.ellipse([64, 26, 90, 44], fill=WHITE)
    d.line([78, 34, 96, 28], fill=WHITE, width=3)
    d.line([78, 36, 96, 40], fill=WHITE, width=3)
    # 腿
    for i in range(4):
        y = 38 + i * 5
        d.line([36, y, 20, y + 8], fill=WHITE, width=2)
        d.line([64, y, 80, y + 8], fill=WHITE, width=2)
    # 尾巴 (弯向上)
    d.line([50, 36, 50, 18], fill=WHITE, width=3)
    d.line([50, 18, 56, 10], fill=WHITE, width=3)
    d.line([56, 10, 62, 6], fill=WHITE, width=3)
    # 毒针
    d.ellipse([60, 4, 66, 10], fill=WHITE)
    return img


def draw_spider():
    """蜘蛛 - 俯视图, 圆身 + 八足"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 头胸部
    d.ellipse([38, 32, 62, 50], fill=WHITE)
    # 腹部 (大)
    d.ellipse([34, 48, 66, 72], fill=WHITE)
    # 八条腿
    legs = [
        (40, 36, 14, 16), (40, 40, 10, 30),
        (40, 44, 12, 48), (40, 48, 16, 64),
        (60, 36, 86, 16), (60, 40, 90, 30),
        (60, 44, 88, 48), (60, 48, 84, 64),
    ]
    for x1, y1, x2, y2 in legs:
        d.line([x1, y1, x2, y2], fill=WHITE, width=2)
    return img


def draw_caterpillar():
    """毛虫 - 侧视图, 长条 + 多足"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体节段
    segments = [(22, 34, 36, 52), (32, 30, 46, 48), (42, 28, 56, 46),
                (52, 28, 66, 46), (62, 30, 76, 48), (72, 34, 84, 52)]
    for x1, y1, x2, y2 in segments:
        d.ellipse([x1, y1, x2, y2], fill=WHITE)
    # 头部
    d.ellipse([16, 32, 30, 52], fill=WHITE)
    # 触角
    d.line([20, 34, 14, 24], fill=WHITE, width=2)
    d.line([25, 32, 20, 22], fill=WHITE, width=2)
    # 足
    for x in [32, 42, 52, 62, 72]:
        d.line([x, 48, x - 3, 62], fill=WHITE, width=2)
    return img


def draw_cocoon():
    """茧 - 椭圆形 + 纹理"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 茧主体
    d.ellipse([32, 16, 68, 72], fill=WHITE)
    # 纹理线
    for y in [26, 36, 46, 56, 64]:
        d.line([36, y, 64, y], fill=BLACK, width=1)
    # 顶部丝线
    d.line([50, 16, 50, 8], fill=WHITE, width=2)
    d.line([47, 6, 53, 6], fill=WHITE, width=2)
    # 叶子
    d.ellipse([42, 2, 58, 12], fill=LIGHT_GRAY)
    return img


def draw_anthill():
    """蚁丘 - 穹顶 + 入口"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 穹顶
    d.ellipse([16, 32, 84, 78], fill=WHITE)
    # 入口
    d.ellipse([42, 60, 58, 78], fill=BLACK)
    # 小土堆
    d.ellipse([26, 56, 40, 70], fill=LIGHT_GRAY)
    d.ellipse([60, 56, 74, 70], fill=LIGHT_GRAY)
    # 地面线
    d.line([10, 78, 90, 78], fill=WHITE, width=2)
    return img


def draw_honeycomb():
    """蜂巢 - 六边形网格"""
    img = new_canvas()
    d = ImageDraw.Draw(img)

    def hexagon(cx, cy, r, fill):
        pts = []
        for i in range(6):
            angle = math.pi / 3 * i - math.pi / 6
            pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
        d.polygon(pts, fill=fill)

    positions = [(50, 28), (32, 46), (68, 46), (32, 66), (68, 66), (50, 82)]
    for cx, cy in positions:
        hexagon(cx, cy, 14, WHITE)
        hexagon(cx, cy, 10, BLACK)
    return img


def draw_egg_cluster():
    """虫卵 - 一簇椭圆形"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    eggs = [(36, 28, 48, 42), (46, 24, 58, 38), (56, 28, 68, 42),
            (32, 38, 44, 52), (42, 36, 54, 50), (52, 36, 64, 50),
            (62, 38, 74, 52), (38, 48, 50, 62), (48, 46, 60, 60),
            (58, 48, 70, 62)]
    for x1, y1, x2, y2 in eggs:
        d.ellipse([x1, y1, x2, y2], fill=WHITE)
    # 叶子
    d.ellipse([26, 58, 78, 72], fill=LIGHT_GRAY)
    return img


def draw_leaf():
    """叶子"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 叶片
    d.ellipse([22, 22, 78, 58], fill=WHITE)
    # 主脉
    d.line([30, 40, 72, 40], fill=BLACK, width=2)
    # 侧脉
    for x in [38, 48, 58, 68]:
        d.line([x, 40, x + 4, 30], fill=BLACK, width=1)
        d.line([x, 40, x + 4, 50], fill=BLACK, width=1)
    # 叶柄
    d.line([74, 40, 88, 42], fill=WHITE, width=2)
    return img


def draw_mandibles_cross():
    """交叉大颚"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 左颚
    d.polygon([20, 72, 50, 28, 54, 30, 24, 76], fill=WHITE)
    # 右颚
    d.polygon([80, 72, 50, 28, 46, 30, 76, 76], fill=WHITE)
    # 中心
    d.ellipse([44, 24, 56, 36], fill=WHITE)
    return img


def draw_colony_emblem():
    """蚁群徽记"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 中心六边形
    pts = []
    for i in range(6):
        angle = math.pi / 3 * i
        pts.append((50 + 14 * math.cos(angle), 50 + 14 * math.sin(angle)))
    d.polygon(pts, fill=WHITE)
    # 周围蚁头
    for angle_deg in [0, 60, 120, 180, 240, 300]:
        angle = math.radians(angle_deg)
        cx = 50 + 28 * math.cos(angle)
        cy = 50 + 28 * math.sin(angle)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=WHITE)
    return img


def draw_venom():
    """毒液 - 水滴"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 水滴
    d.polygon([50, 14, 28, 54, 72, 54], fill=WHITE)
    d.ellipse([28, 50, 72, 74], fill=WHITE)
    # 内部
    d.ellipse([42, 54, 52, 64], fill=BLACK)
    # 滴落
    d.ellipse([47, 74, 53, 82], fill=WHITE)
    return img


def draw_antennae():
    """触角"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 左触角
    d.line([46, 82, 32, 42], fill=WHITE, width=3)
    d.line([32, 42, 22, 20], fill=WHITE, width=3)
    d.ellipse([17, 14, 27, 24], fill=WHITE)
    # 右触角
    d.line([54, 82, 68, 42], fill=WHITE, width=3)
    d.line([68, 42, 78, 20], fill=WHITE, width=3)
    d.ellipse([73, 14, 83, 24], fill=WHITE)
    # 基部
    d.ellipse([42, 78, 58, 90], fill=WHITE)
    # 信号波
    d.arc([10, 10, 34, 34], 180, 270, fill=LIGHT_GRAY, width=2)
    d.arc([66, 10, 90, 34], 270, 360, fill=LIGHT_GRAY, width=2)
    return img


def draw_web():
    """蛛网"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    cx, cy = 50, 50
    # 放射线
    for i in range(8):
        angle = math.pi / 4 * i
        x2 = cx + 42 * math.cos(angle)
        y2 = cy + 42 * math.sin(angle)
        d.line([cx, cy, x2, y2], fill=WHITE, width=2)
    # 螺旋圈
    for r in [12, 24, 36]:
        pts = []
        for i in range(8):
            angle = math.pi / 4 * i
            pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
        for i in range(8):
            d.line([pts[i], pts[(i + 1) % 8]], fill=WHITE, width=1)
    return img


def draw_wasp():
    """黄蜂 - 细腰 + 尖腹"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 翅膀
    d.ellipse([8, 20, 46, 48], fill=LIGHT_GRAY)
    d.ellipse([54, 20, 92, 48], fill=LIGHT_GRAY)
    # 头部
    d.ellipse([40, 16, 60, 30], fill=WHITE)
    # 细腰
    d.ellipse([44, 30, 56, 38], fill=WHITE)
    # 尖腹
    d.polygon([44, 36, 56, 36, 54, 54, 50, 74, 46, 54], fill=WHITE)
    # 条纹
    d.rectangle([45, 40, 55, 43], fill=BLACK)
    d.rectangle([46, 48, 54, 51], fill=BLACK)
    d.rectangle([47, 56, 53, 59], fill=BLACK)
    # 触角
    d.line([44, 18, 36, 8], fill=WHITE, width=2)
    d.line([56, 18, 64, 8], fill=WHITE, width=2)
    return img


def draw_moth():
    """飞蛾 - 宽翅 + 羽毛触角"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([44, 18, 56, 74], fill=WHITE)
    # 上翅膀
    d.ellipse([6, 14, 50, 48], fill=WHITE)
    d.ellipse([50, 14, 94, 48], fill=WHITE)
    # 下翅膀
    d.ellipse([10, 44, 50, 74], fill=WHITE)
    d.ellipse([50, 44, 90, 74], fill=WHITE)
    # 花纹
    d.ellipse([16, 24, 30, 38], fill=BLACK)
    d.ellipse([70, 24, 84, 38], fill=BLACK)
    # 羽毛触角
    for side in [-1, 1]:
        x = 50 + side * 5
        for i in range(5):
            y = 20 + i * 4
            d.line([x, y, x + side * (8 - i), y - 3], fill=WHITE, width=1)
    return img


def draw_fly():
    """苍蝇"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 大复眼
    d.ellipse([34, 14, 46, 28], fill=WHITE)
    d.ellipse([54, 14, 66, 28], fill=WHITE)
    # 身体
    d.ellipse([38, 26, 62, 64], fill=WHITE)
    # 翅膀
    d.ellipse([14, 28, 42, 52], fill=LIGHT_GRAY)
    d.ellipse([58, 28, 86, 52], fill=LIGHT_GRAY)
    # 条纹
    d.rectangle([42, 38, 58, 41], fill=BLACK)
    d.rectangle([42, 48, 58, 51], fill=BLACK)
    return img


def draw_mosquito():
    """蚊子"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 翅膀
    d.ellipse([14, 24, 48, 48], fill=LIGHT_GRAY)
    d.ellipse([52, 24, 86, 48], fill=LIGHT_GRAY)
    # 身体
    d.ellipse([44, 20, 56, 68], fill=WHITE)
    # 长嘴
    d.line([50, 20, 50, 6], fill=WHITE, width=2)
    # 细腿
    for side in [-1, 1]:
        for i in range(3):
            y = 34 + i * 10
            d.line([50 + side * 6, y, 50 + side * 18, y + 4], fill=WHITE, width=1)
    # 触角
    d.line([46, 22, 38, 12], fill=WHITE, width=1)
    d.line([54, 22, 62, 12], fill=WHITE, width=1)
    return img


def draw_cricket():
    """蟋蟀"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([26, 24, 64, 48], fill=WHITE)
    # 头
    d.ellipse([20, 20, 40, 38], fill=WHITE)
    # 长触角
    d.line([25, 24, 8, 8], fill=WHITE, width=2)
    d.line([30, 22, 14, 6], fill=WHITE, width=2)
    # 大后腿
    d.ellipse([50, 44, 74, 64], fill=WHITE)
    d.line([62, 60, 70, 78], fill=WHITE, width=3)
    # 前腿
    d.line([30, 46, 24, 64], fill=WHITE, width=2)
    d.line([40, 46, 38, 64], fill=WHITE, width=2)
    # 翅膀
    d.ellipse([34, 20, 64, 40], fill=LIGHT_GRAY)
    return img


def draw_cockroach():
    """蟑螂"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 身体
    d.ellipse([30, 24, 70, 68], fill=WHITE)
    # 头
    d.ellipse([34, 18, 66, 36], fill=WHITE)
    # 长触角
    d.line([40, 20, 14, 4], fill=WHITE, width=2)
    d.line([60, 20, 86, 4], fill=WHITE, width=2)
    # 腿
    for side in [-1, 1]:
        for i in range(3):
            y = 34 + i * 10
            d.line([50 + side * 18, y, 50 + side * 28, y + 6], fill=WHITE, width=2)
    # 翅膀中线
    d.line([50, 26, 50, 66], fill=BLACK, width=1)
    return img


def draw_termite():
    """白蚁"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 头
    d.ellipse([28, 18, 48, 36], fill=WHITE)
    # 胸
    d.ellipse([42, 24, 60, 44], fill=WHITE)
    # 腹
    d.ellipse([52, 28, 78, 56], fill=WHITE)
    # 触角
    d.line([33, 20, 24, 10], fill=WHITE, width=2)
    d.line([40, 18, 34, 8], fill=WHITE, width=2)
    # 腿
    for x in [45, 52, 60]:
        d.line([x, 42, x - 3, 60], fill=WHITE, width=2)
        d.line([x, 42, x + 3, 60], fill=WHITE, width=2)
    return img


def draw_larva():
    """幼虫"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    segments = [(26, 28, 40, 46), (34, 24, 48, 42), (42, 22, 56, 40),
                (52, 22, 66, 40), (62, 24, 76, 42), (70, 28, 84, 46)]
    for x1, y1, x2, y2 in segments:
        d.ellipse([x1, y1, x2, y2], fill=WHITE)
    d.ellipse([20, 26, 34, 48], fill=WHITE)
    for x in [36, 46, 56, 66, 76]:
        d.line([x, 44, x, 54], fill=WHITE, width=2)
    return img


def draw_centipede():
    """蜈蚣"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    for i in range(10):
        x = 20 + i * 6
        d.ellipse([x, 40, x + 8, 54], fill=WHITE)
    d.ellipse([14, 38, 28, 56], fill=WHITE)
    d.line([18, 40, 8, 30], fill=WHITE, width=2)
    d.line([22, 38, 12, 28], fill=WHITE, width=2)
    for i in range(10):
        x = 23 + i * 6
        d.line([x, 42, x - 8, 32], fill=WHITE, width=1)
        d.line([x, 52, x - 8, 62], fill=WHITE, width=1)
    return img


def draw_aphid():
    """蚜虫"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    d.ellipse([36, 24, 64, 58], fill=WHITE)
    d.ellipse([38, 18, 62, 34], fill=WHITE)
    d.line([44, 20, 38, 10], fill=WHITE, width=2)
    d.line([56, 20, 62, 10], fill=WHITE, width=2)
    for x in [42, 50, 58]:
        d.line([x, 54, x - 3, 66], fill=WHITE, width=2)
        d.line([x, 54, x + 3, 66], fill=WHITE, width=2)
    return img


def draw_flea():
    """跳蚤"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    d.ellipse([36, 24, 60, 54], fill=WHITE)
    d.ellipse([32, 26, 48, 44], fill=WHITE)
    d.line([36, 28, 28, 18], fill=WHITE, width=2)
    d.ellipse([46, 50, 70, 68], fill=WHITE)
    d.line([58, 64, 66, 80], fill=WHITE, width=3)
    d.line([40, 52, 34, 66], fill=WHITE, width=2)
    return img


def draw_wings():
    """翅膀"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    d.ellipse([6, 20, 50, 54], fill=WHITE)
    d.ellipse([50, 20, 94, 54], fill=WHITE)
    d.line([16, 34, 46, 30], fill=BLACK, width=1)
    d.line([16, 40, 46, 40], fill=BLACK, width=1)
    d.line([54, 30, 84, 34], fill=BLACK, width=1)
    d.line([54, 40, 84, 40], fill=BLACK, width=1)
    return img


def draw_hive_nation():
    """蜂巢国度徽记"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 外六边形
    pts = []
    for i in range(6):
        angle = math.pi / 3 * i - math.pi / 6
        pts.append((50 + 40 * math.cos(angle), 50 + 40 * math.sin(angle)))
    d.polygon(pts, fill=WHITE)
    # 内六边形
    pts2 = []
    for i in range(6):
        angle = math.pi / 3 * i - math.pi / 6
        pts2.append((50 + 24 * math.cos(angle), 50 + 24 * math.sin(angle)))
    d.polygon(pts2, fill=BLACK)
    # 中心蜂
    d.ellipse([42, 38, 58, 56], fill=WHITE)
    d.ellipse([44, 41, 56, 53], fill=BLACK)
    d.rectangle([45, 43, 55, 46], fill=WHITE)
    d.rectangle([45, 48, 55, 51], fill=WHITE)
    return img


def draw_bombardier():
    """炮蚁/放屁虫 - 战斗单位"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 装甲身体
    d.ellipse([30, 28, 70, 64], fill=WHITE)
    # 头部 (带角)
    d.ellipse([32, 20, 68, 40], fill=WHITE)
    # 角
    d.polygon([38, 24, 30, 6, 42, 16], fill=WHITE)
    d.polygon([62, 24, 70, 6, 58, 16], fill=WHITE)
    # 炮口
    d.ellipse([64, 38, 84, 54], fill=WHITE)
    d.ellipse([72, 42, 80, 50], fill=BLACK)
    # 腿
    for x in [38, 48, 58]:
        d.line([x, 62, x - 5, 80], fill=WHITE, width=2)
        d.line([x, 62, x + 5, 80], fill=WHITE, width=2)
    # 装甲纹理
    d.arc([34, 30, 66, 54], 0, 180, fill=BLACK, width=1)
    return img


def draw_breeders():
    """繁殖池"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 池
    d.rectangle([20, 34, 80, 74], fill=WHITE)
    d.rectangle([24, 38, 76, 70], fill=BLACK)
    # 卵
    d.ellipse([30, 44, 42, 54], fill=WHITE)
    d.ellipse([44, 46, 56, 56], fill=WHITE)
    d.ellipse([58, 44, 70, 54], fill=WHITE)
    d.ellipse([36, 54, 46, 62], fill=WHITE)
    d.ellipse([52, 54, 62, 62], fill=WHITE)
    # 顶盖
    d.rectangle([16, 28, 84, 36], fill=WHITE)
    # 管道
    d.rectangle([74, 14, 84, 32], fill=WHITE)
    d.ellipse([72, 10, 86, 16], fill=WHITE)
    return img


def draw_holodeck():
    """全息室"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 建筑
    d.rectangle([26, 20, 74, 78], fill=WHITE)
    d.rectangle([30, 24, 70, 74], fill=BLACK)
    # 全息投影
    d.ellipse([40, 34, 60, 54], fill=WHITE)
    d.ellipse([43, 37, 57, 51], fill=BLACK)
    # 光束
    d.line([36, 54, 26, 74], fill=WHITE, width=1)
    d.line([64, 54, 74, 74], fill=WHITE, width=1)
    # 天线
    d.line([50, 20, 50, 10], fill=WHITE, width=2)
    d.ellipse([46, 6, 54, 12], fill=WHITE)
    # 信号波
    d.arc([38, 2, 62, 16], 180, 360, fill=LIGHT_GRAY, width=1)
    return img


def draw_great_hive():
    """大蜂巢"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 大六边形
    pts = []
    for i in range(6):
        angle = math.pi / 3 * i - math.pi / 6
        pts.append((50 + 42 * math.cos(angle), 50 + 42 * math.sin(angle)))
    d.polygon(pts, fill=WHITE)
    # 内部蜂窝
    for cx, cy, r in [(50, 28, 10), (34, 44, 10), (66, 44, 10),
                       (34, 62, 10), (66, 62, 10), (50, 74, 10)]:
        hex_pts = []
        for i in range(6):
            a = math.pi / 3 * i
            hex_pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.polygon(hex_pts, fill=BLACK)
    # 中心王座
    d.ellipse([42, 42, 58, 58], fill=WHITE)
    d.ellipse([45, 45, 55, 55], fill=BLACK)
    # 皇冠
    d.polygon([43, 44, 46, 38, 50, 42, 54, 38, 57, 44], fill=WHITE)
    return img


def draw_spawning_pool():
    """孵化池"""
    img = new_canvas()
    d = ImageDraw.Draw(img)
    # 池
    d.ellipse([16, 34, 84, 74], fill=WHITE)
    d.ellipse([20, 38, 80, 70], fill=BLACK)
    # 波纹
    d.arc([26, 42, 74, 60], 0, 180, fill=WHITE, width=1)
    d.arc([32, 48, 68, 64], 0, 180, fill=WHITE, width=1)
    # 浮出的卵
    d.ellipse([34, 28, 46, 40], fill=WHITE)
    d.ellipse([48, 26, 60, 38], fill=WHITE)
    d.ellipse([40, 24, 52, 36], fill=WHITE)
    # 气泡
    d.ellipse([54, 34, 60, 40], fill=WHITE)
    d.ellipse([30, 38, 34, 42], fill=WHITE)
    return img


ICON_FUNCS = {
    "ant_worker": draw_ant_worker,
    "ant_soldier": draw_ant_soldier,
    "ant_queen": draw_ant_queen,
    "beetle": draw_beetle,
    "ladybug": draw_ladybug,
    "bee": draw_bee,
    "wasp": draw_wasp,
    "moth": draw_moth,
    "butterfly": draw_butterfly,
    "dragonfly": draw_dragonfly,
    "fly": draw_fly,
    "mosquito": draw_mosquito,
    "spider": draw_spider,
    "scorpion": draw_scorpion,
    "mantis": draw_mantis,
    "cricket": draw_cricket,
    "cockroach": draw_cockroach,
    "caterpillar": draw_caterpillar,
    "larva": draw_larva,
    "centipede": draw_centipede,
    "termite": draw_termite,
    "aphid": draw_aphid,
    "flea": draw_flea,
    "anthill": draw_anthill,
    "honeycomb": draw_honeycomb,
    "web": draw_web,
    "cocoon": draw_cocoon,
    "egg_cluster": draw_egg_cluster,
    "leaf": draw_leaf,
    "mandibles_cross": draw_mandibles_cross,
    "colony_emblem": draw_colony_emblem,
    "venom": draw_venom,
    "antennae": draw_antennae,
    "wings": draw_wings,
    "hive_nation": draw_hive_nation,
    "bombardier": draw_bombardier,
    "breeders": draw_breeders,
    "holodeck": draw_holodeck,
    "great_hive": draw_great_hive,
    "spawning_pool": draw_spawning_pool,
}


def main():
    print(f"Insect Empire Icon Generator v3")
    print(f"   Generating {len(ICON_FUNCS)} icons -> {OUTPUT_DIR}/")
    print(f"   Size: {ICON_SIZE}x{ICON_SIZE}\n")

    for name, func in ICON_FUNCS.items():
        try:
            img = func()
            save_icon(img, name)
        except Exception as e:
            print(f"  [FAIL] {name}: {e}")

    print(f"\nDone!")


if __name__ == "__main__":
    main()
