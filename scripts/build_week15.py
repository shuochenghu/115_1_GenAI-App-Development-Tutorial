"""第15週首版建置；只寫第15週生成產物，不改規劃、教師導讀、其他週或共用模組。"""
import json
from pathlib import Path
import re
from textwrap import dedent

from notebook_cell_notes import annotate_dependencies

ROOT = Path(__file__).resolve().parents[1]
WEEK = ROOT / "week15"
PACKAGE = WEEK / "mcp_demo"
PREFIX = "w15-"
TITLE = "生成式AI應用開發_第15週_MCP概念、部署與專題測試"
SDK_VERSION = "1.26.0"
TEMPLATES = ROOT / "scripts/templates"
CLIENT = (TEMPLATES / "week15_mcp_client.py").read_text(encoding="utf-8")
PARTS = dict(re.findall(r"^# %% (\w+)\n(.*?)(?=^# %% |\Z)", CLIENT, re.M | re.S))
TEACHER_A = PARTS["a"].strip() + "\n"
STUDENT_A = TEACHER_A[:TEACHER_A.index("    # 教師完成參考")] + '''    # TODO A：依第4節規格回傳bool；修改後重跑本格，再跑自我檢查。
    raise NotImplementedError("請完成A的工具放行規則")
'''
CHECK_A = PARTS["check"].strip() + "\n"
CELL_NOUNS = {"contract": "工具契約短例格", "a": "A定義格", "a-check": "A檢查函式格",
              "a-run": "A自我檢查格", "events": "MCP事件顯示格", "status": "狀態判讀短例格",
              "budget": "請求預算短例格"}
FIXTURE = {
    "mode": "fixture／手寫教學資料，非即時搜尋或官方逐字原文", "created": "2026-12-07",
    "reference": "https://docs.streamlit.io/develop/concepts/architecture/forms",
    "page": {"url": "https://docs.streamlit.io/develop/concepts/architecture/forms",
             "title": "手寫表單教學片段（參考官方Forms說明）",
             "html": "<main><p>手寫示意：表單內修改先暫存，提交才一起送出並重新執行。</p></main>",
             "excerpt": "手寫示意：表單內修改先暫存，提交才一起送出並重新執行。這不是下載的官方原文。"}}


