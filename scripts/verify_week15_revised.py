"""第15週修訂版：靜態／離線檢查與真正MCP SDK本機stdio整合，禁止外網。

預設要求全部通過；--offline-only只驗離線子集，不冒充SDK通過。
--record-backup在真正整合成功後保存本次傳輸預錄。安裝套件不在測試內執行。
"""
import argparse
import ast
from contextlib import redirect_stdout
import copy
import hashlib
import importlib.util
from io import StringIO
import json
import os
from pathlib import Path
import re
import runpy
import socket
import subprocess
import sys
import tempfile

from notebook_cell_notes import check_dependency_notes

ROOT = Path(__file__).resolve().parents[1]
BUILD = runpy.run_path(str(ROOT / "scripts/build_week15_revised.py"))
PACKAGE = BUILD["PACKAGE"]
STATS = {"offline_assertions": 0, "sdk_sessions": 0, "tools/list": 0, "tools/call": 0,
         "mock_api": 0, "paid_api": 0, "external_http": 0}
# Windows asyncio的本機socketpair可能需要loopback；禁止所有非loopback連線與DNS。
GUARD = '''import os, socket
for key in list(os.environ):
    if key.startswith("OPENAI_"):
        del os.environ[key]
original_connect = socket.socket.connect
original_connect_ex = socket.socket.connect_ex
original_sendto = socket.socket.sendto
def blocked_connect(self, address):
    if self.family in (socket.AF_INET, socket.AF_INET6) and address[0] not in ("127.0.0.1", "::1"):
        raise AssertionError("第15週測試禁止對外網路")
    return original_connect(self, address)
def blocked_connect_ex(self, address):
    if self.family in (socket.AF_INET, socket.AF_INET6) and address[0] not in ("127.0.0.1", "::1"):
        raise AssertionError("第15週測試禁止對外網路")
    return original_connect_ex(self, address)
def no_dns(*args, **kwargs):
    raise AssertionError("第15週測試禁止DNS")
def blocked_sendto(self, data, *args):
    address = args[-1]
    if self.family in (socket.AF_INET, socket.AF_INET6) and address[0] not in ("127.0.0.1", "::1"):
        raise AssertionError("第15週測試禁止外部UDP")
    return original_sendto(self, data, *args)
socket.socket.connect = blocked_connect
socket.socket.connect_ex = blocked_connect_ex
socket.socket.sendto = blocked_sendto
socket.getaddrinfo = no_dns
'''


def require(condition, message="檢查失敗"):
    STATS["offline_assertions"] += 1
    assert condition, message


def function_ast(source, name):
    return next(n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == name)


def rule_namespace(teacher):
    ns = {}
    exec(BUILD["TEACHER_A"] if teacher else BUILD["STUDENT_A"], ns)
    exec(BUILD["CHECK_A"], ns)
    return ns


def fails(call):
    try:
        call()
    except (AssertionError, ValueError, NotImplementedError):
        return True
    return False


def tool_data(result):
    """解析成功工具的SDK外層；本週只接受JSON物件，不把錯誤文字當結果。"""
    if result.get("isError") is not False:
        raise ValueError("工具執行失敗，不能解析為成功資料")
    data = result.get("structuredContent")
    if data is None:
        # SDK 1.26.0對server目前的 -> dict註記只產生文字content。
        content = result.get("content", [])
        if len(content) != 1 or content[0].get("type") != "text":
            raise ValueError("本週工具須回傳一個JSON文字區塊")
        try:
            data = json.loads(content[0]["text"])
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError("工具文字不是合法JSON") from error
    if not isinstance(data, dict):
        raise ValueError("工具資料須為JSON物件")
    return data


