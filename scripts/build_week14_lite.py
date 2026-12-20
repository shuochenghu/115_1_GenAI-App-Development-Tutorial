"""重建第14週精簡版學生／教師Notebook、閱讀稿與App；0次API。

精簡版的原則：先看迴圈全貌，再一步一步換成真的程式；紀錄只留7個欄位。
核心來源：scripts/templates/week14_agent_core_lite.py；文字與配套由本檔生成。
不覆蓋手寫README、B紀錄表、教師導讀或真實.env／Secrets。修訂版與Codex原版保留不動。
真實紀錄範例由scripts/live_week14_lite.py產生（會花API），本檔只讀取，不呼叫API。
"""
import ast
import json
from pathlib import Path
import re
from textwrap import dedent

from notebook_cell_notes import annotate_dependencies

ROOT = Path(__file__).resolve().parents[1]
WEEK = ROOT / "week14"
PACKAGE = WEEK / "week14_agent_lite"
TITLE = "生成式AI應用開發_第14週_Agent基礎與工作流程_精簡版"
PREFIX = "w14l-"
REQUIREMENTS = ("streamlit==1.63.0\nopenai==2.49.0\npython-dotenv==1.2.3\n"
                "httpx==0.28.1\nbeautifulsoup4==4.14.3\n")
CORE = dict(re.findall(r"^# %% (\w+)\n(.*?)(?=^# %% |\Z)",
    (ROOT / "scripts/templates/week14_agent_core_lite.py").read_text(encoding="utf-8"), re.M | re.S))
CORE = {name: source.strip() + "\n" for name, source in CORE.items()}
STUDENT_A = CORE["a"][:CORE["a"].index("    # 教師完成參考")] + '''    # TODO A：依上面的規格，回傳擋下原因代號，或回傳None。
    # 提示：先判斷「這次是搜尋，而且搜尋次數已滿」，再判斷是否重複；上面的型別檢查保留。
    raise NotImplementedError("請完成TODO A：擋下規則，修改後重跑本格")
'''
QUESTION = "在Streamlit表單裡，修改輸入值和按下提交按鈕，分別何時讓程式重新執行？請找官方依據。"
SHORT_QUESTION = QUESTION.removesuffix("請找官方依據。")
REAL_RECORDS = PACKAGE / "sample_data/real_records.json"
CELL_NOUNS = {
    "install": "安裝格", "colab": "Colab金鑰格", "imports": "匯入格", "overview": "迴圈全貌格",
    "a": "A格", "a-check": "A檢查格", "tools-spec": "工具規格格", "search": "搜尋工具格",
    "read": "閱讀工具格", "model-spec": "模型規則格", "checks": "提案檢查格", "runner": "Agent函式格",
    "live": "真實執行格", "download": "下載讀回格",
}


def text_block(text):
    return dedent(text).strip() + "\n"


def step_summary(step, labels):
    """把一步整理成一句話；真實紀錄表格與App共用同樣的說法。"""
    if "blocked" in step:
        return "擋下：" + labels[step["blocked"]]
    result = step.get("result")
    if result is None:
        return "沒有完成"
    if step["tool"] == "search_official":
        ids = "、".join(c["source_id"] for c in result["candidates"]) or "沒有"
        return f"候選頁面：{ids}"
    return f"讀到原文{len(result['text'])}字" if result["ok"] else result["error"]


def real_example_md():
    """8-1：老師用真實API跑過的兩題，整理成表格；沒有實測檔時照實寫未測。"""
    if not REAL_RECORDS.exists():
        return "尚未實測：老師執行`scripts/live_week14_lite.py`後，重建本教材就會在這裡顯示真實紀錄。\n"
    data = json.loads(REAL_RECORDS.read_text(encoding="utf-8"))
    labels = {}
    exec(CORE["model_spec"], labels)
    parts = [f"以下是老師在{data['recorded_on']}用`{data['model']}`實際跑的兩題（真實API結果，不是手寫）。"
             "模型每次走的路不一定相同，你自己跑時可能不一樣。\n"]
    for number, record in enumerate(data["records"], 1):
        rows = ["| 輪次 | 模型選的工具 | 參數 | 結果 |", "|---:|---|---|---|"]
        for step in record["steps"]:
            args = "、".join(f"{k}={v}" for k, v in step["arguments"].items())
            rows.append(f"| {step['turn']} | {step['tool']} | {args} | {step_summary(step, labels['STOP_LABELS'])} |")
        last = len(record["steps"]) + 1
        if record["answer"] is not None:
            rows.append(f"| {last} | （回答） | status={record['answer']['status']} | "
                        f"引用：{'、'.join(record['answer']['source_ids']) or '沒有'} |")
        answer = record["answer"]["answer"] if record["answer"] else "（沒有合格答案）"
        answer = answer.replace("\n", " ")
        if len(answer) > 160:
            answer = answer[:160] + "……"
        cited = [f"{sid}＝{record['pages'][sid]['url']}" for sid in (record["answer"] or {}).get("source_ids", [])]
        parts.append(f"**第{number}題：**{record['question']}\n\n" + "\n".join(rows) + "\n\n"
                     f"- 結束原因：{labels['STOP_LABELS'][record['stop']]}；Responses共{record['api_calls']}次。\n"
                     f"- 答案節錄：{answer}\n"
                     + (f"- 引用頁面：{'；'.join(cited)}\n" if cited else ""))
    return "\n".join(parts)


