"""期末專題範例（宿舍規定助理，Agent＋RAG）離線驗證；真實SDK＋MockTransport，不送出網路請求。

在Repo根目錄執行：
    .\\.venv\\Scripts\\python.exe -X utf8 scripts/verify_final_project_example.py
"""
import ast
import copy
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from unittest.mock import patch

import httpx
import openai
import streamlit as st
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
FINAL = ROOT / "final_project"
AGENT = FINAL / "example_dorm"
WEEK11 = ROOT / "week11/week11_rag_revised"
TEMP = ROOT / "output/final_project_checks"
TEMP.mkdir(parents=True, exist_ok=True)
(TEMP / ".gitignore").write_text("*\n", encoding="utf-8")
REAL_OPENAI = openai.OpenAI
REAL_HTTP_CLIENT = httpx.Client
PLACEHOLDER_KEY = "offline-test-placeholder"
STATS = {"responses": 0, "embeddings": 0, "cases": 0}
for name in [k for k in os.environ if k.startswith("OPENAI_")]:
    del os.environ[name]

SHARED_WITH_WEEK11 = ["read_setting", "split_chunks", "cosine_similarity", "rank_chunks", "embed_texts"]


def top_nodes(path):
    found = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef):
            found[node.name] = ast.dump(node)
    return found


def functions():
    """只取app.py的匯入、函式與大寫常數，不執行畫面。"""
    path = AGENT / "app.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    nodes = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
             or (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id.isupper())]
    namespace = {"__file__": str(path)}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), "exec"), namespace)
    return namespace


def check_shared_code():
    mine, week11 = top_nodes(AGENT / "app.py"), top_nodes(WEEK11 / "teacher/app.py")
    for name in SHARED_WITH_WEEK11:
        assert mine[name] == week11[name], f"{name}和第11週教師版不同"
    source = (AGENT / "app.py").read_text(encoding="utf-8")
    assert "max_retries=0" in source and "timeout=60.0" in source and "store=False" in source
    assert sorted(p.name for p in (AGENT / "data").glob("*.txt")) == ["生活公約.txt", "設備報修.txt", "門禁與訪客.txt"]
    print(f"共用程式：{len(SHARED_WITH_WEEK11)}個RAG函式和第11週教師版AST相同；3份資料齊全；"
          "max_retries=0、timeout=60、store=False")


# ---------- 測試用HTTP後端 ----------
GROUPS = [
    ["門禁", "大門", "幾點關", "晚歸", "刷卡", "外宿"],
    ["訪客", "朋友", "交誼廳"],
    ["垃圾", "回收", "分類"],
    ["報修", "壞", "故障", "維修", "冷氣", "漏水"],
    ["安靜", "噪音", "音樂"],
    ["寵物", "電器", "記點", "違規", "電磁爐"],
    ["洗衣", "烘衣", "投幣"],
]


def fake_vector(text):
    return [float(sum(text.count(word) for word in words)) for words in GROUPS] + [0.01]


def response(output, status="completed"):
    return {"id": "resp_mock", "object": "response", "created_at": 0, "status": status,
            "model": "offline-model", "output": output,
            "usage": {"input_tokens": 10, "output_tokens": 5, "total_tokens": 15,
                      "input_tokens_details": {"cached_tokens": 0},
                      "output_tokens_details": {"reasoning_tokens": 0}}}


def call(name, args, call_id):
    return response([
        {"type": "reasoning", "id": "rs_mock", "summary": [], "encrypted_content": "offline-encrypted-placeholder"},
        {"type": "function_call", "id": "fc_mock", "status": "completed", "name": name,
         "call_id": call_id, "arguments": args if isinstance(args, str) else json.dumps(args, ensure_ascii=False)}])


def search(query, call_id="call_s"):
    return call("search_rules", {"query": query}, call_id)


def form(urgent=False, call_id="call_f"):
    return call("draft_repair_form", {"location": "寢室冷氣", "problem": "冷氣滴水", "urgent": urgent}, call_id)


