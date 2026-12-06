"""產生第12週6-1「一般圖片描述」的範例圖desk_scene.png（只需執行一次；結果已放在sample_data，build不會覆蓋）。

用Pillow在本機畫一張虛構的書桌插畫：不呼叫API、不需要網路，沒有版權與個資問題。
不同Pillow版本的字型與反鋸齒結果可能不同，所以和12-1範例音檔一樣只產生一次，不放進build。
老師想改用自己拍的照片時，直接用同名PNG取代，並同步修改Notebook 6-1的人工基準表。

畫面內容（也是6-1的人工基準）：
| 物品 | 數量 | 位置 |
| 筆電（灰） | 1 | 中間 |
| 馬克杯（藍） | 1 | 右邊 |
| 鉛筆（黃） | 3 | 左下 |
| 蘋果（紅） | 2 | 右下 |
| 便利貼（淺綠，寫Quiz on Friday） | 1 | 筆電左邊 |
| 窗戶 | 1 | 左上 |

執行：在Repo根目錄 .\\.venv\\Scripts\\python.exe -X utf8 scripts/make_week12_scene_sample.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "week12/week12_vision_revised/sample_data/desk_scene.png"
WIDTH, HEIGHT = 1000, 700
DESK_TOP = 380   # 牆與桌面的分界線


def draw_scene():
    image = Image.new("RGB", (WIDTH, HEIGHT), (238, 230, 214))   # 米色牆
    draw = ImageDraw.Draw(image)

    # 1. 桌面：木頭色，加幾條木紋
    draw.rectangle([0, DESK_TOP, WIDTH, HEIGHT], fill=(176, 124, 78))
    for y in range(DESK_TOP + 40, HEIGHT, 70):
        draw.line([0, y, WIDTH, y + 6], fill=(160, 110, 68), width=3)
    draw.line([0, DESK_TOP, WIDTH, DESK_TOP], fill=(130, 88, 52), width=6)

    # 2. 窗戶（左上）：只有天空和雲，不放任何能猜出地點的景物
    draw.rectangle([60, 40, 300, 260], fill=(250, 250, 250))
    draw.rectangle([75, 55, 285, 245], fill=(150, 200, 240))
    draw.ellipse([105, 95, 185, 135], fill=(255, 255, 255))
    draw.ellipse([145, 80, 225, 130], fill=(255, 255, 255))
    draw.line([180, 55, 180, 245], fill=(250, 250, 250), width=10)
    draw.line([75, 150, 285, 150], fill=(250, 250, 250), width=10)

    # 3. 筆電（中間）：螢幕＋鍵盤底座
    draw.rounded_rectangle([390, 190, 630, 380], radius=10, fill=(90, 92, 98))
    draw.rectangle([405, 205, 615, 365], fill=(40, 44, 52))
    draw.polygon([(360, 380), (660, 380), (695, 430), (325, 430)], fill=(170, 172, 178))
    for row in range(3):
        for col in range(10):
            x = 385 + col * 26 + row * 4
            y = 388 + row * 12
            draw.rectangle([x, y, x + 18, y + 7], fill=(120, 122, 128))

    # 4. 便利貼（筆電左邊）：淺綠色，和黃色鉛筆分開
    draw.polygon([(190, 420), (305, 412), (312, 520), (196, 528)], fill=(190, 235, 170))
    font = ImageFont.load_default(size=22)
    draw.text((205, 440), "Quiz on", fill=(30, 30, 30), font=font)
    draw.text((205, 472), "Friday", fill=(30, 30, 30), font=font)

    # 5. 馬克杯（右邊）：藍色杯身＋把手
    draw.ellipse([838, 335, 898, 425], outline=(40, 90, 180), width=12)
    draw.rounded_rectangle([760, 320, 860, 450], radius=12, fill=(50, 105, 200))
    draw.ellipse([760, 310, 860, 332], fill=(35, 75, 150))

    # 6. 鉛筆3枝（左下）：橡皮擦→黃色筆身→木頭筆尖→筆芯
    for i, (x, y) in enumerate([(70, 575), (95, 615), (60, 655)]):
        length = 230 - i * 15
        draw.rectangle([x, y, x + 22, y + 16], fill=(235, 150, 160))
        draw.rectangle([x + 22, y, x + 26, y + 16], fill=(190, 190, 190))
        draw.rectangle([x + 26, y, x + length, y + 16], fill=(245, 200, 40))
        draw.polygon([(x + length, y), (x + length + 30, y + 8), (x + length, y + 16)], fill=(230, 200, 160))
        draw.polygon([(x + length + 20, y + 3), (x + length + 30, y + 8), (x + length + 20, y + 13)], fill=(50, 50, 50))

    # 7. 蘋果2顆（右下）：紅色果實＋梗＋葉子
    for cx, cy in [(790, 610), (885, 620)]:
        draw.ellipse([cx - 40, cy - 38, cx + 40, cy + 40], fill=(200, 35, 40))
        draw.ellipse([cx - 22, cy - 25, cx - 8, cy - 8], fill=(235, 110, 110))   # 反光
        draw.line([cx, cy - 38, cx + 4, cy - 58], fill=(100, 65, 30), width=5)
        draw.ellipse([cx + 6, cy - 60, cx + 30, cy - 46], fill=(70, 150, 60))
    return image


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    draw_scene().save(TARGET, format="PNG", optimize=True)
    print("已產生", TARGET, f"（{WIDTH}×{HEIGHT}，{TARGET.stat().st_size} bytes）")


if __name__ == "__main__":
    main()