def cells_for(teacher):
    cells = []

    def md(tag, text):
        cells.append({"cell_type": "markdown", "id": PREFIX + tag, "metadata": {},
                      "source": text_block(text).splitlines(keepends=True)})

    def code(tag, source, requests=0):
        source = f"# 用途：{CELL_NOUNS[tag]}；先備：無；最多{requests}次API\n" + source.strip() + "\n"
        cells.append({"cell_type": "code", "id": PREFIX + tag,
                      "metadata": {"teaching": {"requires": [], "api_requests_max": requests}},
                      "source": source.splitlines(keepends=True), "outputs": [], "execution_count": None})

    role = "教師版" if teacher else "學生版"
    md("cover", f'''
        # 第14週｜Agent基礎與工作流程・精簡版（{role}）

        第13週的工具呼叫，路線是程式排好的：先準備搜尋，再搜尋，固定兩步。
        這週讓**模型看結果，自己決定下一步**：要搜尋、要讀原文，還是可以回答了。這就是Agent。

        本週只有一條主線：**Agent是一個有上限的迴圈。** 每一輪做四件事：

        1. ①問模型下一步
        2. ②程式檢查能不能做（A）
        3. ③執行工具
        4. ④把結果交回模型

        <font color="#C62828"><b>模型可以選下一步，但不能搜尋官方網域以外的地方、不能提高次數；這些由程式決定。</b></font>
        所有付費請求預設關閉。{'教師版提供A的參考答案與B的判讀提示。' if teacher else '程式練習只有A，其他函式都已寫好。'}
    ''')
    md("goals", '''
        ## 1 學習目標與時間

        完成本週後，你能夠：
        - 說出Agent一輪的四步，以及模型、程式、人各自負責什麼。
        - 寫出擋下工具的規則（A），說明Agent為什麼一定要有上限。
        - 從紀錄回到原文，判斷答案有沒有根據（B）。

        | 時間 | 活動 |
        |---|---|
        | 15分 | 從第13週到第14週；先看迴圈全貌（離線） |
        | 20分 | 迴圈第②步：完成A |
        | 25分 | 迴圈第③步：兩個工具 |
        | 30分 | 迴圈第①④步：把四步接成run_agent，老師真實示範 |
        | 35分 | A放進App、下載紀錄、B原文查核 |
        | 25分 | 常見錯誤、作業與第15週 |

        另留休息10分鐘、排除問題10分鐘。
    ''')
    md("environment", '''
        ## 2 環境與付費開關

        Notebook可以在Colab或本機執行；App要在本機用VS Code啟動，安裝方式見App的[README](week14_agent_lite/README.md)。
        下面兩格的開關預設False，直接全部執行也不會安裝套件、讀金鑰或花錢。
        本機的金鑰放在App資料夾的`.env`，第8節才會讀取；金鑰不要寫進Notebook。

        <font color="#1565C0">費用提示：</font>搜尋除了token另有工具費，請依[官方計價](https://developers.openai.com/api/docs/pricing)核對。
    ''')
    code("install", text_block('''
        INSTALL_PACKAGES = False   # 缺套件時才改成True
        if INSTALL_PACKAGES:
            import subprocess
            import sys
            subprocess.check_call([sys.executable, "-m", "pip", "install", "openai==2.49.0", "httpx==0.28.1",
                                   "beautifulsoup4==4.14.3", "python-dotenv==1.2.3"])
        else:
            print("預設不安裝；缺套件請參考App的README")
    '''))
    code("colab", text_block('''
        LOAD_COLAB_KEY = False   # 只在Colab且要呼叫API時改成True；金鑰不會顯示
        if LOAD_COLAB_KEY:
            import os
            from google.colab import userdata
            os.environ["OPENAI_API_KEY"] = userdata.get("OPENAI_API_KEY")
            print("已讀入本次runtime，未顯示金鑰")
        else:
            print("預設不讀Colab Secrets；本機會在第8節讀App資料夾的.env")
    '''))
    code("imports", CORE["imports"] + 'print("匯入完成：json、httpx、BeautifulSoup、APIError")\n')
    md("concept", f'''
        ## 3 從第13週到第14週

        | | 第13週：固定兩步 | 第14週：Agent |
        |---|---|---|
        | 誰決定下一步 | 程式排好：先準備搜尋，再搜尋 | 模型每一輪自己選：搜尋、閱讀或回答 |
        | 一題幾次API | 固定2次 | 不固定，最多6次（4次問模型＋2次搜尋） |
        | 搜尋不夠時 | 只能依這次結果回答 | 可以換關鍵字再搜，或去讀原文 |
        | 答案的依據 | 搜尋整理的摘要 | 程式自己讀到的官方原文 |

        本週的問題：

        > {SHORT_QUESTION}

        這題光看搜尋摘要不夠，要讀到原文的細節才答得好，所以看得出模型「看結果，再決定下一步」。

        | 角色 | 負責 |
        |---|---|
        | 使用者 | 只打問題 |
        | 模型 | 每一輪選下一步；搜尋時判斷是Python還是Streamlit的問題 |
        | 程式 | 用A檢查能不能做、執行工具、限制次數、記下每一步 |
        | 人 | 打開原文核對答案（B） |
    ''')
    md("overview-note", '''
        ## 4 先看全貌：Agent是一個有上限的迴圈

        先不接模型、不連網，用**手寫的模型選擇**跑一次迴圈，看四步怎麼接起來：

        | 步驟 | 做什麼 | 第幾節換成真的程式 |
        |---|---|---|
        | ①問模型 | 模型選：搜尋、閱讀，或回答（回答就結束） | 第7節 |
        | ②A檢查 | 程式決定能不能做：搜尋超過2次、重複相同動作，就擋下 | 第5節 |
        | ③執行工具 | 搜尋拿到候選頁面s1、s2…；閱讀拿到原文 | 第6節 |
        | ④交回結果 | 結果交給模型，下一輪模型看了再選 | 第7節 |

        還有一條保險：**最多4輪**，被擋下後就不再給工具，模型只能用已有資料回答。

        下一格每一輪會印出兩種回覆，請分清楚是誰給的：

        | 印出的標籤 | 誰給的 | 內容 | 程式裡的名稱（本格→第7節run_agent） |
        |---|---|---|---|
        | 【模型回覆】 | 模型（第①步） | 選哪個工具與參數，或直接回答 | `model_replies`的一項 → `response` |
        | 【工具回覆】 | 工具（第③步），由程式執行 | 搜尋：候選頁面與摘要；閱讀：原文片段 | `tool_reply` → `result` |
        | ②A：擋下 | 程式自己（A） | 擋下原因；這輪沒有工具回覆 | `reason` → `reason` |

        模型只會「提出」要用工具，自己不會去搜尋或讀網頁；真正執行工具的是程式，再把【工具回覆】交回模型（第④步）。

        請這樣做：
        1. 直接執行下一格，看「正常」怎麼走。
        2. 把`case`改成另外四種，各執行一次。
        3. 每種都找出：**哪一輪的結果，讓模型改變了做法？** 再到4-1對答案。

        <font color="#2E7D32">預期觀察：</font>「正常」印出3輪：第1、2輪各有一個【模型回覆】和一個【工具回覆】，第3輪只有【模型回覆】（回答）就結束。
    ''')
    code("overview", text_block('''
        # 手寫示意：沒有呼叫模型、也沒有連網。
        # 【模型回覆】先寫死：每一輪模型選的下一步（選擇, 內容）
        model_replies = {
            "正常": [("搜尋", "Streamlit form submit rerun"), ("閱讀", "s1"), ("回答", "answered，引用s1")],
            "重查後不足": [("搜尋", "Streamlit 2.0 release date"), ("搜尋", "Streamlit next major version"),
                         ("回答", "insufficient：官方沒有確定日期")],
            "重複被擋": [("搜尋", "forms submit"), ("搜尋", "forms submit"), ("回答", "insufficient：只有摘要")],
            "搜尋超過2次": [("搜尋", "st.form"), ("搜尋", "form submit button"), ("搜尋", "form callback"),
                          ("回答", "insufficient：沒有讀到原文")],
            "不在範圍": [("回答", "insufficient：問題和兩份官方文件無關")],
        }

        case = "正常"   # 可改成"重查後不足"、"重複被擋"、"搜尋超過2次"或"不在範圍"
        searches = 0
        done = []
        for turn, (choice, detail) in enumerate(model_replies[case], 1):
            print(f"第{turn}輪")
            print(f"  ①【模型回覆】{choice}：{detail}")
            if choice == "回答":
                print("  模型回答了 → 結束")
                break
            # ② A檢查：第5節會把這兩條規則寫成A
            if choice == "搜尋" and searches >= 2:
                reason = "搜尋已滿2次"
            elif (choice, detail) in done:
                reason = "重複相同動作"
            else:
                reason = None
            if reason:
                print(f"  ②A：擋下（{reason}），工具不執行，沒有【工具回覆】")
                print("  ④把擋下原因交回模型；之後不再給工具，只能回答")
                continue
            print("  ②A：放行")
            # ③ 執行工具，得到【工具回覆】（這裡也是手寫的）
            done.append((choice, detail))
            if choice == "搜尋":
                searches += 1
                tool_reply = "候選頁面的代號與網址＋搜尋摘要（摘要不是原文）"
            else:
                tool_reply = f"{detail}的原文片段"
            print(f"  ③【工具回覆】{tool_reply}")
            print("  ④把工具回覆交回模型")
        print("手寫示意：0次API、0次網頁讀取")
    '''))
    md("overview-answer", '''
        ### 4-1 對答案：哪一輪的結果改變了做法

        | 情境 | 關鍵的那一輪 | 模型接著怎麼做 |
        |---|---|---|
        | 正常 | 第1輪：搜尋只有摘要，沒有原文 | 第2輪去讀s1；讀到後第3輪回答 |
        | 重查後不足 | 第1輪：沒找到2.0日期 | 第2輪換關鍵字；仍沒有，第3輪說明不足 |
        | 重複被擋 | 第2輪：重複相同搜尋，被擋下 | 第3輪沒有工具，只能回答 |
        | 搜尋超過2次 | 第3輪：第3次搜尋被擋下 | 第4輪沒有工具，只能回答 |
        | 不在範圍 | 問題本身和官方文件無關 | 第1輪就說明不在範圍 |

        被擋下的那一步沒有執行，不花錢；擋下後模型仍會交出「說明不足」的答案，不會什麼都沒有。

        接下來三節，把這個迴圈換成真的程式：第5節寫②，第6節做③，第7節接上①和④。
    ''')
    md("a-note", '''
        ## 5 迴圈第②步：A決定擋不擋

        第4節的迴圈裡，擋下的兩條規則是寫死在迴圈裡的。現在把它寫成一個函式`stop_reason`，就是本週的A。
        每次執行工具**之前**，程式都會先問A：「這個工具可以執行嗎？」擋在執行前，第3次搜尋才不會先花錢再發現超額。

        | 輸入 | 意思 |
        |---|---|
        | search_count | 這題已經執行的搜尋次數 |
        | max_searches | 搜尋上限，課堂用2 |
        | tool_name | 這次要執行的工具："search_official"或"read_official_page" |
        | is_repeat | 這次的工具和參數，是否和之前執行過的完全相同（True／False） |

        回傳規則：
        - 這次是搜尋，而且search_count已經大於或等於max_searches→回傳`"search_limit"`。
        - 否則，如果is_repeat是True→回傳`"repeated_action"`。
        - 其他情況→回傳`None`（放行）。兩條都成立時，回傳`"search_limit"`。

        閱讀不受搜尋上限影響。一定要用`return`回傳，只用print的話，程式拿不到結果。
        完成後執行A格，再執行A檢查格。A檢查格定義`check_a`：用8筆固定情境測試你的`stop_reason`，並立刻執行一次；之後run_agent和App開始前也會先跑它，A沒通過就不送出任何請求。

        <font color="#2E7D32">預期觀察：</font>完成A時印出「A檢查通過：8筆」；判斷錯誤時，訊息會指出是哪一筆、應回傳什麼。
    ''')
    code("a", CORE["a"] if teacher else STUDENT_A)
    code("a-check", CORE["a_check"] + "\n\n" + text_block('''
        a_checks = None
        try:
            a_checks = check_a()
            print("A檢查通過：", len(a_checks), "筆；0次API")
            for item in a_checks:
                print(item)
        except NotImplementedError as exc:
            print(exc)
    '''))
    md("tools-note", '''
        ## 6 迴圈第③步：兩個工具

        一句話：**search_official負責找頁面，read_official_page負責讀頁面。** 只有讀到的原文，才能當答案的依據。
        用圖書館來想：搜尋像請館員查目錄，拿到書單和幾句簡介；閱讀是你親自把書拿下來，翻到那一頁看原文。

        | 比較 | search_official（搜尋） | read_official_page（閱讀） |
        |---|---|---|
        | 模型要填 | 英文關鍵字、範圍（Python或Streamlit） | 候選代號，例如s1；不能填網址 |
        | 誰真的去做 | OpenAI：程式再送一次Responses，用內建web_search搜尋 | 我們的Python：用httpx讀那一頁的HTML |
        | 花費 | 1次Responses＋搜尋工具費 | 不花OpenAI費用，只讀一次網頁 |
        | 交回模型的結果 | 搜尋摘要＋候選頁面s1、s2… | 原文片段（前3000字元），或讀不到的原因 |
        | 能被答案引用嗎 | 不能：摘要是線索，不是原文 | 能：只能引用讀到原文的頁面 |

        為什麼閱讀只能填s1這種代號？官方網域在搜尋時已經限定好了；代號保證的是「這一頁是本題剛剛搜尋找到的」，模型不能憑記憶編網址，也不能讀和本題無關的頁面。

        下一格是兩個工具的**說明書**：SCOPES是兩個官方範圍的網域；TOOLS是交給模型的工具格式，模型只能照這份格式提出呼叫。0次API。
    ''')
    code("tools-spec", CORE["tools_spec"] + 'print("兩個工具：", [tool["name"] for tool in TOOLS])\n')
    md("search-note", '''
        ### 6-1 搜尋工具search_official

        **先認識record（本題紀錄）。** 從這一格開始，函式都會收到一個`record`。它是一個dict，每問一題建立一份（第7節的`new_record`），各個函式一邊做一邊往裡寫，最後就是App下載的`agent_record.json`。

        | 欄位 | 型別 | 記什麼 | 誰寫入 |
        |---|---|---|---|
        | question | 字串 | 使用者的問題 | new_record |
        | model | 字串 | 模型名稱；搜尋工具也用它送請求 | new_record |
        | steps | list | 每執行或擋下一個工具就加一項：`turn`第幾輪、`tool`哪個工具、`arguments`參數；執行了有`result`（工具回覆），被擋下則改成`blocked`（擋下原因） | run_agent |
        | pages | dict | 搜尋登記的頁面，鍵是代號：`{"s1": {"url": 網址, "text": 原文}}`；還沒讀或讀不到時，text是None | 搜尋填url，閱讀填text |
        | answer | dict或None | 最後答案三個欄位：`status`、`answer`、`source_ids`；沒有合格答案就是None | run_agent |
        | stop | 字串 | 結束原因：answered、insufficient、invalid、api_error | run_agent |
        | api_calls | 整數 | 這題送了幾次Responses（問模型＋搜尋） | run_agent、search_official |

        走完「搜尋→閱讀→回答」的紀錄大約長這樣（摘要、網址、原文都縮短了）：

        ```json
        {
          "question": "表單何時重新執行？",
          "model": "gpt-5.4-mini",
          "steps": [
            {"turn": 1, "tool": "search_official",
             "arguments": {"search_query": "st.form submit", "scope": "Streamlit"},
             "result": {"summary": "……", "candidates": [{"source_id": "s1", "url": "https://docs.streamlit.io/…"}]}},
            {"turn": 2, "tool": "read_official_page", "arguments": {"source_id": "s1"},
             "result": {"ok": true, "text": "……"}}
          ],
          "pages": {"s1": {"url": "https://docs.streamlit.io/…", "text": "……"}},
          "answer": {"status": "answered", "answer": "……", "source_ids": ["s1"]},
          "stop": "answered",
          "api_calls": 4
        }
        ```

        - 第3輪是回答，沒有用工具，所以不在steps，寫在answer。
        - api_calls是4：第1、2、3輪各問一次模型，加上第1輪搜尋工具送的1次。

        **再看搜尋工具。**
        它把第13週的內建搜尋包成一個工具：只在該範圍的官方網域搜一次，再把找到的網址登記成s1、s2…。
        - 輸入：模型填的search_query與scope；client是OpenAI連線；record是本題紀錄（第7節建立）。
        - 會寫進紀錄：Responses次數加1；找到的網址登記到`record["pages"]`，原文欄先空著（None）。
        - 回傳給模型：`{"summary": 搜尋摘要, "candidates": [{"source_id": "s1", "url": ...}, ...]}`。

        不是官方網域的網址不會登記。定義這個函式不會連網，第8節真的執行時才會用到。
    ''')
    code("search", CORE["search"])
    md("read-note", '''
        ### 6-2 閱讀工具read_official_page

        它用httpx讀候選頁面的HTML，再用BeautifulSoup刪掉選單、頁尾、script，只留下本文的前3000字元。
        - 輸入：候選代號（例如"s1"）與本題紀錄。
        - 讀到時：原文存回`record["pages"]["s1"]["text"]`，回傳`{"ok": True, "text": 原文}`。
        - 讀不到時（轉址、不是HTML、逾時、沒有本文）：回傳`{"ok": False, "error": 原因}`，一樣交回模型，讓它改讀別頁或說明不足。

        <font color="#C62828"><b>「這次讀不到」不等於「官方沒有寫」。</b></font>不跟轉址，是因為轉址可能把程式帶到官方網域以外。
    ''')
    code("read", CORE["read"])
    md("loop-note", '''
        ## 7 迴圈第①④步：問模型、把結果交回

        剩下的兩步要和模型溝通。先準備三樣給模型的東西：
        - `LIMITS`：最多4輪、搜尋最多2次。
        - `INSTRUCTIONS`：給模型的規則，例如「要回答，先讀過頁面」「找不到就說不足」。
        - `FINAL_FORMAT`：最後答案的格式，三個欄位：status（answered或insufficient）、answer、source_ids（引用的代號）。

        `STOP_LABELS`是結束原因的中文說明，顯示結果時用。0次API。
    ''')
    code("model-spec", CORE["model_spec"] + 'print("上限：", LIMITS)\n')
    md("checks-note", '''
        ### 7-1 先檢查，再執行

        模型的輸出不能直接拿來用，要先檢查。迴圈的①之後會用到這兩個函式：

        | 函式 | 檢查什麼 | 不合格時 |
        |---|---|---|
        | check_call | 工具提案：名稱是不是這兩個、參數對不對、閱讀的代號有沒有登記過 | 丟出ValueError，工具不執行 |
        | check_answer | 最後答案：三個欄位齊全；answered至少引用一頁，而且只能引用讀到原文的頁面 | 丟出ValueError |

        注意：模型提的arguments是**JSON字串**，要先用`json.loads`轉成dict。檢查通過只代表格式對，答案對不對要靠B。
    ''')
    code("checks", CORE["checks"])
    md("runner-note", '''
        ### 7-2 run_agent：把四步接起來

        這格定義兩個函式：
        - `new_record(question, model)`：建立一題的空白紀錄（下表7個欄位），run_agent一開始呼叫一次。
        - `run_agent(client, question, model, log_file=None)`：Agent本體，就是第4節那個迴圈的真實版，程式裡用①～④標出四步；回傳本題紀錄。
          給`log_file`檔名時，會像第4節一樣記下每一輪的【模型回覆】、A的判斷與【工具回覆】，內容完整不截短，**只寫進檔案、不印在畫面**；第8節示範時使用，App不給。
          失敗時不論有沒有log_file，畫面都會印出停止的原因，例如「引用了沒有讀到原文的頁面：s2」。

        run_agent和第4節不同的地方：
        - ①真的問模型，得到【模型回覆】`response`：`tool_choice="auto"`讓模型自己選；最後一輪或擋下後，不給工具。
        - ②用你寫的A；「重複」是指工具名稱加參數，和之前執行過的完全相同。
        - ③執行工具，得到【工具回覆】`result`；被A擋下時，`result`改成程式寫的擋下原因。
        - ④【模型回覆】`response.output`，加上用**同一個call_id**交回的【工具回覆】`result`，一起放進history，下一輪模型才看得到。

        每問一題，run_agent會建立一份**紀錄（record）**，一邊做一邊寫，最後回傳。它只有7個欄位（每個欄位的內容與範例見6-1開頭）：

        | 欄位 | 記什麼 |
        |---|---|
        | question、model | 問題與模型名稱 |
        | steps | 每一步：第幾輪、哪個工具、參數，以及結果（或被擋下的原因） |
        | pages | 搜尋登記的頁面：s1的網址、讀到的原文（還沒讀就是None） |
        | answer | 最後答案（三個欄位）；沒有合格答案就是None |
        | stop | 結束原因：answered（有答案）、insufficient（資料不足）、invalid（不合規格）、api_error（API失敗） |
        | api_calls | 這題總共送了幾次Responses（問模型＋搜尋） |

        App下載的紀錄就是這一份。定義函式0次API。
    ''')
    code("runner", CORE["runner"])
    md("live-note", '''
        ## 8 真實API：實際跑一題

        先備：前面的定義格都已執行，A檢查通過。把本格的`RUN_AGENT`改成True後執行一次。
        - 本機：先把App資料夾的`.env.example`複製成`.env`並填入金鑰（見App的README）。
        - Colab：先執行第2節的Colab金鑰格。
        - 一題最多6次Responses、2次網頁讀取；不會自動重試。

        本格用`run_agent(..., log_file="agent_log.txt")`：畫面只印簡短結果，每一輪完整的【模型回覆】、A的判斷與【工具回覆】另外存到`agent_log.txt`（和Notebook同一個資料夾）；在Colab從左側檔案窗格打開。

        <font color="#2E7D32">預期觀察：</font>畫面印出每一步（輪次、工具、參數、已執行或擋下）、結束原因、Responses次數與答案；想看詳細內容就打開agent_log.txt，對照第4節的①～④。模型每次走的路不一定相同；失敗時畫面會印出停止的原因。
    ''')
    code("live", text_block('''
        import os

        from dotenv import load_dotenv
        from openai import OpenAI

        RUN_AGENT = False   # 改成True才會真的呼叫API
        agent_record = None
        question = "在Streamlit表單裡，修改輸入值和按下提交按鈕，分別何時讓程式重新執行？請找官方依據。"
        if RUN_AGENT:
            try:
                check_a()                                 # A沒通過就在這裡停下，0次API
                load_dotenv("week14_agent_lite/.env")     # 本機：讀App資料夾的.env（和App共用）
                load_dotenv()
                api_key = os.getenv("OPENAI_API_KEY", "").strip()
                if not api_key or api_key == "your_api_key_here":
                    raise ValueError("缺少OPENAI_API_KEY；本機設定.env，Colab先執行金鑰格")
                model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")
                with OpenAI(api_key=api_key, max_retries=0, timeout=60) as client:
                    agent_record = run_agent(client, question, model, log_file="agent_log.txt")
                for step in agent_record["steps"]:
                    outcome = "擋下：" + step["blocked"] if "blocked" in step else "已執行"
                    print(f"第{step['turn']}輪", step["tool"], step["arguments"], "→", outcome)
                print("結束原因：", STOP_LABELS[agent_record["stop"]], "；Responses共", agent_record["api_calls"], "次")
                if agent_record["answer"] is not None:
                    print("答案：", agent_record["answer"]["answer"])
                    print("引用：", agent_record["answer"]["source_ids"])
                print("每一輪的完整內容（模型回覆、工具回覆）已存到agent_log.txt")
            except (NotImplementedError, AssertionError, ValueError) as exc:
                print("尚未送出請求：", exc)
        else:
            print("RUN_AGENT=False：0次API，沒有產生答案")
    '''), 6)
    md("real-example", "### 8-1 老師實跑的兩題（真實紀錄）\n\n" + real_example_md() + '''
看表格時對照第4節：哪一輪的結果，讓模型決定去讀、換關鍵字或回答？答案引用的代號，在pages裡都讀到了原文嗎？
''')
    md("app-note", '''
        ## 9 把A放進App、下載紀錄

        依[App的README](week14_agent_lite/README.md)啟動`student/app.py`，把Notebook完成的`stop_reason`貼到App的同名函式；其他函式和Notebook完全相同。
        - API未啟用（預設）：按「執行」只跑A的8筆檢查，0次API。
        - API啟用：一次提交跑完整題，最多6次Responses；完成後用表格顯示每一步，並可以下載`agent_record.json`。
        - 缺金鑰、A未完成、問題空白，都在送出前停止，0次API。
        - App另外只多兩個管畫面的函式：`read_setting`讀金鑰與模型設定（Streamlit Cloud的Secrets優先，其次`.env`）；`step_rows`把紀錄的每一步整理成表格。
    ''')
    md("download-note", '''
        ### 9-1 下載後讀回

        把下載的`agent_record.json`放到Notebook所在的資料夾（Colab：拖進左側「檔案」窗格），再執行下一格。這格自帶需要的程式，不必先跑前面的格子。
        這格定義`check_record(record)`，並讀檔執行。它檢查四件事：是本週App的紀錄、次數沒有超過上限、閱讀的頁面都先搜尋過、答案只引用讀到原文的頁面；不一致就指出哪一項。
        通過只代表紀錄前後接得起來，不代表答案正確；B仍要打開原文核對。

        <font color="#2E7D32">預期觀察：</font>印出「紀錄檢查通過」與次數；沒有檔案時只提示。
    ''')
    code("download", CORE["download_check"] + "\n\n" + text_block('''
        import json
        from pathlib import Path

        downloaded_record = None
        path = Path("agent_record.json")   # 第二份下載檔可能叫agent_record (1).json
        if path.is_file():
            downloaded_record = json.loads(path.read_text(encoding="utf-8"))
            print("紀錄檢查通過：", check_record(downloaded_record))
            print("結束原因：", downloaded_record["stop"], "；請繼續到B打開原文核對")
        else:
            print("尚未找到agent_record.json：先從App下載並放到目前資料夾，再執行本格。0次API")
    '''))
    md("b-note", '''
        ## 10 B：打開原文核對

        做兩題：一題「正常」問題（可用第8節的表單問題），一題「可能不足」的問題（例如「Streamlit官方文件有沒有公布2.0版的確定發布日期？」）。
        照實際結果記錄，不預設模型一定答對或一定查不到。在[B紀錄表](week14_agent_lite/B紀錄表.md)填：
        1. 每一步：模型選了什麼、結果是什麼、為什麼下一步這樣選。
        2. 從答案挑一個具體說法→找它引用的代號→在pages看到網址與原文→打開網頁，確認原文真的支持這個說法。

        **格式檢查通過，不代表內容正確。** 讀取失敗時，只能寫「這次讀不到」，不能寫「官方沒有寫」。
    ''' + ('''

        <font color="#6A1B9A"><b>教師判讀提示：</b></font>學生只寫「找到表單文件」還不夠，要寫出說法、代號、對應的原文短句。
        可以拿8-1的真實紀錄示範一次完整的核對。實際路徑沒有重查，就寫「沒有重查」，不必為了湊步數重跑。
    ''' if teacher else ""))
    md("homework", '''
        ## 11 常見錯誤與作業

        | 現象 | 先檢查 |
        |---|---|
        | 改完A還顯示未完成 | 重跑A格，再跑A檢查格；App要存檔後再提交 |
        | 缺少OPENAI_API_KEY | 本機檢查App資料夾的.env；Colab先執行金鑰格 |
        | 結束原因是「回應未完成或不合規格」 | 模型提了不存在的工具或代號，或答案引用了沒讀到的頁面 |
        | 讀取失敗 | 本週不跟轉址、不跑JavaScript；在B寫下限制即可 |

        **作業（課後45～60分鐘）：**自訂兩個Python或Streamlit的問題（一正常、一可能不足），用App跑並下載紀錄，用9-1讀回，完成B紀錄表。
        繳交：學生Notebook、App、兩份agent_record.json、B紀錄表。兩題最多12次Responses；沒有額度時，A與第4節離線結果照交，真實欄位填「未測」。

        | 評量項目 | 比重 |
        |---|---:|
        | A的擋下規則 | 40% |
        | B的路徑說明與原文核對 | 40% |
        | 錯誤或限制說明 | 20% |
    ''')
    md("next", '''
        ## 12 完成檢核與第15週

        - [ ] 我能說出Agent一輪的四步，以及為什麼要有上限。
        - [ ] A的8筆檢查通過，App的A和Notebook相同。
        - [ ] 我知道搜尋摘要不是原文，答案只能引用讀到的頁面。
        - [ ] 下載的紀錄已用9-1讀回，並在B核對了一個說法。

        第15週會談MCP：同樣的兩個工具，換成用標準協定接上來；本週的擋下規則與紀錄都會沿用。
        官方文件：[Function calling](https://developers.openai.com/api/docs/guides/function-calling)、[Web search](https://developers.openai.com/api/docs/guides/tools-web-search)、[Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)。
    ''')
    return annotate_dependencies(cells, PREFIX, CELL_NOUNS, direct_prereq=True)