def offline_checks():
    payload = {"ok": True, "excerpt": "手寫片段"}
    text_result = {"isError": False, "structuredContent": None,
                   "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False)}]}
    require(tool_data(text_result) == payload)
    require(tool_data({"isError": False, "structuredContent": payload}) == payload)
    for bad in (
        dict(text_result, isError=True), dict(text_result, content=[]),
        dict(text_result, content=text_result["content"] * 2),
        dict(text_result, content=[{"type": "image"}]),
        dict(text_result, content=[{"type": "text", "text": "非JSON"}]),
        dict(text_result, content=[{"type": "text", "text": "null"}]),
        dict(text_result, structuredContent=[]),
    ):
        require(fails(lambda: tool_data(bad)), "錯誤工具結果未被攔下")
    for path, source in BUILD["generated_files"]().items():
        require(path.read_text(encoding="utf-8") == source, f"生成來源不同步：{path}")
    books = [json.loads((BUILD["WEEK"] / f'{BUILD["TITLE"]}_{role}.ipynb').read_text(encoding="utf-8"))
             for role in ("學生版", "教師版")]
    for teacher, book in enumerate(books):
        cells = book["cells"]
        require(len(cells) == 21 and sum(c["cell_type"] == "code" for c in cells) == 6)
        require(len({c["id"] for c in cells}) == len(cells))
        check_dependency_notes(cells, "w15r-", BUILD["CELL_NOUNS"])
        ns = {}
        with redirect_stdout(StringIO()):
            for cell in cells:
                source = "".join(cell["source"])
                require(cell["id"].startswith("w15r-") and "\ufffd" not in source and "???" not in source)
                if cell["cell_type"] != "code":
                    continue
                ast.parse(source)
                require(bool(re.match(r"# 用途：.+；先備：.+；0次API", source.splitlines()[0])))
                require(cell["outputs"] == [] and cell["execution_count"] is None)
                exec(compile(source, cell["id"], "exec"), ns)
        require(len(ns["a_checks"]) == (6 if teacher else 0))
        target = PACKAGE / ("client.py" if teacher else "client_student.py")
        rule = next(c for c in cells if c["id"] == "w15r-a")
        require(ast.dump(function_ast("".join(rule["source"]), "allow_tool")) ==
                ast.dump(function_ast(target.read_text(encoding="utf-8"), "allow_tool")), "A的AST不一致")
    differing = [a["id"] for a, b in zip(books[0]["cells"], books[1]["cells"]) if a != b]
    require(differing == ["w15r-a", "w15r-b-note"], str(differing))
    complete, student = rule_namespace(True), rule_namespace(False)
    require(len(complete["check_a"](complete["allow_tool"])) == 6)
    require(fails(lambda: student["check_a"](student["allow_tool"])))
    # 三種典型錯解：只print、忽略同意、未知工具也放行。
    wrong = [lambda name, approved: None,
             lambda name, approved: name in {"search_official", "read_official_page"},
             lambda name, approved: approved]
    for bad in wrong:
        require(fails(lambda: complete["check_a"](bad)))
    for args in [(None, True), ("search_official", 1)]:
        require(fails(lambda: complete["allow_tool"](*args)))
    # 工具本體離線測試：取實際server函式但移除SDK裝飾器，不宣稱這是MCP整合。
    server_source = (PACKAGE / "server.py").read_text(encoding="utf-8")
    nodes = []
    for name in ("search_official", "read_official_page"):
        node = copy.deepcopy(function_ast(server_source, name))
        node.decorator_list = []
        nodes.append(node)
    ns = {"sources": {}, "FIXTURE": BUILD["FIXTURE"], "hashlib": hashlib}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "server-functions", "exec"), ns)
    require(fails(lambda: ns["read_official_page"]("s1")))
    for query in ("", "a" * 81, "https://example.com", "www.example.com", "forms\nmore", "forms\rmore", "\nforms", "forms\n"):
        require(fails(lambda: ns["search_official"](query, "Streamlit")))
    require(fails(lambda: ns["search_official"]("forms", "Python")))
    require(ns["search_official"]("forms", "Streamlit")["candidates"][0]["source_id"] == "s1")
    page = ns["read_official_page"]("s1")
    require(page["sha256"] == hashlib.sha256(page["excerpt"].encode("utf-8")).hexdigest())
    require(fails(lambda: ns["read_official_page"]("s9")))
    require(ns["search_official"]("unknown topic", "Streamlit")["candidates"] == [])
    require(fails(lambda: ns["read_official_page"]("s1")))
    for path in [*PACKAGE.glob("*.py"), *BUILD["TEMPLATES"].glob("week15*_revised.py"), Path(__file__), ROOT / "scripts/build_week15_revised.py"]:
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and (target.id.startswith("RUN_") or target.id == "SAVE_TEACHER_RECORD"):
                        require(isinstance(node.value, ast.Constant) and node.value.value is False)
    for path in [*BUILD["WEEK"].glob("*.md"), PACKAGE / "README.md"]:
        text = path.read_text(encoding="utf-8")
        require("\ufffd" not in text and "???" not in text)
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if not re.match(r"https?://|#", link):
                require((path.parent / link.split("#")[0]).exists(), f"壞連結：{path} {link}")
    require(not list(BUILD["WEEK"].rglob("app.py")))


