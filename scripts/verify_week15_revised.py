"""第15週修訂版驗證（完整MCP教材）；0次付費API、不連外網。

要用裝了mcp==2.4.1的獨立環境執行（專案.venv是1.26.0，留給Codex首版）：
    <環境>/Scripts/python.exe -X utf8 scripts/verify_week15_revised.py
五部分互相獨立，預設同時執行；--part 名稱可以只跑一部分。
"""
import argparse
import ast
import asyncio
from importlib.metadata import version
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
PARTS = ("static", "sdk", "model", "notebook", "app")
# 只允許本機連線（Notebook核心與asyncio需要），其他連線與DNS一律報錯。
GUARD = '''
import os, socket
for _key in [k for k in os.environ if k.startswith("OPENAI_")]:
    del os.environ[_key]
def _guard(original):
    def connect(self, address):
        if self.family in (socket.AF_INET, socket.AF_INET6) and address[0] not in ("127.0.0.1", "::1"):
            raise AssertionError("測試禁止對外連線")
        return original(self, address)
    return connect
socket.socket.connect = _guard(socket.socket.connect)
socket.socket.connect_ex = _guard(socket.socket.connect_ex)
_resolve = socket.getaddrinfo
def _local_only(host, *args, **kwargs):
    if host not in ("127.0.0.1", "::1", "localhost", None):
        raise AssertionError("測試禁止DNS")
    return _resolve(host, *args, **kwargs)
socket.getaddrinfo = _local_only
'''
# 假的Responses服務：依plan逐次回覆，並記下每次請求。真的OpenAI SDK＋httpx.MockTransport。
MOCK = '''
import json as _json
import httpx as _httpx
import openai as _openai
_RealOpenAI = _openai.OpenAI
sent = []
def tool_call(name, arguments):
    return {"type": "function_call", "id": "fc_1", "call_id": f"call_{len(sent)}", "name": name,
            "arguments": arguments if isinstance(arguments, str) else _json.dumps(arguments), "status": "completed"}
def message(text):
    return {"type": "message", "id": "msg_1", "role": "assistant", "status": "completed",
            "content": [{"type": "output_text", "text": text, "annotations": []}]}
def mock_openai(plan):
    plan = list(plan)
    def handler(request):
        sent.append(_json.loads(request.content))
        item = plan.pop(0)
        if isinstance(item, int):
            return _httpx.Response(item, json={"error": {"message": "mock", "type": "mock"}})
        if item == "timeout":
            raise _httpx.ReadTimeout("mock", request=request)
        status = "incomplete" if item == "incomplete" else "completed"
        output = [] if item == "incomplete" else [item]
        return _httpx.Response(200, json={"id": "resp_1", "object": "response", "created_at": 0, "model": "mock",
            "status": status, "output": output, "parallel_tool_calls": False, "tool_choice": "auto", "tools": []})
    def factory(**kwargs):
        assert kwargs.get("max_retries") == 0 and kwargs.get("timeout") == 60
        kwargs["http_client"] = _httpx.Client(transport=_httpx.MockTransport(handler))
        return _RealOpenAI(**kwargs)
    return factory
'''


def build():
    return SimpleNamespace(**runpy.run_path(str(ROOT / "scripts/build_week15_revised.py")))


def books(b):
    return {role: json.loads((b.WEEK / f"{b.TITLE}_{role}.ipynb").read_text(encoding="utf-8"))["cells"]
            for role in ("學生版", "教師版")}


def source(cell):
    return "".join(cell["source"])


def function_dump(text, name, drop_decorators=True):
    node = next(n for n in ast.walk(ast.parse(text)) if getattr(n, "name", None) == name)
    if drop_decorators:
        node.decorator_list = []
    return ast.dump(node)