UI = '''
# ========== App：先畫面、再表單提交；rerun與下載都不會送請求 ==========
from pathlib import Path
import os

from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

PACKAGE = Path(__file__).resolve().parents[1]
load_dotenv(PACKAGE / ".env")                          # 本機：App資料夾的.env
st.set_page_config(page_title="有上限的官方文件Agent", layout="centered")


def read_setting(name, default=""):
    """讀設定（App專用）：取得金鑰或模型名稱。

    作用：同一份App在本機與Streamlit Cloud都能用；Secrets優先，其次環境變數／.env；不顯示金鑰。
    輸入：name是設定名稱，例如"OPENAI_API_KEY"；default是找不到時的預設值。
    回傳：去掉前後空白的字串。
    """
    try:
        value = st.secrets.get(name)
    except (FileNotFoundError, st.errors.StreamlitSecretNotFoundError):
        value = None
    return str(value if value is not None else os.getenv(name, default)).strip()


def step_rows(record):
    """整理表格（App專用）：把紀錄裡的每一步變成一列，畫面上用表格顯示。

    作用：讓使用者一眼看出每一輪用了哪個工具、參數與結果；只讀紀錄，不送請求。
    輸入：record是run_agent回傳的本題紀錄。
    回傳：list，每一列有輪次、工具、參數、結果四欄。
    """
    rows = []
    for step in record["steps"]:
        result = step.get("result")
        if "blocked" in step:
            text = "擋下：" + STOP_LABELS[step["blocked"]]
        elif result is None:
            text = "沒有完成"
        elif step["tool"] == "search_official":
            text = "候選頁面：" + ("、".join(c["source_id"] for c in result["candidates"]) or "沒有")
        else:
            text = f"讀到原文{len(result['text'])}字" if result["ok"] else result["error"]
        rows.append({"輪次": step["turn"], "工具": step["tool"],
                     "參數": json.dumps(step["arguments"], ensure_ascii=False), "結果": text})
    return rows


st.title("有上限的官方文件Agent")
st.caption("模型每一輪自己選：搜尋、閱讀或回答。最多4輪、搜尋2次；一題最多6次Responses。")
st.session_state.setdefault("agent_record", None)
api_on = st.checkbox("啟用真實API", value=False, key="api_on")
model = read_setting("OPENAI_MODEL", "gpt-5.4-mini")
if not api_on:
    st.info("離線模式：按「執行」只跑A的8筆檢查，0次API。")

with st.form("agent_form"):
    question = st.text_area("問題", value=QUESTION, key="question")
    submitted = st.form_submit_button("執行", type="primary")
if submitted:
    st.session_state.agent_record = None   # 新提交先清掉舊結果
    try:
        check_a()
        if not api_on:
            st.success("A的8筆檢查通過；離線模式不送請求。")
        else:
            key = read_setting("OPENAI_API_KEY")
            if not key or key == "your_api_key_here":
                raise ValueError("缺少OPENAI_API_KEY；請設定本機.env或Streamlit Cloud的Secrets")
            with st.spinner("最多6次Responses；正在執行…"):
                with OpenAI(api_key=key, max_retries=0, timeout=60) as client:
                    st.session_state.agent_record = run_agent(client, question, model)
    except NotImplementedError:
        st.warning("請完成app.py的TODO A，存檔後再執行；0次API。")
    except (ValueError, AssertionError) as exc:
        st.error(str(exc))

record = st.session_state.agent_record
if record is not None:
    st.subheader("本次結果")
    st.write(f"結束原因：{STOP_LABELS[record['stop']]}；Responses共{record['api_calls']}次")
    st.dataframe(step_rows(record), hide_index=True)
    if record["answer"] is not None:
        st.write(record["answer"]["answer"])
        for source_id in record["answer"]["source_ids"]:
            st.link_button(f"{source_id}：打開原文", record["pages"][source_id]["url"])
    with st.expander("完整紀錄"):
        st.json(record)
    st.download_button("下載agent_record.json", json.dumps(record, ensure_ascii=False, indent=2),
                       file_name="agent_record.json", mime="application/json", on_click="ignore")
    st.caption("下載後回Notebook第9-1節讀回，再打開原文填B紀錄表。")
'''