def final(status="answered", ids="auto", text=None):
    """最後答案。ids="auto"：引用前面每次查詢結果的第一個代號（從請求的input裡找）。"""
    def build(body):
        cited = ids
        if ids == "auto":
            cited = []
            for item in body["input"]:
                if isinstance(item, dict) and item.get("type") == "function_call_output":
                    results = json.loads(item["output"]).get("results") or []
                    if results and results[0]["source_id"] not in cited:
                        cited.append(results[0]["source_id"])
        answer = {"status": status, "answer": text or ("依規定回答。" if status == "answered" else "根據目前文件，無法確認。"),
                  "source_ids": cited}
        return response([{"type": "message", "id": "msg_mock", "role": "assistant", "status": "completed",
                          "content": [{"type": "output_text", "text": json.dumps(answer, ensure_ascii=False),
                                       "annotations": []}]}])
    return build


class Harness:
    """依序回覆排定的Responses；Embedding用關鍵字假向量。仍經過真正的OpenAI SDK與httpx序列化。"""

    def __init__(self, queue):
        self.queue = list(queue)
        self.calls = []     # (path, body)

    def handle(self, request):
        path = request.url.path.removeprefix("/v1")
        body = json.loads(request.content)
        self.calls.append((path, body))
        if path == "/embeddings":
            STATS["embeddings"] += 1
            if self.queue and self.queue[0] == "embed429":
                self.queue.pop(0)
                return httpx.Response(429, json={"error": {"message": "offline", "type": "rate_limit_error"}})
            data = [{"object": "embedding", "index": i, "embedding": fake_vector(t)} for i, t in enumerate(body["input"])]
            return httpx.Response(200, json={"object": "list", "model": body["model"], "data": data,
                                             "usage": {"prompt_tokens": 1, "total_tokens": 1}})
        assert path == "/responses", path
        STATS["responses"] += 1
        assert self.queue, "出現未預期的Responses請求"
        item = self.queue.pop(0)
        if item == "429":
            return httpx.Response(429, json={"error": {"message": "offline", "type": "rate_limit_error"}})
        if item == "timeout":
            raise httpx.ReadTimeout("offline", request=request)
        return httpx.Response(200, json=item(body) if callable(item) else item)

    def factory(self, **kwargs):
        assert kwargs["max_retries"] == 0 and kwargs["timeout"] == 60
        return REAL_OPENAI(**kwargs, http_client=REAL_HTTP_CLIENT(transport=httpx.MockTransport(self.handle)))

    def paths(self):
        return [p for p, _ in self.calls]

    def responses(self):
        return [b for p, b in self.calls if p == "/responses"]


def new_library(ns):
    return {"chunks": ns["load_chunks"](AGENT / "data"), "vectors": None, "model": "offline-embedding"}


def run(queue, question="測試問題", library=None, ns=None):
    ns = ns or functions()
    library = library if library is not None else new_library(ns)
    harness = Harness(queue)
    client = harness.factory(api_key=PLACEHOLDER_KEY, max_retries=0, timeout=60)
    record = ns["run_agent"](client, question, "offline-model", library)
    assert not harness.queue, "有排定的回應沒有用到"
    assert record["requests"] == len(harness.calls), "requests和實際請求次數不同"
    for body in harness.responses():
        assert body["store"] is False and body["parallel_tool_calls"] is False
        assert body["text"]["format"]["name"] == "dorm_answer"
    if record["answer"] is not None:
        assert all(sid in record["sources"] for sid in record["answer"]["source_ids"])
    assert PLACEHOLDER_KEY not in json.dumps(record, ensure_ascii=False)
    json.dumps(record, ensure_ascii=False)   # 紀錄要能下載
    STATS["cases"] += 1
    return record, harness


