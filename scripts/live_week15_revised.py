"""第15週修訂版真實API試跑：1題、最多3次付費Responses；需加--yes才會送出。

用mcp==2.4.1的環境執行。只讀week15/week15_mcp_revised/.env，用教師版App同一份程式與stdio server；
結果存week15/live_check_record.json，不含金鑰。
"""
import asyncio
import json
from pathlib import Path
import sys

from dotenv import dotenv_values
from mcp import Client, StdioServerParameters
from openai import OpenAI

PACKAGE = Path(__file__).resolve().parents[1] / "week15/week15_mcp_revised"
QUESTION = "寢室天花板漏水了，規定怎麼處理？要怎麼聯絡？"


async def run(app, key, model):
    server = StdioServerParameters(command=sys.executable, args=[str(PACKAGE / "teacher/server.py")])
    with OpenAI(api_key=key, max_retries=0, timeout=60) as openai_client:
        async with Client(server) as client:
            return await app["ask_model"](openai_client, client, QUESTION, model, app["ALLOWED_TOOLS"])


def main():
    settings = dotenv_values(PACKAGE / ".env")
    key = (settings.get("OPENAI_API_KEY") or "").strip()
    if not key or key == "your_api_key_here":
        sys.exit("0次API：week15/week15_mcp_revised/.env沒有可用的OPENAI_API_KEY")
    if "--yes" not in sys.argv:
        sys.exit("0次API：確認要付費請加--yes（1題，最多3次Responses）")
    # 只取App裡和Notebook相同的那一段，不啟動畫面。
    source = (PACKAGE / "teacher/app.py").read_text(encoding="utf-8").split("# ========== App專用")[0]
    app = {}
    exec(compile(source, "app.py", "exec"), app)
    record = asyncio.run(run(app, key, (settings.get("OPENAI_MODEL") or "gpt-5.4-mini").strip()))
    text = json.dumps(record, ensure_ascii=False, indent=2)
    assert key not in text
    (PACKAGE.parent / "live_check_record.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
