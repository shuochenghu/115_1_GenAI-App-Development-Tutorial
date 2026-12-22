"""期末專題範例（宿舍規定助理，Agent＋RAG）：用真實API跑questions.json的6題（會產生費用，需加--yes）。

讀final_project/example_dorm/.env，或已設定的環境變數。
每題最多3次Embedding＋5次Responses，6題最多48次請求；失敗不重試。
結果存final_project/live_check_record.json（不含金鑰與向量）。
加 --only N 只重跑第N題，結果另存live_check_record_qN_rerun.json。

    .\\.venv\\Scripts\\python.exe -X utf8 scripts/live_final_project_example.py --yes
"""
import ast
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys

from dotenv import load_dotenv
from openai import OpenAI

ROOT = Path(__file__).resolve().parents[1]
AGENT = ROOT / "final_project/example_dorm"
OUTPUT = ROOT / "final_project/live_check_record.json"


def app_functions():
    """只取app.py的匯入、函式與大寫常數，不執行畫面。"""
    path = AGENT / "app.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    nodes = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
             or (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id.isupper())]
    namespace = {"__file__": str(path)}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), "exec"), namespace)
    return namespace


def main():
    if "--yes" not in sys.argv:
        sys.exit("會呼叫真實付費API（6題最多48次請求）；確認後加 --yes")
    load_dotenv(AGENT / ".env")
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        sys.exit("缺少OPENAI_API_KEY：請寫在final_project/example_dorm/.env")
    fn = app_functions()
    questions = json.loads((AGENT / "questions.json").read_text(encoding="utf-8"))
    output = OUTPUT
    if "--only" in sys.argv:
        number = int(sys.argv[sys.argv.index("--only") + 1])
        questions = [questions[number - 1]]
        output = OUTPUT.with_name(f"live_check_record_q{number}_rerun.json")
    model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")
    library = {"chunks": fn["load_chunks"](AGENT / "data"), "vectors": None,
               "model": os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")}
    client = OpenAI(api_key=key, max_retries=0, timeout=60.0)

    results, total = [], 0
    for item in questions:
        record = fn["run_agent"](client, item["question"], model, library)   # 文件向量跨題重用，和App相同
        total += record["requests"]
        summary = {"情境": item["情境"], "預期行為": item["預期行為"], "question": record["question"],
                   "steps": fn["step_rows"](record), "stop": record["stop"], "error": record["error"],
                   "answer": record["answer"], "form": record["form"],
                   "cited": {sid: record["sources"][sid] for sid in (record["answer"] or {}).get("source_ids", [])},
                   "requests": record["requests"]}
        results.append(summary)
        print(json.dumps(summary, ensure_ascii=False, indent=2))

    data = {"recorded_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "answer_model": model, "embedding_model": library["model"], "limits": fn["LIMITS"],
            "requests_sent": total, "results": results}
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"送出請求（含失敗的嘗試）：{total}次；紀錄存到{output.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
