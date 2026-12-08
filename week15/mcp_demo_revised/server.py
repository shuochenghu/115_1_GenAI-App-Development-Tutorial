# 用途：教師固定資料MCP server（修訂版）；先備：requirements.txt；0次API
"""由client自動啟動stdio；每個程序只服務一個示範session，不開HTTP埠。"""
import hashlib
import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("第15週固定文件工具")
FIXTURE = json.loads((Path(__file__).parent / "fixture.json").read_text(encoding="utf-8"))
# 一個stdio程序對應一個client；新程序沒有前次來源，新搜尋也先清空。
sources = {}


@mcp.tool()
def search_official(search_query: str, scope: str) -> dict:
    """search_query必填1～80字元、不可含網址或換行；scope必填Streamlit。回傳固定候選。"""
    sources.clear()
    query = search_query.strip()
    if (not 1 <= len(query) <= 80 or scope != "Streamlit"
            or any(s in search_query.lower() for s in ("://", "www.", "\n", "\r"))):
        raise ValueError("搜尋規格不合格：只接受Streamlit範圍與短關鍵字")
    # 這是固定資料示範，其他主題回傳空候選，不能假稱真的做了搜尋。
    matched = any(s in query.lower() for s in ("form", "表單"))
    if matched:
        sources["s1"] = FIXTURE["page"]
    candidates = [{"source_id": sid, "url": p["url"], "title": p["title"]}
                  for sid, p in sources.items()]
    return {"ok": True, "query": query, "search_summary": "fixture：表單示意候選" if matched else "fixture：無候選",
            "candidates": candidates, "mode": "fixture"}


@mcp.tool()
def read_official_page(source_id: str) -> dict:
    """source_id必填本次搜尋登記的代號；只回固定HTML片段，不抓網頁。"""
    if source_id not in sources:
        raise ValueError("未知來源：請先搜尋本次session的候選")
    page = sources[source_id]
    excerpt = page["excerpt"][:6000]
    return {"ok": True, "source_id": source_id, "url": page["url"], "mode": "fixture",
            "excerpt": excerpt, "sha256": hashlib.sha256(excerpt.encode("utf-8")).hexdigest(),
            "truncated": len(page["excerpt"]) > 6000, "read_at_utc": None,
            "fixture_created": FIXTURE["created"], "html": page["html"]}


if __name__ == "__main__":
    # stdout留給JSON-RPC；操作提示由client顯示，不能在這裡print。
    mcp.run(transport="stdio")