def check_scenarios():
    """questions.json的6題：工具順序、請求次數、引用都正確。"""
    ns = functions()
    questions = json.loads((AGENT / "questions.json").read_text(encoding="utf-8"))
    assert [q["情境"] for q in questions] == ["一般", "多步驟", "工具選擇", "緊急", "資訊不足", "範圍外"]
    library = new_library(ns)
    chunk_count = len(library["chunks"])

    # 1 一般：查1次 → 回答；第一次查詢的Embedding含全部片段
    record, h = run([search("大門 門禁時間"), final()], questions[0]["question"], library, ns)
    assert h.paths() == ["/responses", "/embeddings", "/responses"] and record["stop"] == "answered"
    assert len(h.calls[1][1]["input"]) == chunk_count + 1
    assert record["sources"][record["answer"]["source_ids"][0]]["source"] == "門禁與訪客.txt"
    second = h.responses()[1]["input"]
    assert second[1]["type"] == "reasoning" and second[1]["encrypted_content"] == "offline-encrypted-placeholder"
    assert second[-1]["type"] == "function_call_output" and second[-1]["call_id"] == "call_s"
    assert library["vectors"] is not None

    # 2 多步驟：查訪客、再查記點 → 引用兩段；文件向量重用（之後的Embedding只有1筆）
    record, h = run([search("訪客 交誼廳 時間", "c1"), search("違規 記點", "c2"), final()],
                    questions[1]["question"], library, ns)
    assert h.paths() == ["/responses", "/embeddings", "/responses", "/embeddings", "/responses"]
    assert all(len(b["input"]) == 1 for p, b in h.calls if p == "/embeddings")
    cited = [record["sources"][sid]["source"] for sid in record["answer"]["source_ids"]]
    assert cited == ["門禁與訪客.txt", "生活公約.txt"], cited
    assert record["requests"] == 5

    # 3 工具選擇：查報修 → 報修單草稿 → 回答
    record, h = run([search("冷氣 報修"), form(), final()], questions[2]["question"], library, ns)
    assert [s["tool"] for s in record["steps"]] == ["search_rules", "draft_repair_form"]
    assert record["form"]["狀態"] == "草稿，尚未送出" and record["form"]["是否緊急"] == "一般"
    assert record["sources"][record["answer"]["source_ids"][0]]["source"] == "設備報修.txt"

    # 4 緊急：查漏水 → 回答
    record, h = run([search("漏水 緊急報修"), final()], questions[3]["question"], library, ns)
    assert record["stop"] == "answered" and "分機100" in record["sources"]["r1"]["text"] + "".join(
        s["text"] for s in record["sources"].values())

    # 5 資訊不足：查不到 → insufficient、不引用
    record, h = run([search("住宿費"), final("insufficient", [])], questions[4]["question"], library, ns)
    assert record["steps"][0]["result"] == {"results": []} and record["stop"] == "insufficient"

    # 6 範圍外：不用工具，直接insufficient；只有1次請求
    record, h = run([final("insufficient", [])], questions[5]["question"], library, ns)
    assert h.paths() == ["/responses"] and record["steps"] == [] and record["requests"] == 1
    print("6題情境：一般1次查詢、多步驟兩次查詢引用兩份檔案、工具選擇先查再填草稿、緊急查到分機100、"
          "資訊不足不引用、範圍外不用工具；第一次查詢含全部片段、之後只算查詢字句；reasoning與call_id原樣交回")