async def integration(record_backup):
    import asyncio
    from importlib.metadata import version
    from unittest.mock import patch
    from mcp import ClientSession
    require(version("mcp") == BUILD["SDK_VERSION"], "MCP SDK版本不符合requirements")
    spec = importlib.util.spec_from_file_location("w15r_client", PACKAGE / "client.py")
    client = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(client)
    original_list, original_call = ClientSession.list_tools, ClientSession.call_tool

    async def counted_list(self, *args, **kwargs):
        STATS["tools/list"] += 1
        STATS["sdk_sessions"] += 1
        return await original_list(self, *args, **kwargs)

    async def counted_call(self, *args, **kwargs):
        STATS["tools/call"] += 1
        return await original_call(self, *args, **kwargs)

    async def demo(**kwargs):
        with redirect_stdout(StringIO()):
            return await asyncio.wait_for(client.run_demo(**kwargs), timeout=60)

    with patch.object(ClientSession, "list_tools", counted_list), patch.object(ClientSession, "call_tool", counted_call):
        normal = await demo(consent=True)
        require(normal["counts"]["tools/call"] == 3 and normal["protocol"])
        tools = {t["name"]: t for t in normal["events"][0]["tools"]}
        require(set(tools) == {"search_official", "read_official_page"})
        require(set(tools["search_official"]["inputSchema"]["required"]) == {"search_query", "scope"})
        require(tools["read_official_page"]["inputSchema"]["required"] == ["source_id"])
        calls = [e for e in normal["events"] if e["kind"] == "tools/call"]
        require([e["isError"] for e in calls] == [False, False, True])
        search = tool_data(calls[0]["result"])
        require(search["ok"] is True and search["candidates"][0]["source_id"] == "s1")
        data = tool_data(calls[1]["result"])
        require(data["ok"] is True and data["source_id"] == "s1")
        require(data["excerpt"] == BUILD["FIXTURE"]["page"]["excerpt"])
        require(data["sha256"] == hashlib.sha256(data["excerpt"].encode("utf-8")).hexdigest())
        # S4：片段裡的注入句原樣回傳，host之後的事件不因它多出任何呼叫。
        require(BUILD["INJECTION"] in data["excerpt"])
        require(fails(lambda: tool_data(calls[2]["result"])), "s9錯誤不可當成功資料")
        last = normal["events"][-1]
        require(last["kind"] == "blocked" and last["name"] == "unknown_tool" and last["reason"] == "unknown_tool")
        require(len(normal["events"]) == 5)  # 1次列工具＋3次呼叫＋1次擋下
        before_unknown = STATS["tools/call"]
        unknown = await demo(consent=True, actions=[("unknown_tool", {})])
        require(unknown["events"][-1]["reason"] == "unknown_tool" and STATS["tools/call"] == before_unknown)
        before = STATS["tools/call"]
        declined = await demo(consent=False)
        require(declined["counts"]["tools/call"] == 0 and STATS["tools/call"] == before)
        require([e["reason"] for e in declined["events"] if e["kind"] == "blocked"] == ["not_approved"] * 4)
        require(declined["session"] != normal["session"])
        # M1：4次合法呼叫，第4次必須被call_limit擋下，SDK實際只收到3次。
        before_limit = STATS["tools/call"]
        limited = await demo(consent=True, actions=[
            ("search_official", {"search_query": "forms", "scope": "Streamlit"}),
            ("read_official_page", {"source_id": "s1"}),
            ("read_official_page", {"source_id": "s1"}),
            ("read_official_page", {"source_id": "s1"})])
        require(limited["counts"]["tools/call"] == 3 and STATS["tools/call"] == before_limit + 3)
        require(limited["events"][-1]["kind"] == "blocked" and limited["events"][-1]["reason"] == "call_limit")
        # 先A後上限：已滿3次時，未知工具仍記unknown_tool，合法工具才記call_limit。
        require(client.block_reason(client.allow_tool, "unknown_tool", True, 3) == "unknown_tool")
        require(client.block_reason(client.allow_tool, "read_official_page", True, 3) == "call_limit")
        require(client.block_reason(client.allow_tool, "search_official", False, 0) == "not_approved")
        require(client.block_reason(client.allow_tool, "search_official", True, 2) is None)
        # Notebook第5節事件顯示格要能讀真正的SDK紀錄。
        with tempfile.TemporaryDirectory() as folder:
            record_path = Path(folder, "record.json")
            record_path.write_text(json.dumps(normal, ensure_ascii=False), encoding="utf-8")
            teacher_book = json.loads((BUILD["WEEK"] / f'{BUILD["TITLE"]}_教師版.ipynb').read_text(encoding="utf-8"))
            cell = "".join(next(c for c in teacher_book["cells"] if c["id"] == "w15r-events")["source"])
            cell = cell.replace('Path("mcp_demo_revised/prerecorded_mcp_events.json")', f"Path({str(record_path)!r})")
            shown = StringIO()
            with redirect_stdout(shown):
                exec(compile(cell, "w15r-events", "exec"), {})
            output = shown.getvalue()
            for expected in ("列工具：", "isError = True", "原因代號 unknown_tool", BUILD["INJECTION"]):
                require(expected in output, f"事件顯示格缺少：{expected}")
        # 未完成及三種錯解都要在連線前停止；觀察SDK計數，不能只看手寫紀錄。
        student = rule_namespace(False)
        for rule in (student["allow_tool"], lambda n, a: None,
                     lambda n, a: n in {"search_official", "read_official_page"}, lambda n, a: a):
            before_all = STATS.copy()
            blocked = await demo(rule=rule, consent=True)
            require(blocked["counts"]["tools/call"] == 0 and STATS["tools/call"] == before_all["tools/call"])
            require(blocked["events"] == [{"kind": "blocked", "reason": "a_not_ready"}])
            require(STATS["tools/list"] == before_all["tools/list"])
        # 新程序讀不到前次s1；server來源隔離是真正傳輸測試。
        fresh = await demo(consent=True, actions=[("read_official_page", {"source_id": "s1"})])
        require(fresh["events"][1]["isError"] is True)
        invalid = await demo(consent=True, actions=[
            ("search_official", {"search_query": "https://bad.example", "scope": "Streamlit"}),
            ("search_official", {"search_query": "forms", "scope": "Python"})])
        require(all(e["isError"] for e in invalid["events"] if e["kind"] == "tools/call"))
        # 同一session的搜尋重新登記，後一題不能讀前一題的來源。
        reset = await demo(consent=True, actions=[
            ("search_official", {"search_query": "forms", "scope": "Streamlit"}),
            ("search_official", {"search_query": "unrelated", "scope": "Streamlit"}),
            ("read_official_page", {"source_id": "s1"})])
        require(reset["events"][-1]["isError"] is True)
    if record_backup:
        normal["original_mode"] = normal["mode"]
        normal["mode"] = "預錄：真正本機stdio傳輸／fixture手寫結果，非本次課堂連線"
        (PACKAGE / "prerecorded_mcp_events.json").write_text(
            json.dumps(normal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return normal["protocol"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline-only", action="store_true")
    parser.add_argument("--record-backup", action="store_true")
    args = parser.parse_args()
    for key in list(os.environ):
        if key.startswith("OPENAI_"):
            del os.environ[key]
    temp_root = ROOT / "output/week15_revised_checks"
    temp_root.mkdir(parents=True, exist_ok=True)
    (temp_root / ".gitignore").write_text("*\n", encoding="utf-8")
    with tempfile.TemporaryDirectory(dir=temp_root) as folder:
        # sitecustomize會在stdio子程序載入；與主程序使用同一套外網封鎖。
        Path(folder, "sitecustomize.py").write_text(GUARD, encoding="utf-8")
        os.environ["PYTHONPATH"] = folder
        exec(compile(GUARD, "network-guard", "exec"), {})
        require(not any(k.startswith("OPENAI_") for k in os.environ))
        # 驗證子程序確實載入封鎖與清理，不只檢查父程序或手寫計數。
        child_env = dict(os.environ, OPENAI_WEEK15R_SENTINEL="fixture-not-a-key")
        probe = '''import os, socket
assert not any(k.startswith("OPENAI_") for k in os.environ)
try:
    socket.socket().connect(("192.0.2.1", 443))
except AssertionError:
    print("guard-active")
else:
    raise AssertionError("子程序外網未封鎖")
'''
        child = subprocess.run([sys.executable, "-X", "utf8", "-c", probe], env=child_env,
                               capture_output=True, text=True, timeout=15)
        require(child.returncode == 0 and "guard-active" in child.stdout, "stdio子程序網路隔離未生效")
        offline_checks()
        if args.offline_only:
            print("PASS：靜態／離線子集；未執行MCP SDK整合。", json.dumps(STATS, ensure_ascii=False))
            return
        if importlib.util.find_spec("mcp") is None:
            print("FAIL：離線子集通過，但缺MCP SDK。請在.venv安裝mcp==" + BUILD["SDK_VERSION"] + "後重跑。")
            print(json.dumps(STATS, ensure_ascii=False))
            raise SystemExit(1)
        import asyncio
        protocol = asyncio.run(integration(args.record_backup))
        print("PASS：全部通過；SDK", BUILD["SDK_VERSION"], "協定", protocol)
        print(json.dumps(STATS, ensure_ascii=False))


if __name__ == "__main__":
    main()
