"""產生第12週6-2「截圖理解」的範例圖app_screenshot.png（只需執行一次；結果已放在sample_data，build不會覆蓋）。

用Pillow在本機畫一張虛構的Streamlit風格App截圖：不呼叫API、不需要網路，沒有版權與個資問題。
中文字使用Windows內建的微軟正黑體（msjh.ttc）；沒有這個字型的電腦重畫，結果會不同，所以和書桌圖、
12-1範例音檔一樣只產生一次，不放進build。換成自己的截圖時，用同名PNG取代並同步修改Notebook 6-2的人工基準表。

畫面內容（也是6-2的人工基準）：
| 位置 | 元件 | 內容 |
| 左側欄 | 設定 | 模型：gpt-5.4-mini；API金鑰欄顯示●●●●●●●●（遮住）；勾選「啟用真實API」 |
| 上方 | 標題 | 讀書計畫產生器 |
| 中間 | 輸入欄 | 期末考還有14天，要準備3科 |
| 中間 | 按鈕 | 產生計畫 |
| 下方 | 紅色錯誤框 | AuthenticationError：本次未取得可保存結果，請檢查設定或稍後手動重試。 |

執行：在Repo根目錄 .\\.venv\\Scripts\\python.exe -X utf8 scripts/make_week12_screenshot_sample.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "week12/week12_vision_revised/sample_data/app_screenshot.png"
FONT = Path("C:/Windows/Fonts/msjh.ttc")
FONT_BOLD = Path("C:/Windows/Fonts/msjhbd.ttc")
WIDTH, HEIGHT = 1000, 700
SIDEBAR = 270   # 左側欄寬度


def font(size, bold=False):
    path = FONT_BOLD if bold else FONT
    if not path.exists():
        raise SystemExit(f"找不到{path}：這支腳本需要Windows內建的微軟正黑體")
    return ImageFont.truetype(str(path), size)


def draw_screenshot():
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    text = (49, 51, 63)
    gray = (110, 112, 120)

    # 1. 瀏覽器上方：分頁與網址列（本機開發網址，不含任何真實網站）
    draw.rectangle([0, 0, WIDTH, 44], fill=(222, 225, 230))
    draw.rounded_rectangle([12, 8, 230, 44], radius=8, fill="white")
    draw.text((26, 15), "讀書計畫產生器", fill=text, font=font(15))
    draw.rounded_rectangle([250, 12, 760, 36], radius=12, fill=(245, 246, 248))
    draw.text((266, 14), "localhost:8501", fill=gray, font=font(15))

    # 2. 左側欄：設定（金鑰欄遮住）
    draw.rectangle([0, 44, SIDEBAR, HEIGHT], fill=(240, 242, 246))
    draw.text((24, 70), "設定", fill=text, font=font(24, bold=True))
    draw.text((24, 122), "模型", fill=text, font=font(16))
    draw.rounded_rectangle([24, 148, 246, 186], radius=6, fill="white", outline=(210, 212, 218))
    draw.text((36, 156), "gpt-5.4-mini", fill=text, font=font(16))
    draw.polygon([(222, 163), (234, 163), (228, 171)], fill=gray)
    draw.text((24, 210), "API金鑰", fill=text, font=font(16))
    draw.rounded_rectangle([24, 236, 246, 274], radius=6, fill="white", outline=(210, 212, 218))
    draw.text((36, 244), "●●●●●●●●", fill=text, font=font(14))
    draw.rounded_rectangle([24, 300, 42, 318], radius=4, fill=(255, 75, 75))
    draw.line([(28, 309), (32, 314), (39, 304)], fill="white", width=3)
    draw.text((52, 297), "啟用真實API", fill=text, font=font(16))

    # 3. 主畫面：標題、說明、輸入欄、按鈕
    left = SIDEBAR + 40
    draw.text((left, 76), "讀書計畫產生器", fill=text, font=font(36, bold=True))
    draw.text((left, 136), "輸入你的狀況，產生一週讀書計畫。", fill=gray, font=font(16))
    draw.text((left, 186), "你的狀況", fill=text, font=font(16))
    draw.rounded_rectangle([left, 212, WIDTH - 40, 312], radius=8, fill=(240, 242, 246))
    draw.text((left + 14, 226), "期末考還有14天，要準備3科", fill=text, font=font(18))
    draw.rounded_rectangle([left, 336, left + 130, 376], radius=8, fill="white", outline=(200, 202, 208))
    draw.text((left + 30, 344), "產生計畫", fill=text, font=font(17))

    # 4. 紅色錯誤框：和第12週App失敗時的訊息格式相同
    draw.rounded_rectangle([left, 410, WIDTH - 40, 486], radius=8, fill=(255, 236, 236))
    draw.text((left + 16, 420), "AuthenticationError：本次未取得可保存結果，", fill=(125, 53, 59), font=font(18))
    draw.text((left + 16, 450), "請檢查設定或稍後手動重試。", fill=(125, 53, 59), font=font(18))
    return image


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    draw_screenshot().save(TARGET, format="PNG", optimize=True)
    print("已產生", TARGET, f"（{WIDTH}×{HEIGHT}，{TARGET.stat().st_size} bytes）")


if __name__ == "__main__":
    main()