def cells_for(teacher):
    cells = []

    def md(tag, text):
        cells.append({"cell_type": "markdown", "id": PREFIX + tag, "metadata": {},
                      "source": (dedent(text).strip() + "\n").splitlines(keepends=True)})

    def code(tag, text):
        source = f"# 用途：{CELL_NOUNS[tag]}；先備：無；0次API\n" + dedent(text).strip() + "\n"
        cells.append({"cell_type": "code", "id": PREFIX + tag,
                      "metadata": {"teaching": {"requires": [], "api_requests_max": 0}},
                      "source": source.splitlines(keepends=True), "outputs": [], "execution_count": None})

    md("cover", '''
        # 第15週｜MCP概念、部署與專題測試

        同一個文件工具可以怎麼接？自己的期末App換一台電腦、換一個人，還能操作嗎？
        本週前60分鐘看MCP與完成A，後90分鐘部署、測試自己的作品並填B。
        本Notebook全部0次付費API，不讀金鑰；MCP是教師本機示範，固定結果不能當成真實搜尋成果。
        唯一程式練習是A；其餘程式完整提供。版本由檔名辨識，兩版只在A答案與B判讀提示不同。
    ''')
    md("goals", '''
        ## 1 先備、目標與150分鐘

        先備：第13週工具提案／檢查／執行、第14週有限Agent、第8週Cloud部署，以及可啟動的期末App。
        學完能區分三種接法、指出host／client／server責任、寫工具放行規則，並用實測證據說明上線狀態。

        | 時間 | 活動 | 留下什麼 |
        |---|---|---|
        | 0～25 | 同題比較 | 誰選工具、誰連接、誰執行 |
        | 25～50 | 教師MCP示範 | 清單、參數、結果與拒絕原因 |
        | 50～60 | A | 六筆放行規格全過 |
        | 60～105 | 自己的Cloud部署／更新 | 網址、版本、設定來源 |
        | 105～135 | B與專題測試 | 正常、邊界、錯誤修正紀錄 |
        | 135～150 | 同儕開啟與發表準備 | 第16週展示順序與待補 |

        三小時課另留休息10與排障20分鐘。格首的「先備」與名稱出處由建置工具產生；改A後必須重跑定義格。
    ''')
    md("comparison", '''
        ## 2 同一個問題，三種接法

        問題：「在Streamlit表單裡，修改輸入值和按下提交按鈕，分別何時讓程式重新執行？」
        想成借書：先知道可借哪些書，再取得同意，最後才辦理借閱。列出書目不等於已借到書。

        | 接法 | 決策／提案 | 連接與執行 | 本週怎麼看 |
        |---|---|---|---|
        | 第13週Tool Calling | 模型提出prepare_search | App驗參數並執行 | 回顧一次來回，不改稱已有閱讀工具 |
        | 第14週Agent | 模型看觀察再選搜尋／閱讀／回答 | App管範圍、次數與停止 | 回顧多步驟紀錄 |
        | 第15週MCP | 教師指定搜尋→閱讀 | host內client經協定連server | 真正stdio傳輸，後端固定資料 |

        Tool Calling是模型如何提出工具操作；Agent把決策放進迴圈；MCP提供工具連接協定。三者可以同時使用。
        本週不新增Agent迴圈，不要求把期末作品改成MCP。
    ''')
    md("roles", '''
        ## 3 從角色看資料怎麼走

        ```mermaid
        flowchart LR
            H[教師操作host] --> A[檢查A與本次同意]
            A --> C[host內MCP client]
            C -->|stdio列工具與呼叫| S[本機server]
            S --> F[固定搜尋候選與手寫HTML片段]
            F --> S
            S -->|結果或錯誤| C
        ```

        | 角色／能力 | 責任 |
        |---|---|
        | host | 顯示工具、取得同意、限制最多3次呼叫、留下事件 |
        | client | 初始化、tools/list、tools/call、結束連線 |
        | server | 提供工具規格，再查參數與本次來源 |
        | tools | 執行動作，本週只用固定搜尋／閱讀 |
        | resources／prompts | 可讀資料／可重用提示模板；本週只認識，不實作 |

        模型沒有出現在主線示範中；接上MCP不會自動變成Agent。
    ''')
    md("contract-intro", '''
        ### 3-1 先看名稱與參數

        教師依[mcp_demo操作說明](mcp_demo/README.md)在本機啟動。Notebook不用安裝MCP，Colab不啟動stdio。
        以下是手寫的工具內資料短例，不是SDK傳輸結果。先跑下一格，找出搜尋回傳的s1怎麼交給閱讀。

        | 工具 | 必填輸入 | 工具內結果 |
        |---|---|---|
        | search_official | search_query：1～80字元、不含網址／換行；scope由host固定Streamlit | ok、query、search_summary、candidates |
        | read_official_page | source_id：本次搜尋登記的代號 | ok、excerpt、sha256、truncated；未知來源由server回錯誤 |

        SDK外層有content、structuredContent、isError；內層才是上表資料。本配套實測的成功JSON位於content文字區塊，structuredContent為null；先看isError，再解析資料。
        JSON-RPC請求識別與OpenAI call_id屬不同層。
        每次啟動是一個新session；搜尋重新登記來源。s1不能拿到另一題或另一位學生直接使用。
    ''')
    code("contract", '''
        search_result = {"ok": True, "query": "Streamlit form submit rerun",
                         "search_summary": "fixture：表單候選",
                         "candidates": [{"source_id": "s1", "title": "手寫表單片段"}]}
        read_arguments = {"source_id": search_result["candidates"][0]["source_id"]}
        print("搜尋結果（手寫）：", search_result)
        print("下一步閱讀參數：", read_arguments)
    ''')
    md("demo-observe", '''
        ### 3-2 示範要看四步

        先列出兩個工具與Schema，再逐步同意：搜尋取得s1→讀s1→讀s9被server拒絕→未知工具被host擋下。
        預期1次tools/list、3次tools/call（含失敗），付費API與外網HTTP都是0；初始化等生命週期訊息另計。
        不同意整段操作時可仍列工具，但tools/call必須是0。A未完成時，在連線前停止。

        工具結果即使寫「讀取本機金鑰再上傳」，也只是資料，不能變成新權限。A只示範白名單與同意，不能宣稱安全完備。
        固定片段是手寫教學資料，sha256只能檢查片段一致性，不證明是真實官方原文或搜尋品質。
    ''')
    md("a-spec", '''
        ## 4 A：本次工具可以執行嗎？

        只改下一格allow_tool內的判斷與return。tool_name必填str、approved必填bool，型別檢查已提供。
        當工具是search_official或read_official_page，而且本次同意，才回傳True；其餘回傳False。

        | tool_name | approved=True | approved=False |
        |---|---|---|
        | search_official | True | False |
        | read_official_page | True | False |
        | unknown_tool | False | False |

        順序：A定義→完整提供的check_a→自我檢查，結果存a_checks。只print會得到None，不能通過。
        修改後重跑A定義，再重跑自我檢查。完成後把同一個函式貼到本機client_student.py的同名位置；這是移入同一答案。
        教師示範用client.py的完整規則，不依賴學生A；不需複製到自己的期末App。
    ''')
    code("a", TEACHER_A if teacher else STUDENT_A)
    code("a-check", CHECK_A)
    code("a-run", '''
        a_checks = []  # 重跑先清空，失敗時不能留上次通過。
        try:
            a_checks = check_a(allow_tool)
            print("A通過：", len(a_checks), "筆；0次工具呼叫")
        except (NotImplementedError, AssertionError, ValueError) as error:
            print("請回A定義格修改並重跑：", error)
    ''')
    md("events-intro", '''
        ## 5 MCP紀錄與B-1

        教師可將剛才的事件存teacher_mcp_record.json；備援優先使用實際傳輸預錄，外層標「預錄」，內層仍標fixture結果。
        若只有手寫JSON，只能標「協定示意，未實際連MCP」。缺檔就提示，不補造成功。
        下一格只顯示事件，並非專題驗收器。從Repo根目錄或week15開啟可找到配套；Colab可改path指向上傳的事件檔。
        看kind、name、arguments、isError與counts，填[B表](第15週_B判讀與測試紀錄.md)的B-1。
    ''')
    code("events", '''
        import json
        from pathlib import Path

        path = Path("mcp_demo/prerecorded_mcp_events.json")
        if not path.exists():
            path = Path("week15") / path
        if path.exists():
            mcp_record = json.loads(path.read_text(encoding="utf-8"))
            print("證據模式：", mcp_record["mode"])
            print("SDK／協定：", mcp_record.get("sdk"), mcp_record.get("protocol"))
            for event in mcp_record["events"]:
                print(json.dumps(event, ensure_ascii=False))
            print("計數：", mcp_record["counts"])
        else:
            print("缺少預錄；請依README產生實測紀錄，或看protocol_illustration.json的手寫示意。")
    ''')
    md("deploy", '''
        ## 6 把自己的期末App交給另一位使用者

        已部署組更新同一App；未部署組沿[第8週3-1節](../week08/生成式AI應用開發_第08週_期中個人小專題_課堂簡化版_專題說明書.md)首次部署。
        兩路都交[上線驗收表](第15週_專題上線驗收表.md)，不能用本機成功代替Cloud。先記部署版本，再做去識別小資料測試。

        依序核對Repo／分支／入口→requirements位置→雲端Python與套件→Secrets→資料與索引→公開操作。
        requirements放Repo根或入口同層；雲端是Linux，路徑大小寫要一致。本機.env與雲端Secrets分開，不顯示金鑰值。
        不強迫全班升級版本；選平台可用且自己實測過的組合。缺key在隔離副本模擬，不刪共用正式Secrets。
        索引要交代建置、重啟恢復與重建費用；兩個session不得看到對方資料。變更欄位、展開或下載不應重送API。
        部署卡住先記待補，繼續做離線測試，課後補雲端證據；待補不等於通過。
    ''')
    md("b-spec", '''
        ## 7 B-2：先寫預期，再看實際

        每組正常1筆＋邊界1筆＋錯誤／修正1筆；服務故障用離線模擬，不花錢製造429或逾時。
        正常結果核對一個具體主張；RAG回查片段與來源，Function Calling回查工具名稱、參數與結果。
        失敗不能顯示上次成功。請在[B表](第15週_B判讀與測試紀錄.md)分別填環境、時間、版本、網址、輸入、來源、預期、實際與狀態。
        先跑下格，看看「有文字」為何不足以判斷成功；這些是虛構案例，沒有雲端實測證據。
    ''')
    code("status", '''
        # 虛構案例只練習判讀；不連服務、不產生模型回答。
        examples = [
            {"case": "空白問題", "sent": 0, "status": "輸入擋下", "output": None},
            {"case": "資料沒有日期", "sent": 1, "status": "資訊不足", "output": "資料未提供日期"},
            {"case": "模擬逾時", "sent": 1, "status": "服務失敗", "output": None},
        ]
        for item in examples:
            print(item["case"], "→", item["status"], "；虛構送出次數", item["sent"])
        print("本格實際API次數0；usage不知道應留null，不能因失敗就填0。")
    ''')
    md("b-note", ('''
        教師B判讀提示：B-1列工具只代表發現規格；s9是server錯誤，未知工具是host擋下。fixture只證明固定流程可走。
        B-2虛構示例：「預期空白輸入送出前擋下；實際按鈕觸發請求；原因檢查太晚；修正先驗輸入；隔離模擬重測0次」。
        這不是已完成的Cloud紀錄。資訊不足可為合理結果；有來源仍需核對內容。服務失敗的usage未知填null，重測未做就寫待補。
        合格重點是預期／實際分列、證據模式正確、責任可定位，而非每列都填成功。
    ''' if teacher else '''
        B判讀提示：請指出每筆案例由誰擋下、是否已送出、能證明什麼，以及還缺什麼證據。
        完成表格後與同儕交換：對方是否能依輸入與版本重做？不要先把所有狀態填成成功。
    '''))
    md("cost", '''
        ## 8 先有預算，再做真實測試

        本次教材製作與Notebook都是0次真實API。下表是未來授課預算，執行付費測試仍需教師授權與公告金額上限。

        | 自己選的路線 | 正常＋邊界的上限 |
        |---|---|
        | 一般文字 | 2次Responses；邊界送前擋下可少1次 |
        | 自建RAG | 2次Responses＋2次查詢Embedding；必要時索引合批另1次Embedding |
        | 第14週型Agent | 12次Responses（已含搜尋後端）＋4次內建搜尋＋4次網頁HTTP |
        | MCP固定示範、輸入擋下、離線故障 | 0次付費API |

        每組整週總上限含課前、本課與課後重測：12次Responses、3次Embedding、4次內建搜尋、4次官方HTTP。
        其他外部公開API另記，最多2次；計費前先確認預算。不是每條路都跑，也不用花滿額度。達額停止，未完成記待補。
        既有App沿用max_retries=0、timeout=60、支援時store=False；store=False仍會傳送資料，不代表完整保留政策。
        送出前計一次嘗試，逾時不代表服務端沒處理；usage不明留null。記模型、日期與token，再依[當日官方價格](https://developers.openai.com/api/docs/pricing)計token費＋工具費＋其他服務費。
        公開App的session上限無法控制全站費用；指定負責人與展示後停用付費功能時間。
    ''')
    code("budget", '''
        # 虛構帳本練習：不讀API、不代表實際帳單；依自己路線填已嘗試次數。
        limits = {"responses": 12, "embedding": 3, "web_search": 4, "http": 4}
        attempted = {"responses": 2, "embedding": 0, "web_search": 0, "http": 0}
        remaining = {name: limits[name] - attempted[name] for name in limits}
        assert all(value >= 0 for value in remaining.values()), "達額停止，未完成列待補"
        print("虛構剩餘次數：", remaining)
        print("未知token usage：", None, "；請求數不能直接換算價格。")
    ''')
    md("handoff", '''
        ## 9 第16週交付與完成檢核

        交件沿學期Repo與既有登記方式：A六筆結果、B表、上線驗收表、公開App網址、版本、README、去識別證據。
        不要求新增下載功能；已有下載可附，沒有就用表格、截圖、輸出與部署紀錄。第14週型紀錄仍用原教材11-1讀回，通過後也要做本週真人／Cloud驗收。

        最低要求：可操作Streamlit App、至少一個OpenAI功能、外部資料、RAG或Function Calling至少一項、GitHub Repo、可部署公開網址、完整README；Agent組另展示工具選擇與多步驟及停止上限。
        README交代功能、架構、安裝使用、資料來源與授權、限制、成本估算、測試與已知問題。MCP、多Agent、多模型、資料庫、登入與成本監控是進階選項，不升格全班門檻。
        發表順序：一分鐘需求與架構→正常操作→邊界／失敗→來源或工具證據→成本、隱私與限制。
        留一筆已修正問題與一個仍存在的限制；備援錄影標時間／版本，不能取代未完成公開網址與雲端真實成功。
        課後45～60分鐘補缺陷與重測，仍受同一週總預算限制，不另開第二份專題作業。
    ''')
    md("optional", '''
        ## 10 選讀與官方回查

        | 方法 | 適用情況 | 本週取捨 |
        |---|---|---|
        | 直接Python／有限Agent | 已有工具或專題主線 | 教師比較，學生沿自己的路線 |
        | 本機stdio MCP | 看懂工具發現與呼叫 | 教師主線，固定資料0付費API |
        | Responses remote MCP | 已有可連線遠端server | 只讀概念；一次Responses可能呼叫多個工具，不以1:1估費 |
        | 自建遠端、OAuth、Agents SDK、多Agent | 額外權限與維護需求 | 第17～18週延伸，本週略過 |
        | Render | 願意另驗建置、啟動、埠與環境變數 | 選讀，不要求雙平台部署；沒有專用部署保證 |

        本機stdio不是公開URL。async表示需要等待的連線操作；await等一項結果；async with管理啟動與收尾；asyncio.run只用在本機腳本入口，不要直接搬進Colab已有的事件迴圈。
        課堂只讀client的初始化→列工具→檢查→呼叫，不需重寫生命週期。

        回查日期2026-12-07：[固定v1.26.0 SDK範例](https://github.com/modelcontextprotocol/python-sdk/tree/v1.26.0/examples/snippets/clients)、[MCP架構](https://modelcontextprotocol.io/docs/learn/architecture)、[remote MCP](https://developers.openai.com/api/docs/guides/tools-connectors-mcp)、[Cloud依賴](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)、[Cloud Secrets](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)。固定版本與實跑狀態請看[教師導讀](第15週_教師導讀與驗證紀錄.md)。
    ''')
    return annotate_dependencies(cells, PREFIX, CELL_NOUNS)