def app_source(teacher):
    role = "教師版" if teacher else "學生版"
    folder = "teacher" if teacher else "student"
    header = f'''# 第14週精簡版：有上限的官方文件Agent（{role}）
# 每一輪：①問模型 ②A檢查 ③執行工具 ④結果交回模型；最多4輪、搜尋2次。
# 啟動：在week14/week14_agent_lite執行 python -m streamlit run {folder}/app.py
# 預設API關閉；真實提交一題最多6次Responses，max_retries=0、timeout=60。
# 生成來源：scripts/build_week14_lite.py與scripts/templates/week14_agent_core_lite.py，不要手改本檔。
'''
    sections = [STUDENT_A if name == "a" and not teacher else source
                for name, source in CORE.items() if name != "download_check"]
    return header + "\n\n".join(sections) + f"\nQUESTION = {QUESTION!r}\n" + UI


def reading_source(cells):
    parts = []
    for number, cell in enumerate(cells, 1):
        source = "".join(cell["source"])
        parts.append(f"<!-- 第{number}格 | {cell['id']} -->\n" +
                     (source if cell["cell_type"] == "markdown" else "```python\n" + source + "```\n"))
    return "\n".join(parts)


def main():
    PACKAGE.mkdir(parents=True, exist_ok=True)
    for teacher, role in [(False, "學生版"), (True, "教師版")]:
        cells = cells_for(teacher)
        book = {"nbformat": 4, "nbformat_minor": 5,
                "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                             "language_info": {"name": "python"}}, "cells": cells}
        stem = WEEK / f"{TITLE}_{role}"
        stem.with_suffix(".ipynb").write_text(json.dumps(book, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        stem.with_suffix(".md").write_text(reading_source(cells), encoding="utf-8")
        folder = PACKAGE / ("teacher" if teacher else "student")
        (folder / ".streamlit").mkdir(parents=True, exist_ok=True)
        source = app_source(teacher)
        ast.parse(source)
        (folder / "app.py").write_text(source, encoding="utf-8")
        (folder / "requirements.txt").write_text(REQUIREMENTS, encoding="utf-8")
        (folder / ".streamlit/secrets.example.toml").write_text(
            'OPENAI_API_KEY = "your_api_key_here"\nOPENAI_MODEL = "gpt-5.4-mini"\n', encoding="utf-8")
    (PACKAGE / "requirements.txt").write_text(REQUIREMENTS, encoding="utf-8")
    (PACKAGE / ".env.example").write_text("OPENAI_API_KEY=your_api_key_here\nOPENAI_MODEL=gpt-5.4-mini\n", encoding="utf-8")
    (PACKAGE / ".gitignore").write_text(".env\n.venv*/\n**/.streamlit/secrets.toml\n**/__pycache__/\nagent_record*.json\n",
                                        encoding="utf-8")
    print(f"第14週精簡版重建完成：每版{len(cells)}格；0次API，不覆蓋手寫文件。")


if __name__ == "__main__":
    main()