def check_blocks():
    """擋下與停止：上限、重複、不合規格、API失敗。"""
    ns = functions()

    # 查詢第4次被擋下 → 最後一輪不給工具
    record, h = run([search("一"), search("二"), search("三"), search("四"), final("insufficient", [])], ns=ns)
    assert record["steps"][3]["blocked"] == "tool_limit" and "result" not in record["steps"][3]
    assert h.paths().count("/embeddings") == 3
    last = h.responses()[-1]
    assert last["tools"] == [] and last["tool_choice"] == "none" and "tool_limit" in last["input"][-1]["output"]

    # 重複相同查詢 → 擋下，之後只能回答
    record, h = run([search("門禁"), search("門禁"), final()], ns=ns)
    assert record["steps"][1]["blocked"] == "repeated_action" and h.paths().count("/embeddings") == 1
    assert h.responses()[-1]["tools"] == []

    # 報修單第2次 → 擋下
    record, h = run([search("冷氣 報修"), form(), form(True, "call_f2"), final()], ns=ns)
    assert record["steps"][2]["blocked"] == "tool_limit" and record["form"]["是否緊急"] == "一般"

    # 不合規格：工具不存在、參數錯、引用沒查到的段落、answered沒有引用、未完成、最後一輪仍提工具
    bad_cases = [
        ([call("delete_rules", {"query": "x"}, "c")], "工具提案不合規格"),
        ([call("search_rules", {"query": ""}, "c")], "工具提案不合規格"),
        ([call("draft_repair_form", {"location": "冷氣", "problem": "壞了", "urgent": "yes"}, "c")], "工具提案不合規格"),
        ([call("search_rules", "not json", "c")], "JSONDecodeError"),
        ([search("門禁"), final(ids=["r9"])], "沒有查到的段落"),
        ([search("門禁"), final(ids=[])], "沒有引用"),
        ([response([], status="incomplete")], "回應未完成"),
        ([search("一"), search("二"), search("三"), form(), search("五", "c5")], "仍提出工具"),
    ]
    for queue, message in bad_cases:
        record, h = run(queue, ns=ns)
        assert record["stop"] == "invalid" and message in record["error"], (message, record["error"])
        assert record["answer"] is None
    # 工具提案不合規格時，工具沒有執行（沒有Embedding）
    record, h = run([call("search_rules", {"query": ""}, "c")], ns=ns)
    assert h.paths() == ["/responses"] and record["steps"] == []

    # API失敗：不重試，紀錄stop＝api_error；第一次查詢失敗時不保存文件向量
    record, h = run(["429"], ns=ns)
    assert record["stop"] == "api_error" and record["requests"] == 1
    record, h = run(["timeout"], ns=ns)
    assert record["stop"] == "api_error"
    library = new_library(ns)
    record, h = run([search("門禁"), "embed429"], library=library, ns=ns)
    assert record["stop"] == "api_error" and library["vectors"] is None and record["requests"] == 2

    # stop_reason規則
    stop = ns["stop_reason"]
    assert stop(0, "search_rules", False) is None and stop(2, "search_rules", False) is None
    assert stop(3, "search_rules", False) == "tool_limit" and stop(1, "draft_repair_form", False) == "tool_limit"
    assert stop(1, "search_rules", True) == "repeated_action" and stop(3, "search_rules", True) == "tool_limit"
    print("擋下與停止：查詢第4次與報修單第2次擋下、重複動作擋下、擋下後只能回答；"
          "不存在的工具／參數錯誤／非JSON／引用沒查到的段落／answered沒引用／未完成／最後一輪仍提工具都停止且不執行；"
          "429／逾時不重試、第一次查詢失敗不存文件向量")