def part_static():
    from notebook_cell_notes import check_dependency_notes
    b = build()
    for path, content in b.generated_files().items():
        assert path.read_text(encoding="utf-8") == content, f"產物和build不同步：{path}"
    both = books(b)
    assert [c["id"] for c in both["學生版"]] == [c["id"] for c in both["教師版"]]
    differ = [s["id"].removeprefix(b.PREFIX) for s, t in zip(both["學生版"], both["教師版"]) if s != t]
    assert differ == ["cover", "a", "b", "review"], differ
    for role, cells in both.items():
        assert len({c["id"] for c in cells}) == len(cells)
        check_dependency_notes(cells, b.PREFIX, b.CELL_NOUNS, direct_prereq=True)
        for cell in cells:
            text = source(cell)
            assert "\ufffd" not in text and "???" not in text and "sk-" not in text and "mermaid" not in text
            if cell["cell_type"] == "code":
                compile(text, cell["id"], "exec", ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                assert re.match(r"# 用途：.+；先備：.+；(0|最多3)次API", text), cell["id"]
                assert cell["outputs"] == [] and cell["execution_count"] is None
                for flag in re.findall(r"^(?:INSTALL|LOAD|RUN)_\w+ = (\w+)", text, re.M):
                    assert flag == "False", cell["id"]
            else:
                assert len(re.findall(r"^#{1,3} ", text, re.M)) <= 1, ("一格一個標題", cell["id"])
    joined = {role: "\n".join(source(c) for c in cells if c["cell_type"] == "code") for role, cells in both.items()}
    for role, folder in (("學生版", "student"), ("教師版", "teacher")):
        server = (b.PACKAGE / folder / "server.py").read_text(encoding="utf-8")
        app = (b.PACKAGE / folder / "app.py").read_text(encoding="utf-8")
        for name in ("search_rules", "get_contact", "catalog", "rule_text", "explain_rule"):
            assert function_dump(joined[role], name) == function_dump(server, name), name
        for name in ("allow_tool", "check_b", "run_tool", "to_openai_tool", "ask_model"):
            assert function_dump(joined[role], name) == function_dump(app, name), name
        assert (folder == "student") == ("NotImplementedError(\"請完成A" in server) == ("NotImplementedError(\"請完成B" in app)
        assert "print(" not in server, "stdio server不能print"
    assert "教師" not in joined["學生版"] and "教師參考答案" not in "".join(map(source, both["學生版"]))
    ignored = (b.PACKAGE / ".gitignore").read_text(encoding="utf-8")
    assert ".env\n" in ignored and "secrets.toml" in ignored
    documents = [*b.WEEK.glob("*修訂版*.md"), b.PACKAGE / "README.md"]
    links = 0
    for document in documents:
        for target in re.findall(r"\]\((?!https?:|#)([^)#]+)", document.read_text(encoding="utf-8")):
            assert (document.parent / target).exists(), f"{document.name}的連結不存在：{target}"
            links += 1
    return f"雙版各{len(both['教師版'])}格、共用函式AST相同、{links}個連結有效"


def notebook_namespace(b, role):
    """依序執行定義格，取得Notebook裡的函式（不跑連線格）。"""
    ns = {"json": json}
    for cell in books(b)[role]:
        if cell["id"].removeprefix(b.PREFIX) in ("data", "server", "a", "b", "run-tool", "ask"):
            exec(source(cell), ns)
        elif cell["id"].removeprefix(b.PREFIX) == "b-check":
            exec(source(cell), ns)
    return ns


async def check_server(target, teacher):
    from mcp import Client
    async with Client(target) as client:
        assert client.server_info.name == "青嵐宿舍規定" and client.protocol_version == "2026-07-28"
        tools = (await client.list_tools()).tools
        assert [t.name for t in tools] == ["search_rules", "get_contact"]
        assert tools[0].input_schema["required"] == ["keyword"]
        good = await client.call_tool("search_rules", {"keyword": "訪客 漏水"})
        assert not good.is_error and len(json.loads(good.content[0].text)["matches"]) == 2
        empty = await client.call_tool("search_rules", {"keyword": "游泳池"})
        assert not empty.is_error and json.loads(empty.content[0].text) == {"matches": []}
        for name, arguments in (("search_rules", {"keyword": " "}), ("search_rules", {}), ("delete_rules", {})):
            assert (await client.call_tool(name, arguments)).is_error
        contact = await client.call_tool("get_contact", {"topic": "緊急報修"})
        assert contact.is_error is not teacher
        if teacher:
            assert "分機100" in contact.content[0].text
            assert "沒有這個主題" in (await client.call_tool("get_contact", {"topic": "停車"})).content[0].text
        catalog = (await client.read_resource("rules://catalog")).contents[0].text
        assert catalog.count("、") == 4
        assert "凌晨0點30分" in (await client.read_resource("rules://門禁時間")).contents[0].text
        prompt = await client.get_prompt("explain_rule", {"title": "訪客規定"})
        assert "交誼廳" in prompt.messages[0].content.text


def part_sdk():
    from mcp import StdioServerParameters
    b = build()

    async def run_all():
        for folder in ("teacher", "student"):
            path = b.PACKAGE / folder / "server.py"
            memory = runpy.run_path(str(path))["server"]
            stdio = StdioServerParameters(command=sys.executable, args=[str(path)])
            await asyncio.gather(check_server(memory, folder == "teacher"), check_server(stdio, folder == "teacher"))
    asyncio.run(run_all())
    return "雙版server在記憶體與stdio都通過（4個連線）"


def part_model():
    from mcp import Client
    b = build()
    ns = notebook_namespace(b, "教師版")
    # B：完整答案通過，三種常見錯解都要被抓到。
    assert ns["check_b"](ns["allow_tool"]) == 6
    for wrong in (lambda n, a: None, lambda n, a: n in ns["ALLOWED_TOOLS"], lambda n, a: a):
        try:
            ns["check_b"](wrong)
        except AssertionError:
            continue
        raise AssertionError("B的錯解沒有被抓到")
    mock = {}
    exec(MOCK, mock)
    server = runpy.run_path(str(b.PACKAGE / "teacher/server.py"))["server"]
    call, say, sent = mock["tool_call"], mock["message"], mock["sent"]
    search, contact = call("search_rules", {"keyword": "漏水"}), call("get_contact", {"topic": "緊急報修"})
    both = {"search_rules", "get_contact"}
    cases = [  # 名稱、排定的回覆、同意的工具、結束原因、請求數、每步status
        ("兩個工具", [search, contact, say("請打分機100")], both, "answered", 3, ["ok", "ok"]),
        ("直接回答", [say("資料不足")], both, "answered", 1, []),
        ("沒同意", [contact, say("無法查詢")], {"search_rules"}, "answered", 2, ["blocked"]),
        ("不在白名單", [call("daily_notice", {}), say("無法查詢")], both | {"daily_notice"}, "answered", 2, ["blocked"]),
        ("server回錯誤", [call("get_contact", {"topic": "停車"}), say("沒有")], both, "answered", 2, ["error"]),
        ("最後一次還要工具", [search, contact, search], both, "invalid", 3, ["ok", "ok"]),
        ("參數不是JSON", [call("search_rules", "{壞")], both, "invalid", 1, []),
        ("空白回答", [say(" ")], both, "invalid", 1, []),
        ("未完成", ["incomplete"], both, "invalid", 1, []),
        ("429", [429], both, "api_error", 1, []),
        ("第二次逾時", [search, "timeout"], both, "api_error", 2, ["ok"]),
    ]

    async def run_case(plan, approved):
        with mock["mock_openai"](plan)(api_key="test", max_retries=0, timeout=60) as openai_client:
            async with Client(server) as client:
                return await ns["ask_model"](openai_client, client, "漏水怎麼辦", "mock", approved)
    total = 0
    for name, plan, approved, stop, count, statuses in cases:
        sent.clear()
        record = asyncio.run(run_case(plan, approved))
        total += len(sent)
        assert (record["stop"], record["api_calls"], len(sent)) == (stop, count, count), (name, record)
        assert [s["status"] for s in record["steps"]] == statuses, (name, record)
        assert (record["answer"] is not None) == (stop == "answered"), name
        assert all(body["store"] is False and body["parallel_tool_calls"] is False for body in sent)
        assert [t["name"] for t in sent[0]["tools"]] == ["search_rules", "get_contact"]
        if count == 3:
            assert sent[2]["tools"] == [] and sent[2]["tool_choice"] == "none"
        if statuses and count > 1:   # 工具結果要接在同一個call_id後面交回
            proposal, output = sent[1]["input"][1:3]
            assert proposal["call_id"] == output["call_id"] and output["output"] == record["steps"][0]["text"], name
    return f"{len(cases)}種模型情境通過，模擬Responses {total}次"


def run_kernel(cells, folder):
    """在真的Jupyter核心依序執行，回傳每格的(輸出文字, 錯誤)。"""
    from jupyter_client.manager import start_new_kernel
    manager, client = start_new_kernel(kernel_name="python3", cwd=str(folder))
    results = []
    try:
        for text in cells:
            outputs, errors = [], []

            def collect(message):
                content = message["content"]
                if message["msg_type"] == "stream" and content["name"] == "stdout":
                    outputs.append(content["text"])
                if message["msg_type"] == "error":
                    errors.append(f"{content['ename']}: {content['evalue']}")
            client.execute_interactive(text, timeout=60, output_hook=collect)
            results.append(("".join(outputs), errors))
    finally:
        client.stop_channels()
        manager.shutdown_kernel(now=True)
    return results


def part_notebook():
    from concurrent.futures import ThreadPoolExecutor
    b = build()

    def run_role(role):
        cells = [c for c in books(b)[role] if c["cell_type"] == "code"]
        tags = [c["id"].removeprefix(b.PREFIX) for c in cells]
        real = source(cells[tags.index("real")]).replace("RUN_MODEL = False", "RUN_MODEL = True")
        plan = '[tool_call("search_rules", {"keyword": "漏水"}), tool_call("get_contact", {"topic": "緊急報修"}), message("請打分機100")]'
        extra = [MOCK + f'\n_openai.OpenAI = mock_openai({plan})\nimport os\nos.environ["OPENAI_API_KEY"] = "test"', real,
                 'print(len(sent))\nif "record" in globals():\n    Path("mcp_record.json").write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")',
                 source(cells[tags.index("readback")]),
                 'if "record" in globals():\n    Path("mcp_record.json").write_text(json.dumps({**record, "approved": []}), encoding="utf-8")',
                 source(cells[tags.index("readback")])]
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            results = run_kernel([GUARD, *map(source, cells), *extra], folder)[1:]
        out = dict(zip(tags, results))
        assert not [(t, e) for t, (_, e) in out.items() if e], (role, out)
        for tag, expected in {"connect": "2026-07-28", "list": "search_rules", "call": "緊急報修 →", "error": "is_error = True",
                              "resource": "門禁時間、訪客規定", "prompt": "三句話", "message": '"isError": false',
                              "outside": ".env", "real": "RUN_MODEL=False", "readback": "還沒有mcp_record.json"}.items():
            assert expected in out[tag][0], (role, tag, out[tag])
        after = results[len(cells):]
        if role == "教師版":
            assert "A通過" in out["a-check"][0] and "'get_contact']" in out["a-check"][0]
            assert "B通過： 6" in out["b-check"][0] and "③ 執行結果： ok" in out["offline"][0]
            assert "結束原因： answered ；Responses共 3 次" in after[1][0], after[1]
            assert after[2][0].strip() == "3" and "紀錄檢查通過" in after[3][0], after
            assert after[5][1] and "沒同意" in after[5][1][0], "讀回沒有抓到竄改"
        else:   # 學生版沒完成TODO時，只提示、不連鎖出錯，也不送請求
            assert "A還沒完成" in out["a-check"][0] and "B還沒完成" in out["b-check"][0]
            assert "③ 停止" in out["offline"][0]
            assert "尚未送出請求" in after[1][0] and after[2][0].strip() == "0", after
        return len(cells)
    with ThreadPoolExecutor(2) as pool:
        counts = list(pool.map(run_role, ("教師版", "學生版")))
    return f"雙版各{counts[0]}格在Jupyter核心依序執行通過"


def part_app():
    import openai
    from streamlit.testing.v1 import AppTest
    os.environ["OPENAI_API_KEY"] = ""     # 先設成空字串，load_dotenv就不會讀進本機.env的真金鑰
    b = build()
    mock = {}
    exec(MOCK, mock)
    sent = mock["sent"]

    def start(folder):
        app = AppTest.from_file(str(b.PACKAGE / folder / "app.py"), default_timeout=40).run()
        assert not app.exception, app.exception
        return app

    def click(app, label):
        next(button for button in app.button if button.label == label).click()
        app.run()
        assert not app.exception, app.exception

    def button(app, label):
        return next(item for item in app.button if item.label == label)
    openai.OpenAI = mock["mock_openai"]([])
    app = start("teacher")
    assert list(app.dataframe[0].value["名稱"]) == ["search_rules", "get_contact"]
    assert button(app, "送出問題").disabled and not button(app, "執行工具").disabled
    app.text_input(key="tool_value").input("漏水")
    click(app, "執行工具")
    assert "已擋下" in app.code[0].value                      # 沒勾同意
    app.checkbox(key="manual_ok").check()
    click(app, "執行工具")
    assert "緊急報修" in app.code[0].value
    app.selectbox(key="tool_name").select("get_contact").run()
    app.text_input(key="tool_value").input("停車")
    click(app, "執行工具")
    assert "沒有這個主題" in app.code[0].value and not sent
    app.checkbox(key="api_on").check().run()
    click(app, "送出問題")
    assert "缺少OPENAI_API_KEY" in app.error[0].value and not sent
    os.environ["OPENAI_API_KEY"] = "test-secret"
    openai.OpenAI = mock["mock_openai"]([mock["tool_call"]("search_rules", {"keyword": "漏水"}), mock["message"]("請聯絡櫃台")])
    click(app, "送出問題")
    assert app.success[0].value == "請聯絡櫃台" and len(sent) == 2
    app.run()
    assert len(sent) == 2, "rerun不能重送"
    assert "test-secret" not in json.dumps(app.session_state.record)
    openai.OpenAI = mock["mock_openai"]([429])
    click(app, "送出問題")
    assert not app.success and app.session_state.record["stop"] == "api_error"
    app.text_area(key="question").input("  ")
    click(app, "送出問題")
    assert "不能空白" in app.error[0].value and len(sent) == 3
    student = start("student")
    assert student.warning and button(student, "執行工具").disabled and button(student, "送出問題").disabled
    return "教師版與學生版App操作通過（真的啟動stdio server）"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=PARTS)
    part = parser.parse_args().part
    if version("mcp") != "2.4.1":
        sys.exit(f"需要mcp==2.4.1的獨立環境，目前是{version('mcp')}；建立方式見week15/week15_mcp_revised/README.md")
    if part:
        exec(GUARD, {})
        print(f"{part}：{globals()['part_' + part]()}")
        return
    env = {k: v for k, v in os.environ.items() if not k.startswith("OPENAI_")} | {"PYTHONDONTWRITEBYTECODE": "1"}
    jobs = {name: subprocess.Popen([sys.executable, "-X", "utf8", __file__, "--part", name], env=env, cwd=ROOT,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace") for name in PARTS}
    failed = []
    for name, job in jobs.items():
        out, err = job.communicate(timeout=240)
        if job.returncode:
            failed.append(name)
            print(f"[失敗] {name}\n{err[-3500:]}")
        else:
            print("[通過]", out.strip().splitlines()[-1])
    if failed:
        sys.exit("未通過：" + "、".join(failed))
    print("第15週修訂版全部通過；付費API 0次、外網0次。")


if __name__ == "__main__":
    main()
