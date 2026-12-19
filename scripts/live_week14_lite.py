"""第14週精簡版真實API驗證：用教師版函式實跑兩題，存成8-1的真實紀錄範例。

會花錢：兩題合計最多12次Responses（含最多4次內建搜尋）與4次網頁讀取；不自動重試。
金鑰只從week14/week14_agent_lite/.env讀取，不印出、不寫進紀錄。
執行（Repo根目錄）：
    .\\.venv\\Scripts\\python.exe -X utf8 scripts/live_week14_lite.py --yes
跑完後重建教材：scripts/build_week14_lite.py，再跑scripts/verify_week14_lite.py。
"""
import ast
from datetime import date
import json
import os
from pathlib import Path
import runpy
import sys

from dotenv import load_dotenv
from openai import OpenAI

ROOT = Path(__file__).resolve().parents[1]
BUILD = runpy.run_path(str(ROOT / "scripts/build_week14_lite.py"))
QUESTIONS = [BUILD["QUESTION"], "Streamlit官方文件有沒有公布2.0版的確定發布日期？"]


def teacher_functions():
    """只取教師版App的教學函式與常數，不執行畫面。"""
    tree = ast.parse(BUILD["app_source"](True))
    nodes = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))]
    ns = {}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "<week14l-live>", "exec"), ns)
    for name in ("tools_spec", "model_spec", "download_check"):
        exec(BUILD["CORE"][name], ns)
    return ns


def main():
    if "--yes" not in sys.argv:
        print("這支腳本會呼叫付費API（兩題最多12次Responses）。確認後加上 --yes 再執行。")
        return
    for name in [k for k in os.environ if k.startswith("OPENAI_")]:
        del os.environ[name]   # 只用App資料夾的.env，不吃到其他設定
    load_dotenv(BUILD["PACKAGE"] / ".env")
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key or key == "your_api_key_here":
        raise SystemExit("缺少金鑰：請把week14/week14_agent_lite/.env.example複製成.env並填入OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")
    ns = teacher_functions()
    records = []
    with OpenAI(api_key=key, max_retries=0, timeout=60) as client:
        for question in QUESTIONS:
            record = ns["run_agent"](client, question, model)
            print(f"\n問題：{question}")
            for step in record["steps"]:
                outcome = "擋下：" + step["blocked"] if "blocked" in step else "已執行"
                print(f"  第{step['turn']}輪 {step['tool']} {step['arguments']} → {outcome}")
            print("  結束原因：", record["stop"], "；Responses：", record["api_calls"])
            if record["answer"]:
                print("  引用：", record["answer"]["source_ids"])
            records.append(record)
    total = sum(r["api_calls"] for r in records)
    for record in records:
        ns["check_record"](record)
    out = BUILD["REAL_RECORDS"]
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"mode": "真實API", "recorded_on": date.today().isoformat(), "model": model,
                               "records": records}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n已保存{out.relative_to(ROOT)}；本次真實Responses共{total}次。接著重建教材並跑verify。")


if __name__ == "__main__":
    main()