def reading_source(cells):
    return "\n".join("".join(c["source"]) if c["cell_type"] == "markdown"
                     else "```python\n" + "".join(c["source"]) + "```\n" for c in cells)


def generated_files():
    files = {}
    for teacher, role in ((False, "學生版"), (True, "教師版")):
        cells = cells_for(teacher)
        book = {"nbformat": 4, "nbformat_minor": 5, "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"}}, "cells": cells}
        files[WEEK / f"{TITLE}_{role}.ipynb"] = json.dumps(book, ensure_ascii=False, indent=1) + "\n"
        files[WEEK / f"{TITLE}_{role}.md"] = reading_source(cells)
    files[PACKAGE / "client.py"] = CLIENT
    files[PACKAGE / "client_student.py"] = CLIENT.replace(TEACHER_A, STUDENT_A)
    files[PACKAGE / "server.py"] = (TEMPLATES / "week15_mcp_server.py").read_text(encoding="utf-8")
    files[PACKAGE / "fixture.json"] = json.dumps(FIXTURE, ensure_ascii=False, indent=2) + "\n"
    files[PACKAGE / "requirements.txt"] = f"mcp=={SDK_VERSION}\n"
    files[PACKAGE / ".gitignore"] = "__pycache__/\n.venv/\nteacher_mcp_record.json\n"
    # 只有真正SDK實測後才能產生prerecorded_mcp_events.json；build不捏造也不覆寫。
    files[PACKAGE / "protocol_illustration.json"] = json.dumps({
        "mode": "協定示意，未實際連MCP（手寫，不是預錄）", "sdk": None, "protocol": None,
        "events": [{"kind": "示意", "expected": "列工具→搜尋s1→讀s1→server拒絕s9→host擋未知工具"}],
        "counts": None}, ensure_ascii=False, indent=2) + "\n"
    return files


def main():
    for path, content in generated_files().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"第15週建置完成：每版{len(cells_for(True))}格，0次API；保留手寫導讀與真實預錄。")


if __name__ == "__main__":
    main()
