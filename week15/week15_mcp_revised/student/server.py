# 用途：青嵐宿舍規定MCP server（第15週修訂版）；先備：requirements.txt；0次API
"""由app.py自動啟動，不用自己執行。資料是虛構的宿舍規定，不連外網、不讀金鑰。

提供三種能力：工具search_rules與get_contact、資源rules://…、提示範本explain_rule。
stdout是MCP傳訊息的通道，所以這支程式不能用print。
"""
import json
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

DATA = json.loads((Path(__file__).resolve().parents[1] / "data/rules.json").read_text(encoding="utf-8"))
RULES = DATA["rules"]          # {標題: 規定全文}
CONTACTS = DATA["contacts"]    # {主題: {"unit": 負責單位, "how": 聯絡方式}}

server = MCPServer("青嵐宿舍規定")


# ---------- 工具（tools）：由模型決定要不要用 ----------
@server.tool()
def search_rules(keyword: str) -> dict:
    """用關鍵字查宿舍規定，例如「訪客」或「漏水」。回傳符合的標題與全文。"""
    words = keyword.split()
    if not words:
        raise ToolError("關鍵字不能空白")
    matches = [{"title": title, "text": text} for title, text in RULES.items()
               if any(word in title + text for word in words)]
    return {"matches": matches}


@server.tool()
def get_contact(topic: str) -> dict:
    """查負責單位與聯絡方式。topic只能是：一般報修、緊急報修、外宿登記。"""
    # TODO A：topic不在CONTACTS時，用raise ToolError(...)回報；在的話，return那一筆資料。
    raise NotImplementedError("請完成A：get_contact")


# ---------- 資源（resources）：由App決定要不要讀 ----------
@server.resource("rules://catalog")
def catalog() -> str:
    """所有規定的標題。"""
    return "、".join(RULES)


@server.resource("rules://{title}")
def rule_text(title: str) -> str:
    """一條規定的全文。"""
    return RULES[title]


# ---------- 提示範本（prompts）：由使用者選用 ----------
@server.prompt()
def explain_rule(title: str) -> str:
    """請模型用簡單的話說明一條規定。"""
    return f"請用三句話，向新生說明這條宿舍規定：\n{RULES[title]}"


if __name__ == "__main__":
    server.run(transport="stdio")
