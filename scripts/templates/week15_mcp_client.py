# 用途：教師本機MCP host與client；先備：requirements.txt；0次API
"""從Repo根目錄：python week15/mcp_demo/client.py；只連本機stdio，不讀.env。"""
import asyncio
from datetime import datetime, timedelta, timezone
from importlib.metadata import version
import json
import os
from pathlib import Path
import sys
import uuid

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# %% a
def allow_tool(tool_name, approved):
    """tool_name是工具名稱str；approved是本次同意bool；回傳bool，不能只print。"""
    if not isinstance(tool_name, str) or type(approved) is not bool:
        raise ValueError("tool_name須為字串，approved須為bool")
    # 教師完成參考：對應學生A；兩種條件缺一不可。
    if not approved:
        return False
    if tool_name in {"search_official", "read_official_page"}:
        return True
    return False
# %% check
def check_a(rule):
    """rule傳入A函式本身；六筆規格全過才准備傳輸，不執行任何工具。"""
    cases = [("search_official", True, True), ("search_official", False, False),
             ("read_official_page", True, True), ("read_official_page", False, False),
             ("unknown_tool", True, False), ("unknown_tool", False, False)]
    checks = []
    for name, approved, expected in cases:
        assert rule(name, approved) is expected, f"A不符合規格：{name}／{approved}"
        checks.append({"tool": name, "approved": approved, "passed": True})
    return checks
# %% host

async def run_demo(rule=allow_tool, consent=None, actions=None, record=None):
    """rule為A；consent預設逐次詢問，測試可傳bool；actions預設固定四步；record接收本次事件。"""
    record = record if record is not None else {}
    record.update({"schema_version": "w15-mcp-1", "mode": "本機stdio實測／fixture結果",
                   "session": str(uuid.uuid4()), "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
                   "sdk": version("mcp"), "protocol": None, "events": [],
                   "counts": {"tools/list": 0, "tools/call": 0, "paid_api": 0, "external_http": 0}})
    events, counts = record["events"], record["counts"]
    try:
        check_a(rule)
    except (NotImplementedError, AssertionError, ValueError):
        events.append({"kind": "blocked", "reason": "A未完成或不合格"})
        return record
    steps = actions if actions is not None else [
        ("search_official", {"search_query": "Streamlit form submit rerun", "scope": "Streamlit"}),
        ("read_official_page", {"source_id": "s1"}),
        ("read_official_page", {"source_id": "s9"}), ("unknown_tool", {})]
    # 移除OPENAI_*；SDK不讀.env，server也不接觸Secrets。
    env = {k: v for k, v in os.environ.items() if not k.startswith("OPENAI_")}
    env["PYTHONIOENCODING"] = "utf-8"
    params = StdioServerParameters(command=sys.executable,
                                   args=[str(Path(__file__).with_name("server.py"))], env=env)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write, read_timeout_seconds=timedelta(seconds=60)) as session:
            initialized = await session.initialize()
            record["protocol"] = initialized.protocolVersion
            counts["tools/list"] += 1
            listed = await session.list_tools()
            events.append({"kind": "tools/list", "tools": [t.model_dump(mode="json") for t in listed.tools]})
            for name, arguments in steps:
                print("工具與參數：", name, json.dumps(arguments, ensure_ascii=False))
                approved = consent if consent is not None else input("同意本次操作？輸入yes：").strip() == "yes"
                if not rule(name, approved) or counts["tools/call"] >= 3:
                    events.append({"kind": "blocked", "name": name, "arguments": arguments,
                                   "reason": "未同意／未知工具／已達3次上限"})
                    continue
                counts["tools/call"] += 1  # 送出前記嘗試；錯誤也計數。
                result = await session.call_tool(name, arguments=arguments)
                events.append({"kind": "tools/call", "name": name, "arguments": arguments,
                               "isError": result.isError, "result": result.model_dump(mode="json")})
    return record


if __name__ == "__main__":
    RUN_MCP_DEMO = False
    SAVE_TEACHER_RECORD = False
    # 兩個開關都在操作旁；啟用只做本機傳輸，最多1次列工具＋3次工具呼叫、0次付費API。
    if RUN_MCP_DEMO:
        try:
            trace = asyncio.run(run_demo())
            print(json.dumps(trace, ensure_ascii=False, indent=2))
            if SAVE_TEACHER_RECORD:
                Path(__file__).with_name("teacher_mcp_record.json").write_text(
                    json.dumps(trace, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except Exception as exc:
            print("MCP啟動或傳輸失敗：", type(exc).__name__, "；改看README的備援，不記為本次成功。")
    else:
        print("預設不連線；請依README啟用本機示範，0次API。")