def check_app():
    downloads = []
    queue_box = {"harness": None}

    def download(label, data, *args, **kwargs):
        downloads.append(json.loads(data))
        return False

    def factory(**kwargs):
        return queue_box["harness"].factory(**kwargs)

    def ask(at, text, queue):
        downloads.clear()
        queue_box["harness"] = Harness(queue)
        at.text_input[0].set_value(text)
        at.button[0].click().run()
        assert not at.exception, at.exception
        assert not queue_box["harness"].queue, "有排定的回應沒有用到"
        return queue_box["harness"]

    with tempfile.TemporaryDirectory(dir=TEMP) as folder:
        target = Path(folder)
        (target / "data").mkdir()
        (target / "app.py").write_bytes((AGENT / "app.py").read_bytes())
        for path in (AGENT / "data").glob("*.txt"):
            (target / "data" / path.name).write_bytes(path.read_bytes())
        with patch.object(openai, "OpenAI", factory), patch.object(st, "secrets", {}), \
                patch.object(st, "download_button", download), patch("dotenv.load_dotenv"):
            at = AppTest.from_file(str(target / "app.py"), default_timeout=30).run()
            assert not at.exception and "共18段" in at.expander[0].label
            h = ask(at, "宿舍大門幾點關？", [])
            assert at.error and "OPENAI_API_KEY" in at.error[0].value and not h.calls
            assert at.session_state["used"] == 0

            with patch.dict(os.environ, {"OPENAI_API_KEY": PLACEHOLDER_KEY}):
                h = ask(at, "  ", [])
                assert at.warning and not h.calls

                # 工具選擇題：表格兩步、報修單草稿、下載紀錄不含金鑰
                h = ask(at, "冷氣滴水，幫我準備報修。", [search("冷氣 報修"), form(), final()])
                record = downloads[-1]
                assert [s["tool"] for s in record["steps"]] == ["search_rules", "draft_repair_form"]
                assert at.session_state["used"] == 4 and record["requests"] == 4
                assert len(at.dataframe) == 1 and len(at.table) == 1
                assert PLACEHOLDER_KEY not in json.dumps(record, ensure_ascii=False)
                saved = at.session_state["record"]
                at.run()
                assert at.session_state["record"] == saved   # rerun不重送（沒有排定回應，若重送會失敗）

                # 第二題：文件向量重用
                h = ask(at, "宿舍大門幾點關？", [search("門禁"), final()])
                assert [len(b["input"]) for p, b in h.calls if p == "/embeddings"] == [1]
                assert any("｜" in e.label for e in at.expander)   # answered：列出引用段落

                # 資訊不足但模型仍填了source_ids（真實API情境5遇過）：不列出段落
                h = ask(at, "一學期住宿費多少錢？", [search("門禁 住宿費"), final("insufficient")])
                assert at.session_state["record"]["answer"]["source_ids"], "模擬應該要填了source_ids"
                assert not any("｜" in e.label for e in at.expander)

                # API失敗：顯示錯誤，請求數照算
                h = ask(at, "宿舍大門幾點關？", ["429"])
                assert at.error and at.session_state["record"]["stop"] == "api_error"
                assert at.session_state["used"] == 4 + 3 + 3 + 1

                # 上限：已用33次，再一題最多8次會超過40 → 擋下、0次請求
                at.session_state["used"] = 33
                h = ask(at, "宿舍大門幾點關？", [])
                assert at.warning and "上限" in at.warning[0].value and not h.calls
                assert at.session_state["record"] is None
    print("AppTest：啟動0請求、缺金鑰／空白問題0請求、工具選擇題顯示步驟表與草稿、請求數累加、rerun不重送、"
          "第二題重用文件向量、資訊不足不列引用段落、API失敗顯示錯誤、session上限擋下0請求、下載紀錄不含金鑰")


def check_files():
    ignore = (AGENT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert ".env" in ignore and ".streamlit/secrets.toml" in ignore
    for secret in [AGENT / ".env", AGENT / ".streamlit/secrets.toml"]:
        assert subprocess.run(["git", "check-ignore", "-q", str(secret)], cwd=ROOT).returncode == 0
    assert (AGENT / "requirements.txt").read_text(encoding="utf-8").splitlines()[1:] == \
        (WEEK11 / "requirements.txt").read_text(encoding="utf-8").splitlines()[1:]
    for path in AGENT.rglob("*"):
        if path.is_file() and path.name not in {".env", "secrets.toml"} and path.suffix in {".py", ".md", ".txt", ".json", ".toml", ".example"}:
            assert not re.search(r"sk-[A-Za-z0-9_-]{16,}", path.read_text(encoding="utf-8")), path
    files = sorted(FINAL.rglob("*.md"))   # 範例＋說明書＋範本
    for path in files:
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
            if not link.startswith(("http://", "https://", "mailto:")):
                assert (path.parent / link).exists(), f"{path.relative_to(ROOT)}的連結不存在：{link}"
        assert not re.search(r"^## \d+\. ", text, re.M), path.name
    template = (FINAL / "templates/SPEC_範本.md").read_text(encoding="utf-8")
    for heading in ["一句話說明", "給AI的規則", "修改紀錄"]:
        assert heading in template, heading
    spec = (AGENT / "SPEC.md").read_text(encoding="utf-8")
    for heading in ["一句話說明", "核心流程", "必做與不做", "資料來源", "分工", "驗收情境", "成本上限",
                    "給AI的規則", "修改紀錄"]:
        assert heading in spec, heading
    print(f"設定與文件：.gitignore排除金鑰檔、requirements與第11週相同、沒有金鑰字串、"
          f"{len(files)}份Markdown連結存在、SPEC 9欄齊全")


if __name__ == "__main__":
    check_shared_code()
    check_scenarios()
    check_blocks()
    check_app()
    check_files()
    print(f"全部通過；模擬Responses {STATS['responses']}次、Embedding {STATS['embeddings']}次、"
          f"run_agent情境{STATS['cases']}個；真實付費API 0次。")
